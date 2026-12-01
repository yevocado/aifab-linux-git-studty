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

    def fetch(self, stock_name: str) -> list[dict]:
        if not self.enabled:
            return []
        r = requests.get(self.URL, params={"query": f"{stock_name} 주가", "display": 30, "sort": "date"},
                         headers={"X-Naver-Client-Id": self.naver.client_id,
                                  "X-Naver-Client-Secret": self.naver.client_secret}, timeout=10)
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
            title = _clean(it.get("title"))
            desc = _clean(it.get("description"))
            if stock_name not in title and stock_name not in desc:
                continue  # 이름만 스친 기사 제외
            items.append({"title": title, "desc": desc, "pub": pub})
        return items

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
