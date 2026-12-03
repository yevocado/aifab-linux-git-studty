"""그날 뉴스로 종목 거르기 (네이버 검색 API 사용).

네이버 개발자센터(https://developers.naver.com)에서 '검색' API 애플리케이션을
만들면 Client ID/Secret 을 무료로 받을 수 있다.
"""
from __future__ import annotations

import html
import logging
import re
from datetime import datetime, timedelta, timezone
from email.utils import parsedate_to_datetime

import requests

from .config import NaverConfig, ScreenerConfig

log = logging.getLogger(__name__)
_TAG = re.compile(r"<[^>]+>")


def _clean(s: str) -> str:
    return html.unescape(_TAG.sub("", s or ""))


class NewsScanner:
    URL = "https://openapi.naver.com/v1/search/news.json"

    def __init__(self, naver: NaverConfig, cfg: ScreenerConfig):
        self.naver = naver
        self.cfg = cfg
        self.enabled = bool(naver.client_id and naver.client_secret)
        if not self.enabled:
            log.warning("네이버 API 키가 없어서 뉴스 필터 없이 진행합니다")

    def _search(self, query: str, display: int = 30) -> list[dict]:
        if not self.enabled:
            return []
        r = requests.get(self.URL, params={"query": query, "display": display, "sort": "date"},
                         headers={"X-Naver-Client-Id": self.naver.client_id,
                                  "X-Naver-Client-Secret": self.naver.client_secret}, timeout=10)
        if r.status_code in (401, 403):
            # 키가 틀렸거나 '검색' API 사용 설정이 안 된 경우 → 오늘은 뉴스 없이 (같은 경고 반복 안 함)
            self.enabled = False
            log.warning("네이버 뉴스 API 인증 실패(HTTP %s) — 키 확인 필요. 오늘은 뉴스 없이 기본 종목으로 진행",
                        r.status_code)
            return []
        r.raise_for_status()
        cutoff = datetime.now(timezone.utc) - timedelta(hours=self.cfg.news_lookback_hours)
        items = []
        for it in r.json().get("items", []):
            try:
                pub = parsedate_to_datetime(it["pubDate"])
            except Exception:
                continue
            if pub < cutoff:
                continue
            items.append({"title": _clean(it.get("title")), "desc": _clean(it.get("description")), "pub": pub})
        return items

    def fetch(self, stock_name: str) -> list[dict]:
        """특정 종목 관련 최근 뉴스"""
        return [it for it in self._search(f"{stock_name} 주가")
                if stock_name in it["title"] or stock_name in it["desc"]]  # 이름만 스친 기사 제외

    def discover(self, matcher) -> list[tuple]:
        """오늘 뉴스(특징주·급등 등)에 많이 나온 종목 찾기 → [(Stock, 언급횟수)] 많은 순"""
        counts: dict[str, list] = {}
        for q in self.cfg.discover_queries:
            try:
                items = self._search(q, display=100)
            except Exception as e:
                log.warning("뉴스 검색 실패 '%s': %s", q, e)
                continue
            for it in items:
                for st in matcher.find(it["title"]):  # 제목에 나온 종목만 (본문은 잡음이 많음)
                    counts.setdefault(st.code, [st, 0])[1] += 1
        ranked = sorted(counts.values(), key=lambda x: x[1], reverse=True)
        return [(st, n) for st, n in ranked][: self.cfg.candidates_from_news]

    def score(self, items: list[dict]) -> tuple[float, str]:
        """(점수, 제외사유). 제외사유가 있으면 그 종목은 매매하지 않음."""
        score = 0.0
        for it in items:
            text = it["title"] + " " + it["desc"]
            for bad in self.cfg.blacklist_keywords:
                if bad in text:
                    return -999, f"악재 뉴스: '{bad}' — {it['title'][:40]}"
            score += 1  # 뉴스가 많을수록 관심 ↑ → 출렁임 ↑
            score += sum(2 for good in self.cfg.positive_keywords if good in text)
        return score, ""
