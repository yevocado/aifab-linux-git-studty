"""그날 뉴스로 종목 거르기.

1순위: 네이버 검색 API (키 필요, NAVER_CLIENT_ID/SECRET)
2순위: 키 없이 네이버 증권 뉴스 (주요뉴스 + 종목별 뉴스) — 키가 없거나 인증이 실패하면 자동 사용
  (2026-07 이후 네이버 검색 API 신규 신청은 NAVER API HUB 로 옮겨짐)
"""
from __future__ import annotations

import html
import logging
import re
from datetime import datetime, timedelta, timezone
from email.utils import parsedate_to_datetime
from zoneinfo import ZoneInfo

import requests

from .config import NaverConfig, ScreenerConfig

log = logging.getLogger(__name__)
_TAG = re.compile(r"<[^>]+>")


def _clean(s: str) -> str:
    return html.unescape(_TAG.sub("", s or ""))


class NewsScanner:
    URL = "https://openapi.naver.com/v1/search/news.json"

    STOCK_NEWS = "https://api.stock.naver.com/news/stock/{code}"
    MAIN_NEWS = "https://api.stock.naver.com/news/mainnews"

    def __init__(self, naver: NaverConfig, cfg: ScreenerConfig):
        self.naver = naver
        self.cfg = cfg
        self.api_ok = bool(naver.client_id and naver.client_secret)
        self.enabled = True   # 키가 없어도 네이버 증권 뉴스(키 불필요)로 동작
        if not self.api_ok:
            log.info("네이버 검색 API 키 없음 → 키 없는 네이버 증권 뉴스 사용")

    # ---- 키 없는 네이버 증권 뉴스 ----
    def _cutoff_kst(self) -> datetime:
        now = datetime.now(ZoneInfo("Asia/Seoul")).replace(tzinfo=None)
        return now - timedelta(hours=self.cfg.news_lookback_hours)

    @staticmethod
    def _parse_dt(s: str) -> datetime | None:
        s = (s or "")[:12]
        try:
            return datetime.strptime(s, "%Y%m%d%H%M")
        except ValueError:
            return None

    def _stock_news(self, code: str) -> list[dict]:
        r = requests.get(self.STOCK_NEWS.format(code=code), params={"pageSize": 30},
                         headers={"User-Agent": "Mozilla/5.0"}, timeout=10)
        r.raise_for_status()
        cutoff, items = self._cutoff_kst(), []
        for group in r.json() or []:
            for it in group.get("items", []):
                pub = self._parse_dt(it.get("datetime"))
                if pub and pub >= cutoff:
                    items.append({"title": _clean(it.get("titleFull") or it.get("title")),
                                  "desc": _clean(it.get("body")), "pub": pub})
        return items

    def _main_news(self, pages: int = 4) -> list[dict]:
        cutoff, items = self._cutoff_kst(), []
        for page in range(1, pages + 1):
            r = requests.get(self.MAIN_NEWS, params={"pageSize": 50, "page": page},
                             headers={"User-Agent": "Mozilla/5.0"}, timeout=10)
            r.raise_for_status()
            rows = r.json() or []
            for it in rows:
                pub = self._parse_dt(it.get("dt"))
                if pub and pub >= cutoff:
                    items.append({"title": _clean(it.get("tit")), "desc": _clean(it.get("subcontent")), "pub": pub})
            if not rows:
                break
        return items

    def _search(self, query: str, display: int = 30) -> list[dict]:
        if not self.api_ok:
            return []
        r = requests.get(self.URL, params={"query": query, "display": display, "sort": "date"},
                         headers={"X-Naver-Client-Id": self.naver.client_id,
                                  "X-Naver-Client-Secret": self.naver.client_secret}, timeout=10)
        if r.status_code in (401, 403):
            # 키가 틀렸거나 검색 API 권한이 없음 → 키 없는 네이버 증권 뉴스로 전환 (경고 1번만)
            self.api_ok = False
            log.warning("네이버 검색 API 인증 실패(HTTP %s) → 키 없는 네이버 증권 뉴스로 전환", r.status_code)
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

    def fetch(self, stock_name: str, code: str | None = None) -> list[dict]:
        """특정 종목 관련 최근 뉴스"""
        if self.api_ok:
            items = [it for it in self._search(f"{stock_name} 주가")
                     if stock_name in it["title"] or stock_name in it["desc"]]  # 이름만 스친 기사 제외
            if self.api_ok:
                return items
        return self._stock_news(code) if code else []

    def discover(self, matcher) -> list[tuple]:
        """오늘 뉴스(특징주·급등 등)에 많이 나온 종목 찾기 → [(Stock, 언급횟수)] 많은 순"""
        counts: dict[str, list] = {}
        items: list[dict] = []
        for q in self.cfg.discover_queries:
            if not self.api_ok:
                break
            try:
                items += self._search(q, display=100)
            except Exception as e:
                log.warning("뉴스 검색 실패 '%s': %s", q, e)
        if not self.api_ok:
            try:
                items = self._main_news()
            except Exception as e:
                log.warning("네이버 증권 주요뉴스 조회 실패: %s", e)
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
