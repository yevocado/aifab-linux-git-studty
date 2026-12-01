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
    peak: float = 0.0       # 보유 중 최고가 (트레일링용)
    tp_pct: float = 0.0     # 진입 시 정한 익절%
    sl_pct: float = 0.0     # 진입 시 정한 손절%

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


@dataclass
class PendingOrder:
    """체결 대기 중인 지정가 주문"""
    code: str
    name: str
    side: str            # "buy" | "sell"
    order_id: str
    qty: int
    price: float
    placed_at: datetime
    wait_min: float
    reason: str = ""
    tp_pct: float = 0.0
    sl_pct: float = 0.0
