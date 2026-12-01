"""기술적 지표 (외부 라이브러리 없이 순수 파이썬)."""
from __future__ import annotations

import math
from typing import Sequence


def sma(values: Sequence[float], period: int) -> float | None:
    if len(values) < period:
        return None
    return sum(values[-period:]) / period


def bollinger(values: Sequence[float], period: int = 20, k: float = 2.0):
    """(하단, 중간, 상단) 밴드. 데이터 부족하면 None."""
    if len(values) < period:
        return None
    window = values[-period:]
    mid = sum(window) / period
    std = math.sqrt(sum((v - mid) ** 2 for v in window) / period)
    return mid - k * std, mid, mid + k * std


def rsi(values: Sequence[float], period: int = 14) -> float | None:
    """Wilder 방식 RSI."""
    if len(values) < period + 1:
        return None
    gains, losses = 0.0, 0.0
    for i in range(1, period + 1):
        diff = values[i] - values[i - 1]
        gains += max(diff, 0)
        losses += max(-diff, 0)
    avg_gain, avg_loss = gains / period, losses / period
    for i in range(period + 1, len(values)):
        diff = values[i] - values[i - 1]
        avg_gain = (avg_gain * (period - 1) + max(diff, 0)) / period
        avg_loss = (avg_loss * (period - 1) + max(-diff, 0)) / period
    if avg_loss == 0:
        return 100.0
    rs = avg_gain / avg_loss
    return 100 - 100 / (1 + rs)


def swing_score(closes: Sequence[float], highs: Sequence[float], lows: Sequence[float],
                ma_period: int = 20) -> tuple[float, float, int, float]:
    """'오르락내리락' 정도를 점수화.

    반환: (score, range_pct, ma_crosses, trend_ratio)
      - range_pct   : (최고-최저)/첫가격 %  → 움직임이 커야 먹을 게 있음
      - ma_crosses  : 이동평균선을 위아래로 교차한 횟수 → 많을수록 출렁임
      - trend_ratio : |끝-처음| / (최고-최저) → 1에 가까우면 한방향 추세(단타 역추세 매매에 불리)
    """
    if len(closes) < ma_period + 5:
        return 0.0, 0.0, 0, 1.0
    hi, lo = max(highs), min(lows)
    first = closes[0]
    if first <= 0 or hi <= lo:
        return 0.0, 0.0, 0, 1.0
    range_pct = (hi - lo) / first * 100
    crosses = 0
    prev_side = None
    for i in range(ma_period, len(closes)):
        ma = sum(closes[i - ma_period:i]) / ma_period
        side = closes[i] > ma
        if prev_side is not None and side != prev_side:
            crosses += 1
        prev_side = side
    trend_ratio = abs(closes[-1] - first) / (hi - lo)
    score = range_pct * crosses * (1 - trend_ratio)
    return score, range_pct, crosses, trend_ratio


def vwap_bands(bars, k: float = 2.0):
    """당일 VWAP 와 밴드. (vwap, 하단, 상단). 거래량 0이면 종가 평균으로 대체."""
    if len(bars) < 10:
        return None
    pv = vol = 0.0
    devs = []
    for b in bars:
        tp = (b.high + b.low + b.close) / 3
        v = max(b.volume, 1)
        pv += tp * v
        vol += v
        devs.append((b.close, pv / vol))
    vwap = pv / vol
    var = sum((c - w) ** 2 for c, w in devs) / len(devs)
    sd = math.sqrt(var)
    return vwap, vwap - k * sd, vwap + k * sd


def atr_pct(bars, period: int = 14) -> float | None:
    """최근 1분봉 평균 진폭(ATR)을 가격 대비 % 로."""
    if len(bars) < period + 1:
        return None
    trs = []
    for i in range(len(bars) - period, len(bars)):
        b, p = bars[i], bars[i - 1]
        trs.append(max(b.high - b.low, abs(b.high - p.close), abs(b.low - p.close)))
    return sum(trs) / period / bars[-1].close * 100


def ema_series(values, period: int) -> list[float]:
    if not values:
        return []
    k = 2 / (period + 1)
    out = [values[0]]
    for v in values[1:]:
        out.append(out[-1] + k * (v - out[-1]))
    return out
