"""국내주식 종목 목록 (NH투자증권이 공개하는 종목마스터 파일, 인증 불필요).

뉴스 제목에서 종목명을 찾아 종목코드로 바꾸는 데 쓴다.
파일 형식(m_new_stock.h 기준): CP949, 고정길이 237바이트 레코드, 끝 1바이트 LF
  sCode   off=0   len=6   종목코드
  sMarket off=6   len=1   1:코스피 4:코스닥 A:ETN
  sKorName off=7  len=41  한글명 (앞 1바이트가 '*'/'#' 이면 지수 편입 마커 → 제거)
  eUnder  off=160 관리종목 Y/N · eStop off=161 거래정지 · eWarn off=162 투자유의 · eGongsi off=163 불성실공시
"""
from __future__ import annotations

import logging
import os
import time
from dataclasses import dataclass

import requests

log = logging.getLogger(__name__)

MASTER_URL = "https://www.nhplug.com/instruments/m_new_stock.mst"
RECORD = 237
CACHE = ".m_new_stock.mst"

_ETF_WORDS = ("KODEX", "TIGER", "KBSTAR", "RISE", "ACE", "SOL", "HANARO", "KOSEF", "ARIRANG",
              "PLUS", "TIMEFOLIO", "ETN", "스팩", "레버리지", "인버스")


@dataclass
class Stock:
    code: str
    name: str
    market: str
    managed: bool      # 관리종목
    halted: bool       # 거래정지
    warning: bool      # 투자유의
    bad_disclosure: bool  # 불성실공시

    @property
    def tradable(self) -> bool:
        if self.market not in ("1", "4"):
            return False
        if self.managed or self.halted or self.warning or self.bad_disclosure:
            return False
        if any(w in self.name.upper() for w in _ETF_WORDS):
            return False
        if self.name.endswith(("우", "우B", "우C")) or "(전환)" in self.name:
            return False
        return True


def parse(data: bytes) -> list[Stock]:
    if len(data) % RECORD:
        raise ValueError(f"종목마스터 크기 이상 ({len(data)} % {RECORD} != 0) — 형식이 바뀌었을 수 있음")
    out = []
    for i in range(0, len(data), RECORD):
        r = data[i:i + RECORD]
        name = r[7:48].decode("cp949", errors="replace").strip().lstrip("*#").strip()
        out.append(Stock(
            code=r[0:6].decode("ascii").strip(),
            name=name,
            market=r[6:7].decode("ascii"),
            managed=r[160:161] == b"Y",
            halted=r[161:162] == b"Y",
            warning=r[162:163] == b"Y",
            bad_disclosure=r[163:164] == b"Y",
        ))
    return out


def load_stocks(cache_path: str = CACHE, max_age_hours: float = 12) -> list[Stock]:
    fresh = os.path.exists(cache_path) and time.time() - os.path.getmtime(cache_path) < max_age_hours * 3600
    if not fresh:
        try:
            r = requests.get(MASTER_URL, timeout=30)
            r.raise_for_status()
            parse(r.content)  # 검증 후 저장
            with open(cache_path, "wb") as f:
                f.write(r.content)
        except Exception as e:
            if not os.path.exists(cache_path):
                raise
            log.warning("종목마스터 갱신 실패(%s) — 예전 파일 사용", e)
    with open(cache_path, "rb") as f:
        return parse(f.read())


class NameMatcher:
    """뉴스 문장에서 종목명 찾기. 긴 이름부터 찾아서 'LG' 가 'LG전자' 를 먹지 않게 함."""

    def __init__(self, stocks: list[Stock]):
        self.by_name = {s.name: s for s in stocks if s.tradable and len(s.name) >= 2}
        self.names = sorted(self.by_name, key=len, reverse=True)

    def find(self, text: str) -> list[Stock]:
        found, used = [], text
        for n in self.names:
            if n in used:
                found.append(self.by_name[n])
                used = used.replace(n, " ")
        return found
