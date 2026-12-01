from __future__ import annotations

from dataclasses import dataclass, field, asdict
from datetime import datetime


@dataclass
class Bar:
    """1분봉"""
    time: datetime
    open: float
    high: float
    low: float
    close: float
    volume: int = 0


@dataclass
class Position:
    code: str
    name: str
    qty: int
    entry_price: float
    entry_time: datetime

    def to_dict(self) -> dict:
        d = asdict(self)
        d["entry_time"] = self.entry_time.isoformat()
        return d

    @staticmethod
    def from_dict(d: dict) -> "Position":
        d = dict(d)
        d["entry_time"] = datetime.fromisoformat(d["entry_time"])
        return Position(**d)


@dataclass
class Trade:
    code: str
    name: str
    qty: int
    entry_price: float
    exit_price: float
    entry_time: datetime
    exit_time: datetime
    reason: str
    pnl: float  # 수수료/세금 차감 후 실현손익(원)


@dataclass
class Candidate:
    code: str
    name: str
    price: float = 0
    change_pct: float = 0
    volume: int = 0
    news_count: int = 0
    news_score: float = 0
    range_pct: float = 0
    swing_score: float = 0
    excluded_reason: str = ""
    headlines: list = field(default_factory=list)
