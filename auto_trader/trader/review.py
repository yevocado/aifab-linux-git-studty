"""매일 장 마감 뒤 '기준 점검' — 실전·가짜돈의 지금 기준과 바꿔볼 후보들을 쌓인 데이터로 비교.

python main.py review  → forward/REVIEW.md (표) + forward/review.json (숫자·추천)

정해진 규칙으로만 추천함 (그날 기분으로 바꾸지 않기 위해):
  * 가짜돈 → 후보로 교체: 전 종목 시험에서 건당 평균이 지금 가짜돈보다 0.05%p 이상 높고(30건 이상),
    30만 원 계좌 흉내 합계도 지금 가짜돈 이상일 때.
  * 실전 → 가짜돈 기준으로 교체: 가짜돈 기준이 실전보다 전 종목 건당 0.05%p 이상 높고(40건 이상),
    앞·뒤 절반 모두 건당 플러스, 30만 원 계좌 합계도 실전보다 높고,
    실제 가짜돈 매매 기록(최근 5거래일 이상)이 같은 기간 실전 기록보다 나쁘지 않을 때.
  * 손실 한도·금액·종목 수(위험 설정)는 절대 바꾸지 않음. 전략 설정만.
"""
from __future__ import annotations

import copy
import csv
import json
import os
import re
import statistics as St
from concurrent.futures import ProcessPoolExecutor

from .backtest import run_day, with_warmup
from .config import load_settings
from .data import load_dataset
from .forward import small_account
from .optimize import wide_settings

# 기준 점검에서 바꿔볼 수 있는 전략 설정 (워크플로 env 이름). 위험 설정은 여기 없음.
TUNABLE = ["TAKE_PROFIT_PCT", "STOP_LOSS_PCT", "MIN_DAY_CHANGE_PCT", "MIN_DAY_CHANGE_FROM", "ENTRY_START",
           "ENTRY_END", "FIRST_SCREEN", "WARMUP_PREV_DAY", "WATCH_COUNT", "RSI_BUY_BELOW", "MAX_HOLD_MINUTES",
           "TRAIL_START_PCT", "TRAIL_GAP_PCT", "BREAKEVEN_AFTER_PCT", "EXIT_AT_MEAN"]

# 매일 시험해 볼 변형 (지금 기준에 덮어씀)
VARIANTS = {
    "익절 1.5%": {"TAKE_PROFIT_PCT": "1.5"},
    "익절 3%": {"TAKE_PROFIT_PCT": "3.0"},
    "보유 30분": {"MAX_HOLD_MINUTES": "30"},
    "보유 60분": {"MAX_HOLD_MINUTES": "60"},
    "트레일링(+1%부터 0.5% 밀리면)": {"TRAIL_START_PCT": "1.0", "TRAIL_GAP_PCT": "0.5"},
    "트레일링(+0.8%부터 0.4% 밀리면)": {"TRAIL_START_PCT": "0.8", "TRAIL_GAP_PCT": "0.4"},
    "본전 지키기(+1% 갔다 오면)": {"BREAKEVEN_AFTER_PCT": "1.0"},
    "볼린저 중간선에서 익절": {"EXIT_AT_MEAN": "mean"},
    "RSI 33 미만": {"RSI_BUY_BELOW": "33"},
    "RSI 37 미만": {"RSI_BUY_BELOW": "37"},
    "감시 10종목": {"WATCH_COUNT": "10"},
}


def workflow_env(path: str) -> dict[str, str]:
    """워크플로 파일의 job env 중 전략 설정만 읽음 (비밀값은 안 읽음)"""
    out = {}
    if not os.path.exists(path):
        return out
    for line in open(path, encoding="utf-8"):
        m = re.match(r'^\s{6}([A-Z_]+):\s*"?([^"#]*?)"?\s*(#.*)?$', line)
        if m and m.group(1) in TUNABLE:
            out[m.group(1)] = m.group(2).strip()
    return out


def _settings(env: dict[str, str]):
    saved = {k: os.environ.get(k) for k in TUNABLE}
    try:
        for k in TUNABLE:
            os.environ.pop(k, None)
        os.environ.update(env)
        return load_settings("__no_dotenv__")
    finally:
        for k, v in saved.items():
            if v is None:
                os.environ.pop(k, None)
            else:
                os.environ[k] = v


_DS: dict = {}


def _data(bars_dir: str, warm: bool):
    key = (bars_dir, warm)
    if key not in _DS:
        raw = load_dataset(bars_dir)
        _DS[key] = with_warmup(raw) if warm else raw
    return _DS[key]


def evaluate(args) -> dict:
    name, env, bars_dir = args
    s0 = _settings(env)
    ds = _data(bars_dir, s0.screener.warmup_prev_day)
    days = sorted(ds)[1:]          # 첫날은 전날 데이터가 없음 → 모든 후보에서 빼서 공정하게
    wide_tr, small_days, small_tr = [], [], []
    for d in days:
        w = wide_settings(copy.deepcopy(s0))
        w.risk.budget_per_trade = 300_000
        r = run_day(w, ds[d], cash=10**10)
        wide_tr += [(d, t.pnl / (t.entry_price * t.qty) * 100) for t in r.trades]
        sm = small_account(copy.deepcopy(s0), 300_000)
        sm.screener.watch_count = s0.screener.watch_count
        r2 = run_day(sm, ds[d], cash=300_000)
        small_days.append(r2.pnl)
        small_tr += [t.pnl for t in r2.trades]
    half = len(days) // 2
    a = [x for d, x in wide_tr if d in days[:half]]
    b = [x for d, x in wide_tr if d in days[half:]]
    xs = [x for _, x in wide_tr]
    m = lambda v: St.mean(v) if v else 0.0
    return {
        "name": name, "env": env, "days": len(days),
        "wide_n": len(xs), "wide_avg": m(xs),
        "wide_se": (St.stdev(xs) / len(xs) ** .5) if len(xs) > 1 else 0.0,
        "wide_first": m(a), "wide_second": m(b),
        "small_total": sum(small_days), "small_n": len(small_tr),
        "small_worst": min(small_days) if small_days else 0, "small_win_days": sum(p > 0 for p in small_days),
    }


def journal_sum(path: str, days: list[str]) -> float:
    if not os.path.exists(path):
        return 0.0
    return sum(float(r.get("pnl") or 0) for r in csv.DictReader(open(path, encoding="utf-8"))
               if r.get("date", "")[:10] in days)


def recent_run_days(log_dir: str = "mock", n: int = 5) -> list[str]:
    """가짜돈이 실제로 돌았던 최근 n일 (로그 파일 기준, 거래가 없던 날 포함)"""
    import glob
    ds = sorted(os.path.basename(f)[4:14] for f in glob.glob(os.path.join(log_dir, "log_*.log")))
    return ds[-n:]


def run_review(bars_dir="forward/bars", live_wf="../.github/workflows/live-trading.yml",
               paper_wf="../.github/workflows/mock-trading.yml", out_dir="forward") -> dict:
    live, paper = workflow_env(live_wf), workflow_env(paper_wf)
    jobs = [("실전 (지금)", live, bars_dir), ("가짜돈 (지금)", paper, bars_dir)]
    for vn, ov in VARIANTS.items():
        jobs.append((f"가짜돈 + {vn}", {**paper, **ov}, bars_dir))
        jobs.append((f"실전 + {vn}", {**live, **ov}, bars_dir))
    with ProcessPoolExecutor() as ex:
        res = list(ex.map(evaluate, jobs))
    L, P = res[0], res[1]

    # 가짜돈 교체 후보
    paper_pick = None
    for r in sorted(res[2:], key=lambda r: r["wide_avg"], reverse=True):
        if (r["wide_n"] >= 30 and r["wide_avg"] >= P["wide_avg"] + 0.05
                and r["small_total"] >= P["small_total"] and r["env"] != paper):
            paper_pick = r
            break

    # 실전 교체 (가짜돈 기준으로)
    pdays = recent_run_days("mock", 5)
    lj, pj = journal_sum("live/journal.csv", pdays), journal_sum("mock/journal.csv", pdays)
    live_ok = (P["wide_n"] >= 40 and P["wide_avg"] >= L["wide_avg"] + 0.05 and P["wide_first"] > 0
               and P["wide_second"] > 0 and P["small_total"] > L["small_total"]
               and len(pdays) >= 5 and pj >= lj and paper != live)
    rec = {
        "live": L, "paper": P, "all": res,
        "paper_change": {"name": paper_pick["name"], "env": paper_pick["env"]} if paper_pick else None,
        "live_change": {"env": {k: v for k, v in paper.items() if k != "FORCE_EXIT"}} if live_ok else None,
        "journal": {"live_5d": lj, "paper_5d": pj, "paper_days": pdays},
    }
    os.makedirs(out_dir, exist_ok=True)
    json.dump(rec, open(os.path.join(out_dir, "review.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1,
              default=str)
    lines = [f"# 기준 점검 ({L['days']}일 데이터)", "",
             "| 기준 | 전 종목 거래 | 건당 평균 | 앞/뒤 절반 | 30만원 거래 | 30만원 합계 | 이긴 날 | 최악의 날 |",
             "|---|---|---|---|---|---|---|---|"]
    for r in [L, P] + sorted(res[2:], key=lambda r: r["wide_avg"], reverse=True):
        lines.append(f"| {r['name']} | {r['wide_n']} | {r['wide_avg']:+.2f}%±{r['wide_se']:.2f} | "
                     f"{r['wide_first']:+.2f}/{r['wide_second']:+.2f} | {r['small_n']} | {r['small_total']:+,.0f}원 | "
                     f"{r['small_win_days']}/{r['days']} | {r['small_worst']:+,.0f}원 |")
    lines += ["", f"실제 기록 최근 5거래일: 실전 {lj:+,.0f}원 / 가짜돈 {pj:+,.0f}원 ({len(pdays)}일)", "",
              f"- 가짜돈 바꿀 후보: {paper_pick['name'] if paper_pick else '없음 (지금 유지)'}",
              f"- 실전 바꾸기: {'가짜돈 기준으로 교체 추천' if live_ok else '조건 미달 → 지금 유지'}"]
    open(os.path.join(out_dir, "REVIEW.md"), "w", encoding="utf-8").write("\n".join(lines) + "\n")
    return rec
