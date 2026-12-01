"""자동 단타 매매 실행기

사용법:
  python main.py backtest              # 가상 데이터로 전략 동작 확인 (키 필요 없음)
  python main.py backtest --csv a.csv  # 실제 1분봉 CSV 로 백테스트
  python main.py screen                # 오늘 매매할 종목 고르기만 (증권사 API 키 필요)
  python main.py run --paper           # 실시간 시세 + 가짜 주문 (추천: 처음 1~2주)
  python main.py run                   # 증권사로 실제 주문 (.env 의 NH_MOCK=true 면 모의투자 계좌)

증권사는 .env 의 BROKER 로 고름: nh(나무증권, 기본) / kis(한국투자증권)
"""
from __future__ import annotations

import argparse
import logging
import sys
import time
from datetime import datetime

from trader.broker import KisBroker, NhBroker, PaperBroker
from trader.config import load_settings
from trader.engine import Engine
from trader.news import NewsScanner
from trader.screener import Screener
from trader.simulator import backtest_synthetic, load_csv, run_day


def setup_logging(log_file: str, verbose: bool):
    logging.basicConfig(
        level=logging.DEBUG if verbose else logging.INFO,
        format="%(asctime)s %(levelname)-7s %(message)s",
        datefmt="%H:%M:%S",
        handlers=[logging.StreamHandler(sys.stdout), logging.FileHandler(log_file, encoding="utf-8")],
    )
    logging.getLogger("urllib3").setLevel(logging.WARNING)


def parse_watch(arg: str | None) -> list[tuple[str, str]]:
    """'005930:삼성전자,000660:SK하이닉스' → [(코드, 이름)]"""
    out = []
    for item in (arg or "").split(","):
        item = item.strip()
        if not item:
            continue
        code, _, name = item.partition(":")
        out.append((code, name or code))
    return out


def cmd_backtest(s, args):
    s.state_file = "/dev/null"
    if args.csv:
        bars = load_csv(args.csv)
        days: dict = {}
        for b in bars:
            days.setdefault(b.time.date(), []).append(b)
        engines = [run_day(s, {"CSV": v}) for v in days.values()]
    else:
        engines = backtest_synthetic(s, days=args.days, seed=args.seed)
    total = 0.0
    for e in engines:
        total += e.realized_pnl
        mark = "🎯" if e.realized_pnl >= s.risk.daily_profit_target else ("🛑" if e.realized_pnl < 0 else "  ")
        print(f"{mark} {e.day}  거래 {len(e.trades):2d}건  손익 {e.realized_pnl:+10,.0f}원")
    hit = sum(e.realized_pnl >= s.risk.daily_profit_target for e in engines)
    lose = sum(e.realized_pnl < 0 for e in engines)
    print(f"\n총 {len(engines)}일 | 누적 {total:+,.0f}원 | 하루평균 {total / max(len(engines), 1):+,.0f}원 "
          f"| 목표달성 {hit}일 | 손실 {lose}일")
    if not args.csv:
        print("※ 가상 데이터 결과입니다. 실제 수익을 보장하지 않아요.")
    if args.detail:
        for e in engines:
            print(e.summary())


def make_broker(s):
    if s.broker == "kis":
        return KisBroker(s.kis), s.kis.mock
    if s.broker == "nh":
        return NhBroker(s.nh), s.nh.mock
    raise SystemExit(f"BROKER 값은 nh 또는 kis 여야 합니다: {s.broker}")


def make_screener(s, broker):
    return Screener(broker, NewsScanner(s.naver, s.screener), s.screener)


def cmd_screen(s, args):
    broker, _ = make_broker(s)
    picked = make_screener(s, broker).pick(parse_watch(args.watch))
    print("\n오늘의 감시 종목:")
    for c in picked:
        print(f"  {c.name}({c.code}) {c.price:,.0f}원 변동 {c.range_pct:.1f}% 뉴스 {c.news_count}건 점수 {c.swing_score:.1f}")
        for h in c.headlines:
            print(f"      - {h}")


def cmd_run(s, args):
    real, mock = make_broker(s)
    broker = PaperBroker(cash=args.cash, price_source=real) if args.paper else real
    mode = "페이퍼(가짜 주문)" if args.paper else ("모의투자" if mock else "⚠️ 실전")
    logging.info("증권사: %s | 모드: %s | 목표 %s원 / 손실한도 %s원",
                 "나무증권" if s.broker == "nh" else "한국투자증권", mode,
                 f"{s.risk.daily_profit_target:,}", f"{s.risk.daily_max_loss:,}")
    if not args.paper and not mock:
        ans = input("실전 계좌로 실제 돈이 주문됩니다. 계속하려면 YES 입력: ")
        if ans.strip() != "YES":
            return
    engine = Engine(broker, s)
    screener = make_screener(s, broker)
    extra = parse_watch(args.watch)
    last_screen = None
    try:
        while True:
            now = datetime.now()
            if now.weekday() >= 5:
                logging.info("주말입니다"); break
            if now.hour < 9:
                time.sleep(30); continue
            if now.hour > 15 or (now.hour == 15 and now.minute >= 20):
                engine.close_all("장 마감", now)
                break
            # 장초반 09:05 첫 선정, 이후 30분마다 종목 재선정
            if now.strftime("%H:%M") >= "09:05" and (last_screen is None or (now - last_screen).seconds >= 1800):
                engine.watch = screener.pick(extra)
                last_screen = now
                logging.info("감시 종목: %s", ", ".join(f"{c.name}({c.code})" for c in engine.watch) or "없음")
            engine.step(now)
            if engine.done_for_today:
                break
            time.sleep(s.poll_seconds)
    except KeyboardInterrupt:
        logging.warning("Ctrl+C — 보유 종목 정리 후 종료합니다")
        engine.close_all("사용자 중단")
    print(engine.summary())


def main():
    p = argparse.ArgumentParser(description="뉴스+변동성 기반 단타 자동매매")
    p.add_argument("-v", "--verbose", action="store_true")
    sub = p.add_subparsers(dest="cmd", required=True)
    b = sub.add_parser("backtest")
    b.add_argument("--csv")
    b.add_argument("--days", type=int, default=20)
    b.add_argument("--seed", type=int, default=42)
    b.add_argument("--detail", action="store_true")
    sc = sub.add_parser("screen")
    sc.add_argument("--watch", help="추가 관심종목 '코드:이름,코드:이름'")
    r = sub.add_parser("run")
    r.add_argument("--paper", action="store_true", help="시세는 진짜, 주문은 가짜")
    r.add_argument("--cash", type=float, default=3_000_000, help="--paper 시작 자금")
    r.add_argument("--watch", help="추가 관심종목 '코드:이름,코드:이름'")
    args = p.parse_args()

    s = load_settings()
    setup_logging(s.log_file, args.verbose)
    if args.cmd == "backtest":
        logging.getLogger().setLevel(logging.ERROR if not args.verbose else logging.DEBUG)
    {"backtest": cmd_backtest, "screen": cmd_screen, "run": cmd_run}[args.cmd](s, args)


if __name__ == "__main__":
    main()
