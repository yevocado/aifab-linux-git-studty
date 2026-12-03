"""오늘 매매할 종목 고르기.

1) 후보 모으기
   - 오늘 뉴스(특징주·급등·수주…) 제목에 많이 나온 종목   ← 나무증권은 이게 주 후보
   - 거래량 상위 종목 (한국투자증권 API 만 지원)
   - 직접 넣은 관심종목(--watch)
2) 뉴스 체크: 악재 있으면 제외, 이슈 많으면 가산점
3) 오늘 분봉으로 '오르락내리락' 점수 계산 → 추세로 한방향만 가는 종목은 제외
4) 점수 높은 순으로 N개 선택
"""
from __future__ import annotations

import logging

from .broker import Broker, tick_size
from .config import ScreenerConfig
from .indicators import swing_score
from .master import NameMatcher, load_stocks
from .models import Candidate
from .news import NewsScanner

log = logging.getLogger(__name__)


class Screener:
    def __init__(self, broker: Broker, news: NewsScanner, cfg: ScreenerConfig):
        self.broker = broker
        self.news = news
        self.cfg = cfg
        self._matcher: NameMatcher | None = None

    def matcher(self) -> NameMatcher | None:
        if self._matcher is None:
            try:
                self._matcher = NameMatcher(load_stocks())
            except Exception as e:
                log.warning("종목마스터 로드 실패: %s — 뉴스 기반 후보 찾기 생략", e)
        return self._matcher

    def pick(self, extra_codes: list[tuple[str, str]] | None = None) -> list[Candidate]:
        """extra_codes: [(코드, 이름)] 직접 넣고 싶은 종목"""
        raw: list[dict] = []
        try:
            raw = self.broker.volume_rank()[: self.cfg.candidates_from_volume_rank]
        except Exception as e:  # 모의투자 서버는 순위 API가 안 될 수 있음
            log.warning("거래량 순위 조회 실패(%s) — 관심종목만 사용", e)
        seen = {r["code"] for r in raw}
        if self.news.enabled and self.matcher():
            for st, mentions in self.news.discover(self.matcher()):
                if st.code not in seen:
                    seen.add(st.code)
                    raw.append({"code": st.code, "name": st.name, "price": 0, "change_pct": 0, "volume": 0})
                    log.info("뉴스 후보 %s(%s) — 오늘 기사 제목 %d건", st.name, st.code, mentions)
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
            check = getattr(self.broker, "warning_reason", None)
            if check:
                try:
                    if reason := check(c.code):
                        c.excluded_reason = reason
                        results.append(c)
                        continue
                except Exception as e:
                    log.warning("%s 상태 조회 실패: %s", c.name, e)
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
            if tick_size(c.price) / c.price * 100 > self.cfg.max_tick_pct:
                c.excluded_reason = f"호가단위가 커서 비용 큼 ({tick_size(c.price) / c.price * 100:.2f}%)"
                results.append(c)
                continue
            score, range_pct, crosses, trend = swing_score(
                [b.close for b in bars], [b.high for b in bars], [b.low for b in bars])
            c.range_pct = range_pct
            if range_pct < self.cfg.min_range_pct:
                c.excluded_reason = f"움직임 작음 {range_pct:.1f}%"
            elif range_pct > self.cfg.max_range_pct:
                c.excluded_reason = f"너무 과격 {range_pct:.1f}%"
            elif trend > self.cfg.max_trend_ratio:
                c.excluded_reason = f"한방향 추세 (trend {trend:.2f})"
            if c.excluded_reason:
                results.append(c)
                continue
            try:
                items = self.news.fetch(c.name, c.code)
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
