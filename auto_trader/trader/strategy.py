"""단타 전략: '떨어졌을 때 사서 반등하면 판다' (평균회귀) + 단타 기본기.

매수 조건 (모두 만족)
  1. 과하게 떨어짐
     - entry_mode="bb"  : 볼린저밴드 하단 터치
     - entry_mode="vwap": 당일 VWAP(거래량 가중 평균가)보다 vwap_k 표준편차 이상 아래
  2. RSI 가 rsi_buy_below 미만 (과매도)
  3. 반등 시작: 이번 봉 종가 > 직전 봉 종가 (떨어지는 칼날 안 잡기)
  4. (선택) 거래량 확인: 반등 봉 거래량이 최근 평균의 vol_confirm 배 이상
  5. (선택) 추세 필터: 오늘 시가 대비 min_day_change_pct 이상 (오늘 계속 무너지는 종목은 안 삼)
  6. (선택) 장 전체(지수 ETF)가 급락 중이면 안 삼 → engine 에서 처리

매도 조건 (하나라도 만족)
  - 익절: +take_profit_pct  (use_atr 면 ATR 배수로 종목마다 자동 조절)
  - 손절: -stop_loss_pct
  - 트레일링: 고점 대비 trail_gap_pct 밀리면 (고점 수익이 trail_start_pct 이상일 때)
  - 본전 지키기: 한번 breakeven_after_pct 이상 올랐다가 비용 수준으로 내려오면
  - 목표가 도달: VWAP/밴드 중앙 회귀 (exit_at_mean)
  - 보유시간 초과 / 장마감 강제청산
"""
from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, time

from .config import StrategyConfig
from .indicators import atr_pct, bollinger, ema_series, rsi, vwap_bands
from .models import Bar, Position


def _t(s: str) -> time:
    h, m = s.split(":")
    return time(int(h), int(m))


@dataclass
class Signal:
    action: str  # "BUY" | "SELL" | "HOLD"
    reason: str = ""
    kind: str = ""  # SELL 종류: "profit"(지정가 가능) / "stop"·"force"·"time"(즉시 시장가)


class MeanReversionStrategy:
    def __init__(self, cfg: StrategyConfig):
        self.cfg = cfg
        self.entry_start = _t(cfg.entry_start)
        self.entry_end = _t(cfg.entry_end)
        self.force_exit = _t(cfg.force_exit)
        self.lunch = (_t(cfg.lunch_start), _t(cfg.lunch_end)) if cfg.skip_lunch else None

    def can_enter_now(self, now: datetime) -> bool:
        t = now.time()
        if self.lunch and self.lunch[0] <= t < self.lunch[1]:
            return False
        return self.entry_start <= t <= self.entry_end

    def must_exit_now(self, now: datetime) -> bool:
        return now.time() >= self.force_exit

    def resample(self, bars: list[Bar]) -> list[Bar]:
        """1분봉 → bar_minutes 분봉 (마지막 봉은 아직 만들어지는 중일 수 있음)"""
        n = self.cfg.bar_minutes
        if n <= 1 or not bars:
            return bars
        out: list[Bar] = []
        key = None
        for b in bars:
            k = (b.time.date(), (b.time.hour * 60 + b.time.minute) // n)
            if k != key:
                out.append(Bar(b.time, b.open, b.high, b.low, b.close, b.volume))
                key = k
            else:
                o = out[-1]
                o.high, o.low, o.close, o.volume = max(o.high, b.high), min(o.low, b.low), b.close, o.volume + b.volume
        return out

    @staticmethod
    def _today(bars: list[Bar]) -> list[Bar]:
        d = bars[-1].time.date()
        return [b for b in bars if b.time.date() == d]

    def targets(self, bars: list[Bar]) -> tuple[float, float]:
        """(익절%, 손절%) — use_atr 면 종목 변동성에 맞춰 조절"""
        c = self.cfg
        if not c.use_atr:
            return c.take_profit_pct, c.stop_loss_pct
        a = atr_pct(self.resample(bars), 14)
        if a is None:
            return c.take_profit_pct, c.stop_loss_pct
        tp = min(max(a * c.tp_atr, c.min_tp_pct), c.max_tp_pct)
        sl = min(max(a * c.sl_atr, c.min_sl_pct), c.max_sl_pct)
        return tp, sl

    # ---------------- 추세형 진입 (눌림목 / 돌파) ----------------
    def _trend_entry(self, bars: list[Bar]) -> Signal:
        c = self.cfg
        today = self._today(bars)
        if len(today) < 20:
            return Signal("HOLD", "데이터 부족")
        last, prev = today[-1], today[-2]
        day_open = today[0].open
        day_chg = (last.close - day_open) / day_open * 100
        if day_chg < c.trend_min_day_change_pct or day_chg > c.trend_max_day_change_pct:
            return Signal("HOLD")
        vb = vwap_bands(today, 2.0)
        if vb is None:
            return Signal("HOLD")
        vwap = vb[0]
        closes = [b.close for b in today]
        ema = ema_series(closes, 20)
        vols = [b.volume for b in today[-21:-1]]
        avg_vol = sum(vols) / len(vols) if vols else 0

        if c.entry_mode == "pullback":
            if ema[-1] <= ema[-11]:                       # 20분 평균선이 올라가는 중이어야 함
                return Signal("HOLD")
            if last.close < vwap:                          # VWAP 아래로 깨지면 눌림이 아니라 하락
                return Signal("HOLD")
            look = today[-c.pb_lookback:]
            recent_high = max(b.high for b in look)
            day_high = max(b.high for b in today)
            if recent_high < day_high * (1 - 0.005):       # 최근에 고점을 찍은 '살아있는' 종목만
                return Signal("HOLD")
            dip_low = min(b.low for b in today[-5:])
            depth = (recent_high - dip_low) / recent_high * 100
            if not (c.pb_min_depth_pct <= depth <= c.pb_max_depth_pct):
                return Signal("HOLD")
            support = max(ema[-1], vwap)
            if min(b.low for b in today[-3:]) > support * (1 + c.pb_touch_pct / 100):
                return Signal("HOLD")                      # 지지선(20분선/VWAP) 근처까지 안 내려옴
            if not (last.close > prev.close and last.close > last.open):
                return Signal("HOLD")                      # 양봉 반등 확인
            if c.vol_confirm > 0 and (avg_vol <= 0 or last.volume < avg_vol * c.vol_confirm):
                return Signal("HOLD")
            return Signal("BUY", f"눌림목 반등 (시가대비 {day_chg:+.1f}%, 눌림 {depth:.1f}%)")

        # breakout
        prior_high = max(b.high for b in today[-c.bo_lookback - 1:-1])
        if last.close <= prior_high:
            return Signal("HOLD")
        if avg_vol <= 0 or last.volume < avg_vol * c.bo_vol_mult:
            return Signal("HOLD")
        if (last.close - vwap) / vwap * 100 > c.bo_max_ext_pct:
            return Signal("HOLD")                          # 이미 너무 멀리 간 종목은 추격 안 함
        return Signal("BUY", f"고점 돌파 + 거래량 {last.volume / avg_vol:.1f}배 (시가대비 {day_chg:+.1f}%)")

    def entry_signal(self, bars: list[Bar], now: datetime) -> Signal:
        c = self.cfg
        if not self.can_enter_now(now):
            return Signal("HOLD", "진입 시간 아님")
        bars = self.resample(bars)
        if c.entry_mode in ("pullback", "breakout"):
            return self._trend_entry(bars)
        need = max(c.bb_period, c.rsi_period + 1) + 1
        if len(bars) < need:
            return Signal("HOLD", "데이터 부족")
        closes = [b.close for b in bars]
        r = rsi(closes, c.rsi_period)
        if r is None or r >= c.rsi_buy_below:
            return Signal("HOLD")
        last, prev = bars[-1], bars[-2]
        if not last.close > prev.close:
            return Signal("HOLD")
        today = self._today(bars)

        if c.entry_mode == "vwap":
            vb = vwap_bands(today, c.vwap_k)
            if vb is None:
                return Signal("HOLD")
            vwap, lower, _ = vb
            if min(prev.low, last.low) > lower:
                return Signal("HOLD")
            why = f"VWAP 하단 터치 후 반등 (RSI {r:.0f}, VWAP {vwap:,.0f})"
        else:
            bb = bollinger(closes, c.bb_period, c.bb_k)
            if bb is None or min(prev.low, last.low) > bb[0]:
                return Signal("HOLD")
            why = f"볼린저 하단 터치 후 반등 (RSI {r:.0f})"

        if c.vol_confirm > 0:
            vols = [b.volume for b in bars[-21:-1]]
            avg = sum(vols) / len(vols) if vols else 0
            if avg <= 0 or last.volume < avg * c.vol_confirm:
                return Signal("HOLD")
        if c.min_day_change_pct > -100 and today and (
                not c.min_day_change_from or now.time() >= _t(c.min_day_change_from)):
            day_open = today[0].open
            if (last.close - day_open) / day_open * 100 < c.min_day_change_pct:
                return Signal("HOLD")
        if c.max_drop_from_high_pct > 0 and today:
            hi = max(b.high for b in today)
            if (hi - last.close) / hi * 100 > c.max_drop_from_high_pct:
                return Signal("HOLD")
        return Signal("BUY", why)

    def exit_signal(self, pos: Position, bars: list[Bar], now: datetime,
                    round_trip_cost_pct: float) -> Signal:
        c = self.cfg
        price = bars[-1].close
        bars = self.resample(bars)
        pos.peak = max(pos.peak or pos.entry_price, bars[-1].high if c.peak_uses_high else price)
        pnl_pct = (price - pos.entry_price) / pos.entry_price * 100
        peak_pct = (pos.peak - pos.entry_price) / pos.entry_price * 100
        tp, sl = pos.tp_pct or c.take_profit_pct, pos.sl_pct or c.stop_loss_pct

        if self.must_exit_now(now):
            return Signal("SELL", f"장마감 강제청산 ({pnl_pct:+.2f}%)", "force")
        if pnl_pct <= -sl:
            return Signal("SELL", f"손절 {pnl_pct:+.2f}%", "stop")
        if c.trail_start_pct > 0 and peak_pct >= c.trail_start_pct:
            if peak_pct - pnl_pct >= c.trail_gap_pct:
                return Signal("SELL", f"트레일링 익절 {pnl_pct:+.2f}% (고점 {peak_pct:+.2f}%)", "profit")
        elif pnl_pct >= tp:
            return Signal("SELL", f"익절 {pnl_pct:+.2f}%", "profit")
        if c.trail_start_pct > 0 and pnl_pct >= c.max_tp_pct * 2:
            return Signal("SELL", f"급등 익절 {pnl_pct:+.2f}%", "profit")
        if c.breakeven_after_pct > 0 and peak_pct >= c.breakeven_after_pct and pnl_pct <= round_trip_cost_pct:
            return Signal("SELL", f"본전 지키기 {pnl_pct:+.2f}% (고점 {peak_pct:+.2f}%)", "stop")
        if c.exit_at_mean and pnl_pct > round_trip_cost_pct:
            today = self._today(bars)
            if c.entry_mode == "vwap":
                vb = vwap_bands(today, c.vwap_k)
                target = vb[2] if (vb and c.exit_at_mean == "upper") else (vb[0] if vb else None)
            else:
                bb = bollinger([b.close for b in bars], c.bb_period, c.bb_k)
                target = (bb[2] if c.exit_at_mean == "upper" else bb[1]) if bb else None
            if target and price >= target:
                return Signal("SELL", f"평균회귀 목표 도달 {pnl_pct:+.2f}%", "profit")
        held_min = (now - pos.entry_time).total_seconds() / 60
        if held_min >= c.max_hold_minutes:
            # 12/21 사용자 요청("바꿔"): 시간 초과 정리는 바로 시장가. 지정가로 1분 기다리면
            #   실전 5번 중 3번 안 팔렸고 그 사이 더 밀림 (오리온 115,100 → 114,500, 한국항공우주 97,200 → 97,000)
            return Signal("SELL", f"보유시간 초과({held_min:.0f}분) {pnl_pct:+.2f}%", "time")
        return Signal("HOLD")
