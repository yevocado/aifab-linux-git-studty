"""매일 장 마감 후 돌리는 '가상 모의투자' (포워드 테스트).

증권사 키 없이도, 그날의 실제 1분봉으로 장을 1분씩 재생하며 봇이 했을 매매를 그대로 기록한다.
  - 미래 정보 없음: 그 시각까지의 데이터만 보고 종목 선정·매수·매도
  - 그날 쓰는 설정은 '전날까지의 데이터로' 정한 설정 (당일 결과를 보고 고친 설정을 쓰지 않음)
  - 하루 처리 순서: 데이터 수집 → 아직 안 한 날 매매 재생·기록 → 설정 재점검 → 보고서 갱신
결과는 forward/ 폴더(REPORT.md, journal.csv, tuned.json, bars/)에 쌓인다.
"""
from __future__ import annotations

import copy
import csv
import json
import logging
import os
from datetime import date, datetime

from . import journal
from .backtest import run_day
from .config import Settings
from .data import DEFAULT_UNIVERSE, collect, load_dataset
from .optimize import load_tuned, optimize

log = logging.getLogger(__name__)
MARKET_CODES = ["069500", "229200"]


def small_account(s: Settings, capital: int) -> Settings:
    """30만 원 같은 소액 기준 위험 설정 (README '30만 원으로 시작할 때'와 동일)"""
    s = copy.deepcopy(s)
    s.risk.budget_per_trade = capital
    s.risk.max_positions = 1
    s.risk.daily_profit_target = int(capital * 0.01)
    s.risk.daily_max_loss = int(capital * 0.01)
    return s


def watched_codes(dirs=("live", "mock"), limit: int = 300) -> list[str]:
    """실전·가짜돈 봇이 실제로 감시했던 종목들 (로그의 '감시 종목' 줄) → 시험 데이터에 포함.
    기본 60종목 밖에서 뉴스로 고른 종목도 나중에 시험할 수 있게 매일 모아 둠."""
    import glob
    import re
    seen: dict[str, None] = {}
    for d in dirs:
        for fn in sorted(glob.glob(os.path.join(d, "log_*.log"))):
            with open(fn, encoding="utf-8", errors="ignore") as f:
                for line in f:
                    if "감시 종목" in line:
                        for c in re.findall(r"\((\d{6})\)", line):
                            seen[c] = None
    return list(seen)[-limit:]


def run_forward(folder: str = "forward", start: str = "2026-12-02", end: str = "2027-01-08",
                capital: int = 300_000, do_collect: bool = True, do_optimize: bool = True) -> str:
    bars_dir = os.path.join(folder, "bars")
    tuned_path = os.path.join(folder, "tuned.json")
    journal_path = os.path.join(folder, "journal.csv")
    done_path = os.path.join(folder, "done_days.json")
    os.makedirs(bars_dir, exist_ok=True)
    if do_collect:
        collect(list(dict.fromkeys(DEFAULT_UNIVERSE + watched_codes() + MARKET_CODES)), days=10,
                data_dir=bars_dir, compress=True)
    ds = load_dataset(bars_dir)
    done = json.load(open(done_path)) if os.path.exists(done_path) else {}
    d0, d1 = date.fromisoformat(start), date.fromisoformat(end)
    now = datetime.now()
    new_days = [d for d in ds if d0 <= d <= d1 and d.isoformat() not in done
                and not (d == now.date() and now.strftime("%H:%M") < "15:35")]   # 장중엔 오늘 제외

    for d in new_days:
        s, tuned = load_tuned(Settings(), tuned_path)       # 전날까지 데이터로 정한 설정
        s = small_account(s, capital)
        r = run_day(s, ds[d], cash=capital)
        journal.append(r.trades, "forward", params=json.dumps(tuned.get("params") if tuned else "기본값",
                                                               ensure_ascii=False), path=journal_path)
        done[d.isoformat()] = {"pnl": round(r.pnl), "trades": len(r.trades), "halted": r.halted,
                               "params": tuned.get("params") if tuned else "기본값",
                               "edge_ok": tuned.get("edge_ok") if tuned else None}
        log.info("%s 가상 매매: 거래 %d건, 손익 %+.0f원", d, len(r.trades), r.pnl)
        with open(done_path, "w", encoding="utf-8") as f:
            json.dump(done, f, ensure_ascii=False, indent=2)
        if do_optimize:   # 오늘까지의 데이터로 다음 날 설정을 정함
            out = optimize(Settings(), data_dir=bars_dir, tuned_path=tuned_path, until=d)
            log.info("설정 점검: %s", out.get("msg"))

    report = write_report(folder, done, journal_path, tuned_path, capital, start, end)
    return report


def write_report(folder, done, journal_path, tuned_path, capital, start, end) -> str:
    lines = [f"# 가상 모의투자 결과 ({start} ~ {end}, 원금 {capital:,}원)", "",
             "매일 장 마감 후 그날의 실제 1분봉으로 봇의 매매를 1분씩 재생한 결과입니다. "
             "수수료·매도세·호가 손실 포함, 실제 주문은 나가지 않았습니다.", ""]
    total = 0.0
    lines += ["| 날짜 | 거래 | 손익 | 누적 | 비고 |", "|---|---|---|---|---|"]
    for d in sorted(done):
        x = done[d]
        total += x["pnl"]
        lines.append(f"| {d} | {x['trades']} | {x['pnl']:+,}원 | {total:+,.0f}원 | {x.get('halted') or ''} |")
    n = len(done)
    if n:
        win_days = sum(x["pnl"] > 0 for x in done.values())
        loss_days = sum(x["pnl"] < 0 for x in done.values())
        lines += ["", f"**{n}거래일 누적 {total:+,.0f}원** (원금 대비 {total / capital * 100:+.2f}%), "
                      f"하루 평균 {total / n:+,.0f}원, 이익 {win_days}일 / 손실 {loss_days}일"]
    trades = []
    if os.path.exists(journal_path):
        with open(journal_path, encoding="utf-8") as f:
            trades = list(csv.DictReader(f))
    names = {}
    try:
        from .master import load_stocks
        names = {x.code: x.name for x in load_stocks(os.path.join(folder, ".m_new_stock.mst"))}
    except Exception:
        pass
    if trades:
        wins = sum(float(t["pnl"]) > 0 for t in trades)
        lines += ["", f"거래 {len(trades)}건, 승률 {wins / len(trades) * 100:.0f}%", "",
                  "### 최근 거래", "", "| 날짜 | 종목 | 시간 | 매수→매도 | 손익 | 사유 |", "|---|---|---|---|---|---|"]
        for t in trades[-15:]:
            lines.append(f"| {t['date']} | {names.get(t['code'], t['code'])} | {t['entry_time']}→{t['exit_time']} | "
                         f"{float(t['entry_price']):,.0f}→{float(t['exit_price']):,.0f} | {float(t['pnl']):+,.0f}원 | {t['reason']} |")
    if os.path.exists(tuned_path):
        t = json.load(open(tuned_path, encoding="utf-8"))
        lines += ["", "### 내일 쓸 설정 (optimize 결과)", "", f"- 판정: {t.get('msg')}",
                  f"- 이익 확실성(edge_ok): {t.get('edge_ok')}", f"- 설정: `{t.get('params')}`",
                  f"- 사용한 데이터: {t.get('days')}거래일"]
    lines += ["", f"_갱신: {datetime.now():%Y-%m-%d %H:%M}_"]
    text = "\n".join(lines) + "\n"
    with open(os.path.join(folder, "REPORT.md"), "w", encoding="utf-8") as f:
        f.write(text)
    return text
