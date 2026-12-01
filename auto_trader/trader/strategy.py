"""단타 전략: '떨어졌을 때 사서 반등하면 판다' (평균회귀).

매수 조건 (모두 만족)
  1. 현재가가 볼린저밴드 하단 이하로 내려옴  → 평소보다 많이 떨어짐
  2. RSI 가 기준(기본 35) 미만               → 과매도
  3. 직전 봉보다 종가가 올라옴(반등 시작)     → 떨어지는 칼날 잡기 방지

매도 조건 (하나라도 만족)
  - 익절: 진입가 대비 +take_profit_pct
  - 손절: 진입가 대비 -stop_loss_pct
  - 볼린저 상단 도달 (수익 중일 때만)
  - 보유시간 초과 (반등이 안 나오면 묶여있지 말고 정리)
  - 장 마감 강제청산 시각
"""
from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, time

from .config import StrategyConfig
from .indicators import bollinger, rsi
from .models import Bar, Position


def _t(s: str) -> time:
    h, m = s.split(":")
    return time(int(h), int(m))


@dataclass
class Signal:
    action: str  # "BUY" | "SELL" | "HOLD"
    reason: str = ""


class MeanReversionStrategy:
    def __init__(self, cfg: StrategyConfig):
        self.cfg = cfg
        self.entry_start = _t(cfg.entry_start)
        self.entry_end = _t(cfg.entry_end)
        self.force_exit = _t(cfg.force_exit)

    def can_enter_now(self, now: datetime) -> bool:
        return self.entry_start <= now.time() <= self.entry_end

    def must_exit_now(self, now: datetime) -> bool:
        return now.time() >= self.force_exit

    def entry_signal(self, bars: list[Bar], now: datetime) -> Signal:
        if not self.can_enter_now(now):
            return Signal("HOLD", "진입 시간 아님")
        need = max(self.cfg.bb_period, self.cfg.rsi_period + 1) + 1
        if len(bars) < need:
            return Signal("HOLD", "데이터 부족")
        closes = [b.close for b in bars]
        bb = bollinger(closes, self.cfg.bb_period, self.cfg.bb_k)
        r = rsi(closes, self.cfg.rsi_period)
        if bb is None or r is None:
            return Signal("HOLD", "지표 계산 불가")
        lower, mid, upper = bb
        last, prev = bars[-1], bars[-2]
        # 직전 봉 저가가 밴드 하단을 찍었고, 이번 봉은 반등
        touched_lower = min(prev.low, last.low) <= lower
        bouncing = last.close > prev.close
        if touched_lower and r < self.cfg.rsi_buy_below and bouncing:
            return Signal("BUY", f"하단밴드 터치 후 반등 (RSI {r:.1f}, 하단 {lower:,.0f})")
        return Signal("HOLD")

    def exit_signal(self, pos: Position, bars: list[Bar], now: datetime,
                    round_trip_cost_pct: float) -> Signal:
        price = bars[-1].close
        pnl_pct = (price - pos.entry_price) / pos.entry_price * 100
        if self.must_exit_now(now):
            return Signal("SELL", f"장마감 강제청산 ({pnl_pct:+.2f}%)")
        if pnl_pct >= self.cfg.take_profit_pct:
            return Signal("SELL", f"익절 {pnl_pct:+.2f}%")
        if pnl_pct <= -self.cfg.stop_loss_pct:
            return Signal("SELL", f"손절 {pnl_pct:+.2f}%")
        closes = [b.close for b in bars]
        bb = bollinger(closes, self.cfg.bb_period, self.cfg.bb_k)
        if bb is not None and price >= bb[2] and pnl_pct > round_trip_cost_pct:
            return Signal("SELL", f"상단밴드 도달 익절 {pnl_pct:+.2f}%")
        held_min = (now - pos.entry_time).total_seconds() / 60
        if held_min >= self.cfg.max_hold_minutes:
            return Signal("SELL", f"보유시간 초과({held_min:.0f}분) {pnl_pct:+.2f}%")
        return Signal("HOLD")
