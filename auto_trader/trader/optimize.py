"""모아둔 실제 1분봉으로 전략 설정을 다시 찾아서 tuned.json 에 저장 (스스로 개선하는 부분).

과최적화(과거에만 맞추기)를 막는 규칙
  1. 날짜를 '예전'과 '최근'으로 나눠서, 두 구간 모두에서 이익이어야 후보가 됨
  2. 두 구간 각각 거래 수가 충분해야 함 (운 좋은 몇 번 제외)
  3. 점수 = 두 구간 중 '나쁜 쪽'의 (건당 손익 - 표준오차) → 한쪽만 대박이거나
     거래가 적어서 운일 수 있는 설정은 점수가 깎임
  4. 지금 설정보다 확실히(건당 margin 원 이상) 좋아야 바꿈
  5. 손실한도·투자금 같은 위험 설정은 절대 자동으로 안 건드림 (전략 파라미터만)
어떤 설정도 두 구간 모두 이익이 아니면 edge_ok=false → 실전 모드에서는 매수 안 함
"""
from __future__ import annotations

import copy
import itertools
from concurrent.futures import ProcessPoolExecutor
import json
import logging
import os
from datetime import datetime

from .backtest import run_day, summarize
from .config import Settings
from .data import load_dataset

log = logging.getLogger(__name__)
TUNED_PATH = "tuned.json"

DEFAULT_GRID = {
    "entry_mode": ["bb", "vwap"],
    "bar_minutes": [2, 3, 5],
    "take_profit_pct": [1.5, 2.0, 2.5],
    "stop_loss_pct": [1.5, 2.5],
    "entry_start": ["10:00", "10:30"],
    "entry_end": ["14:00", "14:30"],
}


def wide_settings(s: Settings) -> Settings:
    """신호 자체의 실력을 보기 위해: 전 종목 감시 + 동시보유 제한·하루 제한 해제"""
    s = copy.deepcopy(s)
    s.risk.max_positions = 1000
    s.risk.daily_profit_target = 10**12
    s.risk.daily_max_loss = 10**12
    s.risk.max_trades_per_day = 10**6
    s.risk.max_consecutive_losses = 0
    s.screener.watch_count = 1000
    s.screener.min_range_pct = 0
    s.screener.max_range_pct = 100
    s.screener.max_trend_ratio = 1.0
    return s


def _lcb(pnls: list[float]) -> float:
    """건당 손익의 보수적 추정치 = 평균 - 표준오차"""
    n = len(pnls)
    if n < 2:
        return -1e9
    m = sum(pnls) / n
    sd = (sum((p - m) ** 2 for p in pnls) / (n - 1)) ** 0.5
    return m - sd / n ** 0.5


def evaluate(s: Settings, dataset: dict, split: int) -> dict:
    ws = wide_settings(s)
    days = list(dataset)
    res = [run_day(copy.deepcopy(ws), dataset[d], cash=10**10) for d in days]
    old, new = summarize(res[:split], 1), summarize(res[split:], 1)
    old_p = [t.pnl for r in res[:split] for t in r.trades]
    new_p = [t.pnl for r in res[split:] for t in r.trades]
    return {"old_avg": old["avg_trade"], "old_n": old["trades"], "new_avg": new["avg_trade"],
            "new_n": new["trades"], "score": min(_lcb(old_p), _lcb(new_p))}


_W: dict = {}


def _init(s, dataset, split):
    _W.update(s=s, dataset=dataset, split=split)


def _eval_params(params: dict) -> tuple[dict, dict]:
    return params, evaluate(apply_params(_W["s"], params), _W["dataset"], _W["split"])


def apply_params(s: Settings, params: dict) -> Settings:
    s = copy.deepcopy(s)
    for k, v in params.items():
        setattr(s.strategy, k, v)
    return s


def optimize(s: Settings, data_dir: str = os.path.join("data", "bars"), grid: dict | None = None,
             min_days: int = 5, min_trades: int = 30, margin: float = 300, write: bool = True,
             tuned_path: str = TUNED_PATH, until=None) -> dict:
    dataset = load_dataset(data_dir)
    if until is not None:   # 이 날짜까지의 데이터만 사용 (미래 정보 차단)
        dataset = {d: v for d, v in dataset.items() if d <= until}
    if len(dataset) < min_days:
        return {"ok": False, "msg": f"데이터 {len(dataset)}일 — 최소 {min_days}일 필요 (매일 collect 하세요)"}
    split = max(1, int(len(dataset) * 0.6))
    grid = grid or DEFAULT_GRID
    keys = list(grid)
    current = {k: getattr(s.strategy, k) for k in keys}
    cur = evaluate(s, dataset, split)
    log.info("현재 설정: 예전 건당 %+.0f(%d) / 최근 건당 %+.0f(%d)", cur["old_avg"], cur["old_n"],
             cur["new_avg"], cur["new_n"])
    best, best_params = None, None
    combos = [dict(zip(keys, c)) for c in itertools.product(*grid.values())]
    workers = max(1, (os.cpu_count() or 2) - 1)
    with ProcessPoolExecutor(workers, initializer=_init, initargs=(s, dataset, split)) as ex:
        for i, (params, r) in enumerate(ex.map(_eval_params, combos), 1):
            if r["old_n"] < min_trades or r["new_n"] < min_trades // 2:
                continue
            if best is None or r["score"] > best["score"]:
                best, best_params = r, params
                log.info("[%d/%d] 새 최고 점수 %+.0f  %s", i, len(combos), r["score"], params)
    out = {"date": datetime.now().isoformat(timespec="minutes"), "days": len(dataset),
           "current": {"params": current, **cur}}
    if best is None:
        out.update(ok=False, msg="거래 수가 충분한 설정이 없음")
        return out
    edge_ok = best["score"] > 0
    change = edge_ok and best["score"] >= cur["score"] + margin
    out.update(ok=True, best={"params": best_params, **best}, edge_ok=edge_ok, changed=change)
    if change:
        out["params"] = best_params
        out["msg"] = (f"설정 변경: 보수적 건당손익 {cur['score']:+.0f} → {best['score']:+.0f}원 "
                      f"(두 구간 중 나쁜 쪽, 평균-표준오차 기준)")
    elif edge_ok:
        out["params"] = current
        out["msg"] = "현재 설정 유지 (더 나은 설정이 확실하지 않음)"
    else:
        out["params"] = current
        out["msg"] = ("⚠️ 어떤 설정도 예전·최근 모두에서 '확실히' 이익이라고 보기 어려움 → "
                      "실전 매수 중지 권장 (모의투자로 데이터만 더 쌓기)")
    if write:
        with open(tuned_path, "w", encoding="utf-8") as f:
            json.dump(out, f, ensure_ascii=False, indent=2)
    return out


def load_tuned(s: Settings, path: str = TUNED_PATH) -> tuple[Settings, dict | None]:
    if not os.path.exists(path):
        return s, None
    with open(path, encoding="utf-8") as f:
        t = json.load(f)
    if t.get("params"):
        s = apply_params(s, t["params"])
    return s, t
