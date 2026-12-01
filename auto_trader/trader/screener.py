"""오늘 매매할 종목 고르기.

1) 거래량 상위 종목 = 오늘 사람들이 몰리는 종목
2) 뉴스 체크: 악재 있으면 제외, 이슈 많으면 가산점
3) 오늘 분봉으로 '오르락내리락' 점수 계산 → 추세로 한방향만 가는 종목은 제외
4) 점수 높은 순으로 N개 선택
"""
from __future__ import annotations

import logging

from .broker import Broker
from .config import ScreenerConfig
from .indicators import swing_score
from .models import Candidate
from .news import NewsScanner

log = logging.getLogger(__name__)


class Screener:
    def __init__(self, broker: Broker, news: NewsScanner, cfg: ScreenerConfig):
        self.broker = broker
        self.news = news
        self.cfg = cfg

    def pick(self, extra_codes: list[tuple[str, str]] | None = None) -> list[Candidate]:
        """extra_codes: [(코드, 이름)] 직접 넣고 싶은 종목"""
        raw: list[dict] = []
        try:
            raw = self.broker.volume_rank()[: self.cfg.candidates_from_volume_rank]
        except Exception as e:  # 모의투자 서버는 순위 API가 안 될 수 있음
            log.warning("거래량 순위 조회 실패(%s) — 관심종목만 사용", e)
        seen = {r["code"] for r in raw}
        for code, name in extra_codes or []:
            if code not in seen:
                raw.append({"code": code, "name": name, "price": 0, "change_pct": 0, "volume": 0})

        results: list[Candidate] = []
        for r in raw:
            c = Candidate(code=r["code"], name=r["name"], price=r["price"],
                          change_pct=r["change_pct"], volume=r["volume"])
            # ETF/ETN/스팩/우선주 대충 거르기
            if any(k in c.name for k in ("KODEX", "TIGER", "KBSTAR", "ACE", "ETN", "스팩", "레버리지", "인버스")) \
                    or c.name.endswith("우"):
                c.excluded_reason = "ETF/스팩/우선주"
                results.append(c)
                continue
            if abs(c.change_pct) > self.cfg.max_change_pct:
                c.excluded_reason = f"등락률 과다 {c.change_pct:+.1f}%"
                results.append(c)
                continue
            try:
                bars = self.broker.get_minute_bars(c.code, 120)
            except Exception as e:
                c.excluded_reason = f"분봉 조회 실패: {e}"
                results.append(c)
                continue
            if not bars:
                c.excluded_reason = "분봉 없음"
                results.append(c)
                continue
            c.price = bars[-1].close
            if not (self.cfg.min_price <= c.price <= self.cfg.max_price):
                c.excluded_reason = f"가격 범위 밖 {c.price:,.0f}"
                results.append(c)
                continue
            score, range_pct, crosses, trend = swing_score(
                [b.close for b in bars], [b.high for b in bars], [b.low for b in bars])
            c.range_pct = range_pct
            if range_pct < self.cfg.min_range_pct:
                c.excluded_reason = f"움직임 작음 {range_pct:.1f}%"
            elif range_pct > self.cfg.max_range_pct:
                c.excluded_reason = f"너무 과격 {range_pct:.1f}%"
            elif trend > 0.7:
                c.excluded_reason = f"한방향 추세 (trend {trend:.2f})"
            if c.excluded_reason:
                results.append(c)
                continue
            try:
                items = self.news.fetch(c.name)
                c.news_count = len(items)
                c.headlines = [i["title"] for i in items[:3]]
                c.news_score, reason = self.news.score(items)
                if reason:
                    c.excluded_reason = reason
                    results.append(c)
                    continue
            except Exception as e:
                log.warning("%s 뉴스 조회 실패: %s", c.name, e)
            # 뉴스 점수는 최대 1.5배까지 가산
            c.swing_score = score * (1 + min(c.news_score, 10) * 0.05)
            log.info("후보 %s(%s) 변동 %.1f%% 교차 %d회 추세 %.2f 뉴스 %d건 → 점수 %.1f",
                     c.name, c.code, range_pct, crosses, trend, c.news_count, c.swing_score)
            results.append(c)

        picked = sorted((c for c in results if not c.excluded_reason),
                        key=lambda c: c.swing_score, reverse=True)[: self.cfg.watch_count]
        for c in results:
            if c.excluded_reason:
                log.debug("제외 %s(%s): %s", c.name, c.code, c.excluded_reason)
        return picked
