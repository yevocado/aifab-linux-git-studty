"""매매 엔진: 감시 종목들의 분봉을 보고 사고/팔고, 하루 목표·손실한도를 지킨다."""
from __future__ import annotations

import json
import logging
import os
from dataclasses import asdict
from datetime import datetime, timedelta

from .broker import Broker, tick_size
from .config import Settings
from .models import Candidate, PendingOrder, Position, Trade
from .strategy import MeanReversionStrategy

log = logging.getLogger(__name__)


class Engine:
    def __init__(self, broker: Broker, settings: Settings, persist: bool = True):
        self.broker = broker
        self.s = settings
        self.strategy = MeanReversionStrategy(settings.strategy)
        self.persist = persist
        self.watch: list[Candidate] = []
        self.positions: dict[str, Position] = {}
        self.pending: dict[str, PendingOrder] = {}   # 종목별 체결 대기 지정가 주문
        self.trades: list[Trade] = []
        self.realized_pnl = 0.0
        self.trade_count = 0
        self.last_exit: dict[str, datetime] = {}
        self.day = datetime.now().date().isoformat()
        self.halted_reason = ""
        self.loss_streak = 0
        self.journal_mode: str | None = None    # 정하면 매도할 때마다 바로 매매일지에 기록 (강제종료 대비)
        self.journal_params = ""
        # 장 전체 흐름 확인용 지수 ETF (KODEX 200, KODEX 코스닥150)
        self.market_codes: list[str] = ["069500", "229200"]
        if persist:
            self._load()

    # ---------------- 비용 ----------------
    @property
    def round_trip_cost_pct(self) -> float:
        r = self.s.risk
        return r.commission_pct * 2 + r.sell_tax_pct

    def _net_pnl(self, qty: int, entry: float, exit_: float) -> float:
        r = self.s.risk
        gross = (exit_ - entry) * qty
        fees = entry * qty * r.commission_pct / 100 + exit_ * qty * (r.commission_pct + r.sell_tax_pct) / 100
        return gross - fees

    # ---------------- 상태 저장 (프로그램 재시작 대비) ----------------
    def _load(self):
        if not os.path.exists(self.s.state_file):
            return
        with open(self.s.state_file, encoding="utf-8") as f:
            st = json.load(f)
        # 포지션은 날짜와 상관없이 복구 (청산 안 된 게 남아있으면 큰일)
        self.positions = {k: Position.from_dict(v) for k, v in st.get("positions", {}).items()}
        for k, v in st.get("pending", {}).items():
            v = dict(v)
            v["placed_at"] = datetime.fromisoformat(v["placed_at"])
            self.pending[k] = PendingOrder(**v)
        if st.get("day") == self.day:
            self.realized_pnl = st.get("realized_pnl", 0)
            self.trade_count = st.get("trade_count", 0)
            self.halted_reason = st.get("halted_reason", "")
        if self.positions:
            log.warning("이전 실행에서 남은 포지션 복구: %s", list(self.positions))

    def resume_today(self):
        """같은 날 두 번째로 켜졌으면 매매일지에서 오늘 손익·횟수를 이어받음 → 하루 한도를 0부터 다시 세지 않게.

        12/28: 가짜돈이 아침에 목표를 채우고 끝났는데 점심에 예약 실행으로 또 켜져서 한도를 새로 셈.
        """
        if self.trade_count or self.realized_pnl or not self.journal_mode:
            return
        from . import journal
        rows = [r for r in journal.load() if r["date"] == self.day and r["mode"] == self.journal_mode]
        if rows:
            self.realized_pnl = sum(float(r["pnl"]) for r in rows)
            self.trade_count = len(rows)
            log.info("오늘 앞서 한 매매 %d번, 손익 %+.0f원 이어받음", self.trade_count, self.realized_pnl)

    def _save(self):
        if not self.persist:
            return
        with open(self.s.state_file, "w", encoding="utf-8") as f:
            json.dump({
                "day": self.day,
                "realized_pnl": self.realized_pnl,
                "trade_count": self.trade_count,
                "halted_reason": self.halted_reason,
                "positions": {k: p.to_dict() for k, p in self.positions.items()},
                "pending": {k: {**asdict(o), "placed_at": o.placed_at.isoformat()} for k, o in self.pending.items()},
            }, f, ensure_ascii=False, indent=2)

    # ---------------- 하루 규칙 ----------------
    def _check_daily_limits(self):
        r = self.s.risk
        if self.halted_reason:
            return
        if self.realized_pnl >= r.daily_profit_target:
            self.halted_reason = f"🎉 오늘 목표 달성 ({self.realized_pnl:+,.0f}원) — 오늘은 여기까지"
        elif self.realized_pnl <= -r.daily_max_loss:
            self.halted_reason = f"🛑 일일 손실한도 도달 ({self.realized_pnl:+,.0f}원) — 오늘은 중단"
        elif self.trade_count >= r.max_trades_per_day:
            self.halted_reason = f"매매 횟수 한도 {r.max_trades_per_day}회 도달"
        elif r.max_consecutive_losses and self.loss_streak >= r.max_consecutive_losses:
            self.halted_reason = f"연속 {self.loss_streak}번 손실 — 오늘은 장이 안 맞음, 중단"
        if self.halted_reason:
            log.warning(self.halted_reason)

    @property
    def done_for_today(self) -> bool:
        return bool(self.halted_reason) and not self.positions and not self.pending

    BAR_COUNT = 400  # 하루치(390분) — VWAP 계산에 당일 전체 봉 필요

    def market_falling(self) -> str:
        """지수 ETF 가 최근 15분간 market_filter_pct 넘게 빠지고 있으면 사유 반환."""
        lim = self.s.risk.market_filter_pct
        if lim <= 0:
            return ""
        for code in self.market_codes:
            try:
                bars = self.broker.get_minute_bars(code, 16)
            except Exception:
                continue
            if len(bars) >= 16:
                chg = (bars[-1].close - bars[-16].close) / bars[-16].close * 100
                if chg <= -lim:
                    return f"지수({code}) 15분 {chg:+.2f}% 급락 중"
        return ""

    # ---------------- 메인 한 스텝 ----------------
    def _limit_ok(self, side: str) -> bool:
        r = self.s.risk
        mode = r.entry_order if side == "buy" else r.exit_order
        return mode == "limit" and hasattr(self.broker, "place_limit")

    def step(self, now: datetime | None = None):
        now = now or datetime.now()
        # 0) 걸어둔 지정가 주문 체결 확인
        self._process_pending(now)

        # 1) 보유 종목 청산 판단
        for code, pos in list(self.positions.items()):
            if code in self.pending:
                continue
            try:
                bars = self.broker.get_minute_bars(code, self.BAR_COUNT)
            except Exception as e:
                log.error("%s 시세 실패: %s", code, e)
                continue
            if not bars:
                continue
            sig = self.strategy.exit_signal(pos, bars, now, self.round_trip_cost_pct)
            # 목표 달성으로 멈춘 상태면, 보유분은 본전 이상일 때 바로 정리
            if sig.action != "SELL" and self.halted_reason and bars[-1].close >= pos.entry_price:
                sig.action, sig.reason, sig.kind = "SELL", "하루 매매 종료로 정리", "profit"
            if sig.action != "SELL":
                continue
            if sig.kind == "profit" and self._limit_ok("sell"):
                price = bars[-1].close + tick_size(bars[-1].close) * self.s.risk.exit_offset_ticks
                self._place(pos.code, pos.name, "sell", pos.qty, price, now, self.s.risk.exit_wait_min, sig.reason)
            else:
                self._sell_market(pos, pos.qty, sig.reason, now)

        # 2) 신규 진입
        self._check_daily_limits()
        if self.halted_reason or not self.strategy.can_enter_now(now):
            return
        busy = set(self.positions) | set(self.pending)
        if len(busy) >= self.s.risk.max_positions:
            return
        if why := self.market_falling():
            log.debug("신규매수 보류: %s", why)
            return
        for c in self.watch:
            if len(busy) >= self.s.risk.max_positions:
                break
            if c.code in busy:
                continue
            last = self.last_exit.get(c.code)
            if last and now - last < timedelta(minutes=self.s.risk.reentry_cooldown_min):
                continue
            try:
                bars = self.broker.get_minute_bars(c.code, self.BAR_COUNT)
            except Exception as e:
                log.error("%s 시세 실패: %s", c.code, e)
                continue
            if not bars:
                continue
            sig = self.strategy.entry_signal(bars, now)
            if sig.action == "BUY":
                tp, sl = self.strategy.targets(bars)
                if self._buy(c, bars[-1].close, sig.reason, now, tp, sl):
                    busy.add(c.code)

    # ---------------- 주문 처리 ----------------
    def _place(self, code, name, side, qty, price, now, wait, reason, tp=0.0, sl=0.0) -> bool:
        try:
            oid = self.broker.place_limit(code, side, qty, price)
        except Exception as e:
            log.error("%s 지정가 %s 주문 실패: %s", name, side, e)
            oid = None
        if not oid:
            if side == "sell":   # 팔아야 하는데 지정가가 안 되면 시장가로라도
                self._sell_market(self.positions[code], qty, reason, now)
            return False
        self.pending[code] = PendingOrder(code, name, side, str(oid), qty, price, now, wait, reason, tp, sl)
        log.info(f"⏳ 지정가 {'매수' if side == 'buy' else '매도'} {name} {qty}주 @ {price:,.0f} — {reason}")
        self._save()
        return True

    def _process_pending(self, now: datetime):
        for code, po in list(self.pending.items()):
            try:
                filled, avg, open_qty = self.broker.order_status(po)
            except Exception as e:
                log.error("%s 주문 조회 실패: %s", po.name, e)
                continue
            expired = now - po.placed_at >= timedelta(minutes=po.wait_min)
            stop_buying = po.side == "buy" and (self.halted_reason or self.strategy.must_exit_now(now))
            if open_qty > 0 and (expired or stop_buying):
                try:
                    self.broker.cancel(po)
                    filled, avg, open_qty = self.broker.order_status(po)  # 취소 직전 체결분 반영
                except Exception as e:
                    log.error("%s 주문 취소 실패: %s", po.name, e)
                    continue
                if open_qty > 0:
                    continue  # 아직 취소 처리 중 → 다음 루프
            elif open_qty > 0:
                continue
            del self.pending[code]
            if po.side == "buy":
                if filled > 0:
                    self.positions[code] = Position(code, po.name, filled, avg, now, peak=avg,
                                                    tp_pct=po.tp_pct, sl_pct=po.sl_pct)
                    self.trade_count += 1
                    log.info(f"🟢 매수 체결 {po.name}({code}) {filled}주 @ {avg:,.0f} — {po.reason} "
                             f"(익절 {po.tp_pct:.1f}%/손절 {po.sl_pct:.1f}%)")
                else:
                    log.info(f"↩️ {po.name} 매수 미체결 → 취소")
            else:
                pos = self.positions.get(code)
                if pos and filled > 0:
                    self._record_sell(pos, filled, avg, po.reason, now)
                pos = self.positions.get(code)
                if pos:   # 다 안 팔렸으면 나머지는 시장가로
                    self._sell_market(pos, pos.qty, po.reason + " (지정가 미체결분 시장가)", now)
            self._save()

    def _buy(self, c: Candidate, price: float, reason: str, now: datetime,
             tp: float = 0.0, sl: float = 0.0) -> bool:
        r = self.s.risk
        budget = min(r.budget_per_trade, self.broker.get_cash())
        if r.cap_by_daily_loss:
            # 이번에 손절(+비용+미끄러짐)되어도 오늘 손실이 한도를 넘지 않는 금액까지만
            loss_pct = (sl or self.s.strategy.stop_loss_pct) + self.round_trip_cost_pct + r.slippage_buffer_pct
            open_risk = sum(p.qty * p.entry_price * ((p.sl_pct or self.s.strategy.stop_loss_pct)
                            + self.round_trip_cost_pct + r.slippage_buffer_pct) / 100
                            for p in self.positions.values())
            room = r.daily_max_loss + min(self.realized_pnl, 0) - open_risk
            cap = room / (loss_pct / 100) if room > 0 else 0
            if cap < budget:
                log.info(f"{c.name}: 손절돼도 오늘 손실 {r.daily_max_loss:,}원 안에 들도록 "
                         f"매수금액 {budget:,.0f} → {cap:,.0f}원")
                budget = cap
        qty = int(budget // price)
        if qty <= 0:
            log.info("%s 살 돈 부족", c.name)
            return False
        if self._limit_ok("buy"):
            px = price - tick_size(price) * self.s.risk.entry_offset_ticks
            return self._place(c.code, c.name, "buy", qty, px, now, self.s.risk.entry_wait_min, reason, tp, sl)
        fill = self.broker.buy_market(c.code, qty)
        if fill is None:
            log.error("%s 매수 실패", c.name)
            return False
        self.positions[c.code] = Position(c.code, c.name, qty, fill, now, peak=fill, tp_pct=tp, sl_pct=sl)
        self.trade_count += 1
        log.info(f"🟢 매수 {c.name}({c.code}) {qty}주 @ {fill:,.0f} — {reason} (익절 {tp:.1f}%/손절 {sl:.1f}%)")
        self._save()
        return True

    def _sell_market(self, pos: Position, qty: int, reason: str, now: datetime):
        fill = self.broker.sell_market(pos.code, qty)
        if fill is None:
            log.error("%s 매도 실패 — 다음 루프에 재시도", pos.name)
            return
        self._record_sell(pos, qty, fill, reason, now)

    # 예전 이름 호환
    def _sell(self, pos: Position, reason: str, now: datetime):
        self._sell_market(pos, pos.qty, reason, now)

    def _record_sell(self, pos: Position, qty: int, fill: float, reason: str, now: datetime):
        qty = min(qty, pos.qty)
        pnl = self._net_pnl(qty, pos.entry_price, fill)
        self.realized_pnl += pnl
        self.loss_streak = self.loss_streak + 1 if pnl < 0 else 0
        trade = Trade(pos.code, pos.name, qty, pos.entry_price, fill, pos.entry_time, now, reason, pnl)
        self.trades.append(trade)
        if self.journal_mode:
            try:
                from . import journal
                journal.append([trade], self.journal_mode, params=self.journal_params)
            except Exception as e:
                log.error("매매일지 기록 실패: %s", e)
        pos.qty -= qty
        if pos.qty <= 0:
            del self.positions[pos.code]
            self.last_exit[pos.code] = now
        log.info(f"🔴 매도 {pos.name} {qty}주 @ {fill:,.0f} — {reason} | "
                 f"손익 {pnl:+,.0f}원 (오늘 누적 {self.realized_pnl:+,.0f}원)")
        self._check_daily_limits()
        self._save()

    def close_all(self, reason: str = "수동 전량청산", now: datetime | None = None):
        now = now or datetime.now()
        for code, po in list(self.pending.items()):   # 걸어둔 주문부터 취소
            try:
                self.broker.cancel(po)
                filled, avg, _ = self.broker.order_status(po)
                if po.side == "buy" and filled > 0:
                    self.positions[code] = Position(code, po.name, filled, avg, now, peak=avg)
                elif po.side == "sell" and filled > 0 and code in self.positions:
                    self._record_sell(self.positions[code], filled, avg, po.reason, now)
            except Exception as e:
                log.error("%s 주문 정리 실패: %s", po.name, e)
            del self.pending[code]
        for pos in list(self.positions.values()):
            self._sell_market(pos, pos.qty, reason, now)

    def summary(self) -> str:
        lines = [f"===== {self.day} 매매 결과 =====",
                 f"거래 {len(self.trades)}건, 실현손익 {self.realized_pnl:+,.0f}원 (수수료·세금 차감)"]
        wins = [t for t in self.trades if t.pnl > 0]
        if self.trades:
            lines.append(f"승률 {len(wins)}/{len(self.trades)} = {len(wins) / len(self.trades) * 100:.0f}%")
        for t in self.trades:
            lines.append(f"  {t.entry_time:%H:%M}→{t.exit_time:%H:%M} {t.name} {t.qty}주 "
                         f"{t.entry_price:,.0f}→{t.exit_price:,.0f} {t.pnl:+,.0f}원 [{t.reason}]")
        if self.halted_reason:
            lines.append(self.halted_reason)
        return "\n".join(lines)
