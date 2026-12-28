"""매매 일지: 모든 거래를 data/journal.csv 에 쌓아서 나중에 분석/개선에 사용."""
from __future__ import annotations

import csv
import os
from collections import defaultdict

from .models import Trade

PATH = os.path.join("data", "journal.csv")
FIELDS = ["date", "mode", "code", "name", "qty", "entry_time", "exit_time", "hold_min",
          "entry_price", "exit_price", "pnl", "pnl_pct", "reason", "params"]


def append(trades: list[Trade], mode: str, params: str = "", path: str = PATH) -> None:
    if not trades:
        return
    os.makedirs(os.path.dirname(path), exist_ok=True)
    new = not os.path.exists(path)
    with open(path, "a", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, FIELDS)
        if new:
            w.writeheader()
        for t in trades:
            w.writerow({
                "date": t.entry_time.date().isoformat(), "mode": mode, "code": t.code, "name": t.name,
                "qty": t.qty, "entry_time": t.entry_time.strftime("%H:%M"), "exit_time": t.exit_time.strftime("%H:%M"),
                "hold_min": round((t.exit_time - t.entry_time).total_seconds() / 60),
                "entry_price": t.entry_price, "exit_price": t.exit_price, "pnl": round(t.pnl),
                "pnl_pct": round((t.exit_price - t.entry_price) / t.entry_price * 100, 3),
                "reason": t.reason, "params": params,
            })


def load(path: str = PATH) -> list[dict]:
    if not os.path.exists(path):
        return []
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def report(path: str = PATH) -> str:
    if not os.path.exists(path):
        return "아직 매매 일지가 없습니다 (data/journal.csv)."
    with open(path, encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    if not rows:
        return "매매 기록 없음"
    lines = []
    by_day = defaultdict(list)
    for r in rows:
        by_day[(r["date"], r["mode"])].append(r)
    lines.append("== 날짜별 ==")
    total = 0
    for (d, m), rs in sorted(by_day.items()):
        p = sum(float(r["pnl"]) for r in rs)
        total += p
        wins = sum(float(r["pnl"]) > 0 for r in rs)
        lines.append(f"{d} [{m}] 거래 {len(rs):2d} 승 {wins:2d} 손익 {p:+10,.0f}원")
    lines.append(f"누적 {total:+,.0f}원 / {len(by_day)}일 (하루 평균 {total / len(by_day):+,.0f}원)")

    def group(key, label):
        g = defaultdict(list)
        for r in rows:
            g[key(r)].append(float(r["pnl"]))
        lines.append(f"== {label} ==")
        for k, ps in sorted(g.items()):
            lines.append(f"{k:14s} 거래 {len(ps):3d} 승률 {sum(p > 0 for p in ps) / len(ps) * 100:3.0f}% "
                         f"건당 {sum(ps) / len(ps):+7,.0f} 합계 {sum(ps):+9,.0f}")

    group(lambda r: r["reason"].split(" ")[0], "청산 사유별")
    group(lambda r: r["entry_time"][:2] + "시", "진입 시간대별")
    return "\n".join(lines)
