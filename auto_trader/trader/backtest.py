"""실제 1분봉으로 하루 장을 그대로 재현하는 백테스트.

실전과 최대한 같게:
  - 09:25부터 20분마다 '그 시각까지의 데이터만' 보고 감시 종목을 다시 고름 (미래 정보 사용 X)
  - 신호가 난 다음 분의 시가에 1호가 불리하게 체결 (주문 지연 + 시장가 스프레드)
  - 수수료·매도세 반영, 하루 목표/손실한도/연속손실 규칙 그대로 적용
"""
from __future__ import annotations

import bisect
import copy
import logging
from dataclasses import dataclass, field
from datetime import datetime, time, timedelta

from .broker import PaperBroker, tick_size
from .config import Settings
from .engine import Engine
from .indicators import swing_score
from .models import Bar, Candidate, Trade

log = logging.getLogger(__name__)


class ReplayBroker(PaperBroker):
    def __init__(self, day_bars: dict[str, list[Bar]], cash: float, slippage_ticks: int = 1):
        super().__init__(cash=cash, slippage_pct=0.0, slippage_ticks=slippage_ticks)
        self.day = day_bars
        self.times = {c: [b.time for b in bars] for c, bars in day_bars.items()}
        self.now: datetime | None = None

    def _k(self, code: str) -> int:
        return bisect.bisect_right(self.times[code], self.now)

    def get_minute_bars(self, code: str, count: int = 60) -> list[Bar]:
        if code not in self.day:
            return []
        k = self._k(code)
        return self.day[code][max(0, k - count):k]

    def get_price(self, code: str) -> float:
        bars = self.get_minute_bars(code, 1)
        return bars[-1].close if bars else 0.0

    def _fill(self, code: str, side: int) -> float:
        bars = self.day[code]
        k = self._k(code)
        p = bars[k].open if k < len(bars) else bars[-1].close   # 다음 분 시가
        from .broker import tick_size
        return p + side * tick_size(p) * self.slippage_ticks


def screen(broker: ReplayBroker, codes: list[str], s: Settings) -> list[Candidate]:
    sc = s.screener
    scored = []
    for code in codes:
        bars = broker.get_minute_bars(code, 400)
        if len(bars) < 25:
            continue
        price = bars[-1].close
        if not (sc.min_price <= price <= sc.max_price):
            continue
        if tick_size(price) / price * 100 > sc.max_tick_pct:
            continue
        score, rng, crosses, trend = swing_score([b.close for b in bars], [b.high for b in bars],
                                                 [b.low for b in bars])
        if sc.mode == "momentum":
            chg = (price - bars[0].open) / bars[0].open * 100
            if chg < sc.momentum_min_change_pct or chg > s.strategy.trend_max_day_change_pct:
                continue
            vol_now = sum(b.volume for b in bars[-20:])
            vol_all = sum(b.volume for b in bars) / max(len(bars), 1) * 20
            score = chg * (vol_now / vol_all if vol_all else 1)   # 많이 오르고 + 최근 거래가 붙는 종목
        elif rng < sc.min_range_pct or rng > sc.max_range_pct or trend > sc.max_trend_ratio:
            continue
        scored.append((score, Candidate(code=code, name=code, price=price, range_pct=rng, swing_score=score)))
    scored.sort(key=lambda x: x[0], reverse=True)
    return [c for _, c in scored[: sc.watch_count]]


@dataclass
class DayResult:
    day: str
    pnl: float
    trades: list[Trade] = field(default_factory=list)
    halted: str = ""


def run_day(s: Settings, day_bars: dict[str, list[Bar]], market_codes=("069500", "229200"),
            cash: float = 5_000_000) -> DayResult:
    broker = ReplayBroker(day_bars, cash)
    eng = Engine(broker, s, persist=False)
    eng.market_codes = [c for c in market_codes if c in day_bars]
    tradable = [c for c in day_bars if c not in market_codes]
    any_bars = next(iter(day_bars.values()))
    d = any_bars[-1].time.date()   # 전날 봉이 앞에 붙어 있을 수 있음
    eng.day = d.isoformat()
    t = datetime.combine(d, time(9, 0))
    end = datetime.combine(d, time(15, 20))
    fh, fm = map(int, s.screener.first_screen.split(":"))
    next_screen = datetime.combine(d, time(fh, fm))
    while t <= end:
        broker.now = t
        if t >= next_screen:
            eng.watch = screen(broker, tradable, s)
            next_screen = t + timedelta(minutes=s.screener.rescreen_minutes)
        eng.step(t)
        if eng.done_for_today:
            break
        t += timedelta(minutes=1)
    if eng.positions:
        eng.close_all("데이터 종료", t)
    return DayResult(eng.day, eng.realized_pnl, eng.trades, eng.halted_reason)


def with_warmup(dataset: dict, n: int = 150) -> dict:
    """각 날짜의 종목 봉 앞에 전날 마지막 n개 봉을 붙임 (실시간에서 warmup_prev_day 와 같은 효과)"""
    out, prev = {}, None
    for d in sorted(dataset):
        out[d] = {c: (prev[c][-n:] if prev and c in prev else []) + bars for c, bars in dataset[d].items()}
        prev = dataset[d]
    return out


def run_all(s: Settings, dataset: dict) -> list[DayResult]:
    return [run_day(copy.deepcopy(s), bars) for bars in dataset.values()]


def summarize(results: list[DayResult], target: float) -> dict:
    trades = [t for r in results for t in r.trades]
    n = len(trades)
    wins = [t for t in trades if t.pnl > 0]
    pnl = sum(r.pnl for r in results)
    gross_win = sum(t.pnl for t in wins)
    gross_loss = -sum(t.pnl for t in trades if t.pnl <= 0)
    return {
        "days": len(results),
        "pnl": pnl,
        "per_day": pnl / max(len(results), 1),
        "trades": n,
        "win_rate": len(wins) / n * 100 if n else 0,
        "avg_trade": pnl / n if n else 0,
        "profit_factor": gross_win / gross_loss if gross_loss else float("inf") if gross_win else 0,
        "hit_days": sum(r.pnl >= target for r in results),
        "loss_days": sum(r.pnl < 0 for r in results),
        "worst_day": min((r.pnl for r in results), default=0),
    }
