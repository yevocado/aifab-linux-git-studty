"""매매 엔진: 감시 종목들의 분봉을 보고 사고/팔고, 하루 목표·손실한도를 지킨다."""
from __future__ import annotations

import json
import logging
import os
from datetime import datetime, timedelta

from .broker import Broker
from .config import Settings
from .models import Candidate, Position, Trade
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
        self.trades: list[Trade] = []
        self.realized_pnl = 0.0
        self.trade_count = 0
        self.last_exit: dict[str, datetime] = {}
        self.day = datetime.now().date().isoformat()
        self.halted_reason = ""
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
        if st.get("day") == self.day:
            self.realized_pnl = st.get("realized_pnl", 0)
            self.trade_count = st.get("trade_count", 0)
            self.halted_reason = st.get("halted_reason", "")
        if self.positions:
            log.warning("이전 실행에서 남은 포지션 복구: %s", list(self.positions))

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
        if self.halted_reason:
            log.warning(self.halted_reason)

    @property
    def done_for_today(self) -> bool:
        return bool(self.halted_reason) and not self.positions

    # ---------------- 메인 한 스텝 ----------------
    def step(self, now: datetime | None = None):
        now = now or datetime.now()
        # 1) 보유 종목 먼저 청산 판단
        for code, pos in list(self.positions.items()):
            try:
                bars = self.broker.get_minute_bars(code, 60)
            except Exception as e:
                log.error("%s 시세 실패: %s", code, e)
                continue
            if not bars:
                continue
            sig = self.strategy.exit_signal(pos, bars, now, self.round_trip_cost_pct)
            # 목표 달성으로 멈춘 상태면, 보유분은 본전 이상일 때 바로 정리
            if sig.action != "SELL" and self.halted_reason and bars[-1].close >= pos.entry_price:
                sig.action, sig.reason = "SELL", "하루 매매 종료로 정리"
            if sig.action == "SELL":
                self._sell(pos, sig.reason, now)

        # 2) 신규 진입
        self._check_daily_limits()
        if self.halted_reason or not self.strategy.can_enter_now(now):
            return
        for c in self.watch:
            if len(self.positions) >= self.s.risk.max_positions:
                break
            if c.code in self.positions:
                continue
            last = self.last_exit.get(c.code)
            if last and now - last < timedelta(minutes=self.s.risk.reentry_cooldown_min):
                continue
            try:
                bars = self.broker.get_minute_bars(c.code, 60)
            except Exception as e:
                log.error("%s 시세 실패: %s", c.code, e)
                continue
            sig = self.strategy.entry_signal(bars, now)
            if sig.action == "BUY":
                self._buy(c, bars[-1].close, sig.reason, now)

    def _buy(self, c: Candidate, price: float, reason: str, now: datetime):
        budget = min(self.s.risk.budget_per_trade, self.broker.get_cash())
        qty = int(budget // price)
        if qty <= 0:
            log.info("%s 살 돈 부족", c.name)
            return
        fill = self.broker.buy_market(c.code, qty)
        if fill is None:
            log.error("%s 매수 실패", c.name)
            return
        self.positions[c.code] = Position(c.code, c.name, qty, fill, now)
        self.trade_count += 1
        log.info(f"🟢 매수 {c.name}({c.code}) {qty}주 @ {fill:,.0f} — {reason}")
        self._save()

    def _sell(self, pos: Position, reason: str, now: datetime):
        fill = self.broker.sell_market(pos.code, pos.qty)
        if fill is None:
            log.error("%s 매도 실패 — 다음 루프에 재시도", pos.name)
            return
        pnl = self._net_pnl(pos.qty, pos.entry_price, fill)
        self.realized_pnl += pnl
        self.trades.append(Trade(pos.code, pos.name, pos.qty, pos.entry_price, fill,
                                 pos.entry_time, now, reason, pnl))
        del self.positions[pos.code]
        self.last_exit[pos.code] = now
        log.info(f"🔴 매도 {pos.name} {pos.qty}주 @ {fill:,.0f} — {reason} | "
                 f"손익 {pnl:+,.0f}원 (오늘 누적 {self.realized_pnl:+,.0f}원)")
        self._check_daily_limits()
        self._save()

    def close_all(self, reason: str = "수동 전량청산", now: datetime | None = None):
        now = now or datetime.now()
        for pos in list(self.positions.values()):
            self._sell(pos, reason, now)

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
