"""가짜 장(場) 데이터로 엔진을 돌려보는 시뮬레이터/백테스트.

- 실제 데이터 CSV 가 있으면 그걸로 (컬럼: time,open,high,low,close,volume)
- 없으면 '오르락내리락' 하는 가상 분봉을 만들어서 테스트
※ 가상 데이터 결과는 '프로그램이 제대로 돈다'는 확인용이지, 실제 수익을 의미하지 않음!
"""
from __future__ import annotations

import csv
import random
from datetime import datetime, timedelta

from .broker import PaperBroker
from .config import Settings
from .engine import Engine
from .models import Bar, Candidate


def synthetic_day(day: datetime, start_price: float, seed: int,
                  swing_pct: float = 1.5, drift_pct: float = 0.0) -> list[Bar]:
    """09:00~15:30 1분봉. 평균으로 돌아가려는 성질(OU 과정) + 잡음."""
    rng = random.Random(seed)
    bars = []
    mean = start_price
    price = start_price
    t = day.replace(hour=9, minute=0, second=0, microsecond=0)
    sigma = start_price * swing_pct / 100 / 3
    for i in range(390):
        mean *= 1 + drift_pct / 100 / 390
        # 평균회귀 + 랜덤 충격 + 가끔 큰 출렁임
        shock = rng.gauss(0, sigma)
        if rng.random() < 0.03:
            shock *= 4
        new = price + 0.08 * (mean - price) + shock
        hi = max(price, new) + abs(rng.gauss(0, sigma * 0.3))
        lo = min(price, new) - abs(rng.gauss(0, sigma * 0.3))
        bars.append(Bar(t + timedelta(minutes=i), round(price), round(hi), round(lo), round(new),
                        int(abs(rng.gauss(10000, 3000)))))
        price = new
    return bars


def load_csv(path: str) -> list[Bar]:
    bars = []
    with open(path, encoding="utf-8") as f:
        for row in csv.DictReader(f):
            bars.append(Bar(datetime.fromisoformat(row["time"]), float(row["open"]), float(row["high"]),
                            float(row["low"]), float(row["close"]), int(float(row.get("volume") or 0))))
    return bars


def run_day(settings: Settings, day_bars: dict[str, list[Bar]], names: dict[str, str] | None = None,
            cash: float = 3_000_000, quiet: bool = False) -> Engine:
    """하루치 분봉(종목별)을 1분씩 흘려보내며 엔진 실행."""
    broker = PaperBroker(cash=cash)
    eng = Engine(broker, settings, persist=False)
    names = names or {}
    eng.watch = [Candidate(code=c, name=names.get(c, c)) for c in day_bars]
    length = min(len(b) for b in day_bars.values())
    first_code = next(iter(day_bars))
    eng.day = day_bars[first_code][0].time.date().isoformat()
    for i in range(1, length + 1):
        for code, bars in day_bars.items():
            broker.feed(code, bars[:i])
        now = day_bars[first_code][i - 1].time
        eng.step(now)
        if eng.done_for_today:
            break
    if eng.positions:  # 데이터 끝 = 장 끝
        eng.close_all("데이터 종료", now)
    return eng


def backtest_synthetic(settings: Settings, days: int = 20, symbols: int = 3, seed: int = 42) -> list[Engine]:
    rng = random.Random(seed)
    base = datetime(2026, 1, 5)
    results = []
    d = 0
    while len(results) < days:
        day = base + timedelta(days=d)
        d += 1
        if day.weekday() >= 5:
            continue
        day_bars = {}
        for s in range(symbols):
            code = f"SIM{s:03d}"
            day_bars[code] = synthetic_day(day, rng.choice([5_000, 12_000, 31_000, 74_000]),
                                           seed=rng.randint(0, 10**9),
                                           swing_pct=rng.uniform(0.8, 2.5),
                                           drift_pct=rng.uniform(-3, 3))
        results.append(run_day(settings, day_bars))
    return results
