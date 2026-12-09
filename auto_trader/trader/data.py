"""실제 1분봉 데이터 모으기 (네이버 증권 차트, 인증 불필요).

- 네이버는 최근 약 7거래일치 1분봉만 줍니다 → 매일 `python main.py collect` 로 받아서 쌓아두면
  시간이 갈수록 백테스트·최적화에 쓸 데이터가 늘어납니다.
- 저장 위치: data/bars/<종목코드>.csv  (time,open,high,low,close,volume)
"""
from __future__ import annotations

import csv
import gzip
import logging
import os
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

import requests

from .models import Bar

log = logging.getLogger(__name__)
URL = "https://api.stock.naver.com/chart/domestic/item/{code}/minute"
DATA_DIR = os.path.join("data", "bars")

# 기본 수집 대상: 거래가 많고 하루 중 출렁임이 큰 편인 종목들 (원하면 --codes 로 바꾸기)
DEFAULT_UNIVERSE = [
    "005930", "000660", "042700", "403870", "058470", "039030", "240810", "036930",  # 반도체
    "373220", "006400", "247540", "086520", "003670", "066970", "005070", "278280",  # 2차전지
    "012450", "047810", "079550", "064350", "272210", "103140",                    # 방산
    "068270", "196170", "028300", "141080", "298380", "087010", "000250", "214450",  # 바이오
    "035420", "035720", "259960", "251270", "041510", "352820", "122870",          # 인터넷/게임/엔터
    "454910", "277810", "108490", "058610", "090360", "348340",                    # 로봇
    "034020", "052690", "267260", "010120", "298040", "042660", "329180", "010140",  # 원전/전력/조선
    "005380", "000270", "012330", "105560", "055550", "006800", "016360",          # 대형주/증권
]


def fetch_minutes(code: str, start: datetime, end: datetime) -> list[Bar]:
    r = requests.get(URL.format(code=code), params={
        "startDateTime": start.strftime("%Y%m%d%H%M"),
        "endDateTime": end.strftime("%Y%m%d%H%M"),
    }, timeout=20, headers={"User-Agent": "Mozilla/5.0"})
    r.raise_for_status()
    bars = []
    for row in r.json() or []:
        t = datetime.strptime(row["localDateTime"], "%Y%m%d%H%M%S")
        if not ("0900" <= t.strftime("%H%M") <= "1530"):
            continue
        c = float(row["currentPrice"])
        bars.append(Bar(t, float(row.get("openPrice") or c), float(row.get("highPrice") or c),
                        float(row.get("lowPrice") or c), c, int(row.get("accumulatedTradingVolume") or 0)))
    return bars


def _open(path: str, mode: str):
    if path.endswith(".gz"):
        return gzip.open(path, mode + "t", newline="", encoding="utf-8")
    return open(path, mode, newline="", encoding="utf-8")


def save_bars(code: str, bars: list[Bar], data_dir: str = DATA_DIR, compress: bool = False) -> int:
    """기존 파일과 합쳐 저장. 새로 추가된 봉 개수 반환. compress=True 면 .csv.gz"""
    os.makedirs(data_dir, exist_ok=True)
    path = os.path.join(data_dir, f"{code}.csv" + (".gz" if compress else ""))
    old = {b.time: b for b in load_bars(path)} if os.path.exists(path) else {}
    before = len(old)
    for b in bars:
        old[b.time] = b
    with _open(path, "w") as f:
        w = csv.writer(f)
        w.writerow(["time", "open", "high", "low", "close", "volume"])
        for t in sorted(old):
            b = old[t]
            w.writerow([t.isoformat(), b.open, b.high, b.low, b.close, b.volume])
    return len(old) - before


def load_bars(path: str) -> list[Bar]:
    with _open(path, "r") as f:
        return [Bar(datetime.fromisoformat(r["time"]), float(r["open"]), float(r["high"]), float(r["low"]),
                    float(r["close"]), int(float(r["volume"]))) for r in csv.DictReader(f)]


def collect(codes: list[str], days: int = 10, data_dir: str = DATA_DIR, compress: bool = False) -> None:
    end = datetime.now(ZoneInfo("Asia/Seoul")).replace(tzinfo=None)
    start = end - timedelta(days=days)
    for code in codes:
        try:
            added = save_bars(code, fetch_minutes(code, start, end), data_dir, compress)
            log.info("%s: 새 1분봉 %d개 저장", code, added)
        except Exception as e:
            log.warning("%s 수집 실패: %s", code, e)


def load_dataset(data_dir: str = DATA_DIR) -> dict[str, dict]:
    """{날짜: {종목코드: [Bar...]}} — 하루 봉이 너무 적은 날(반나절 등)은 제외"""
    out: dict = {}
    if not os.path.isdir(data_dir):
        return out
    for fn in sorted(os.listdir(data_dir)):
        if not fn.endswith((".csv", ".csv.gz")):
            continue
        code = fn.split(".")[0]
        by_day: dict = {}
        for b in load_bars(os.path.join(data_dir, fn)):
            by_day.setdefault(b.time.date(), []).append(b)
        for day, bars in by_day.items():
            if len(bars) >= 300:
                out.setdefault(day, {})[code] = bars
    return dict(sorted(out.items()))


class NaverBarFeed:
    """실시간 매매용 1분봉 공급 (백테스트와 같은 데이터 → 결과가 일관됨).

    종목마다 오늘 받은 봉을 기억해 두고, 마지막 몇 분만 다시 받아서 이어 붙임.
    """

    def __init__(self, warmup_prev_day: bool = False, warmup_bars: int = 150):
        self.cache: dict[str, dict[datetime, Bar]] = {}
        self.day = None
        self.warmup_prev_day, self.warmup_bars = warmup_prev_day, warmup_bars

    def get_minute_bars(self, code: str, count: int = 60) -> list[Bar]:
        now = datetime.now(ZoneInfo("Asia/Seoul")).replace(tzinfo=None)
        if self.day != now.date():
            self.cache, self.day = {}, now.date()
        c = self.cache.setdefault(code, {})
        today0 = now.replace(hour=9, minute=0, second=0, microsecond=0)
        if not c and self.warmup_prev_day:
            # 전날(가장 최근 거래일) 마지막 봉들을 앞에 붙임 → 장 시작 직후부터 RSI·볼린저 계산 가능
            bars = fetch_minutes(code, today0 - timedelta(days=5), now)
            prev = [b for b in bars if b.time < today0]
            if prev:
                last_day = prev[-1].time.date()
                prev = [b for b in prev if b.time.date() == last_day][-self.warmup_bars:]
            for b in prev + [b for b in bars if b.time >= today0]:
                c[b.time] = b
        start = (max(c) - timedelta(minutes=2)) if c else today0
        for b in fetch_minutes(code, start, now):
            c[b.time] = b
        keys = sorted(c)[-count:]
        return [c[k] for k in keys]


class FeedBroker:
    """주문·잔고는 증권사, 분봉은 NaverBarFeed 에서. 네이버 실패 시 증권사 분봉으로 대체."""

    def __init__(self, broker, feed: NaverBarFeed | None = None):
        self._broker = broker
        self._feed = feed or NaverBarFeed()

    def get_minute_bars(self, code: str, count: int = 60) -> list[Bar]:
        try:
            bars = self._feed.get_minute_bars(code, count)
            if bars:
                return bars
        except Exception as e:
            log.warning("네이버 분봉 실패(%s) → 증권사 분봉 사용: %s", code, e)
        return self._broker.get_minute_bars(code, count)

    def __getattr__(self, name):
        return getattr(self._broker, name)
