"""자동 단타 매매 실행기

사용법:
  python main.py collect               # 실제 1분봉 모으기 (매일 장 끝나고 1번, 키 필요 없음)
  python main.py backtest --real       # 모은 실제 데이터로 백테스트 (키 필요 없음)
  python main.py optimize              # 모은 데이터로 설정 다시 찾기 → tuned.json
  python main.py screen                # 오늘 매매할 종목 고르기만 (증권사 API 키 필요)
  python main.py run --paper           # 실시간 시세 + 가짜 주문
  python main.py run                   # 증권사로 실제 주문 (.env 의 NH_MOCK=true 면 모의투자 계좌)
  python main.py report                # 매매 일지 분석
  python main.py backtest              # 가상 데이터로 동작 확인

증권사는 .env 의 BROKER 로 고름: nh(나무증권, 기본) / kis(한국투자증권)
"""
from __future__ import annotations

import argparse
import logging
import sys
import time
from datetime import datetime

import os

from trader import journal
from trader.backtest import run_day as run_real_day, summarize
from trader.broker import KisBroker, NhBroker, PaperBroker
from trader.config import load_settings
from trader.data import DEFAULT_UNIVERSE, FeedBroker, NaverBarFeed, collect, load_dataset
from trader.engine import Engine
from trader.news import NewsScanner
from trader.optimize import load_tuned, optimize
from trader.screener import Screener
from trader.simulator import backtest_synthetic, load_csv, run_day

MARKET_CODES = ["069500", "229200"]
WATCHED_FILE = os.path.join("data", "watched.txt")


def _secrets() -> list[str]:
    names = ("NH_APP_KEY", "NH_APP_SECRET", "KIS_APP_KEY", "KIS_APP_SECRET",
             "NAVER_CLIENT_ID", "NAVER_CLIENT_SECRET", "NH_ACCOUNT_NO", "KIS_ACCOUNT_NO",
             "TELEGRAM_BOT_TOKEN", "TELEGRAM_CHAT_ID")
    return [v for v in (os.environ.get(n, "") for n in names) if len(v) >= 4]


def redact(text: str) -> str:
    """키·계좌번호가 로그/기록 파일에 남지 않게 가림 (기록은 공개 저장소에 올라감)"""
    for v in _secrets():
        text = text.replace(v, "***")
    return text


class _Redact(logging.Filter):
    def filter(self, record):
        record.msg = redact(record.getMessage())
        record.args = None
        return True


def setup_logging(log_file: str, verbose: bool):
    handlers = [logging.StreamHandler(sys.stdout), logging.FileHandler(log_file, encoding="utf-8")]
    for h in handlers:
        h.addFilter(_Redact())
    logging.basicConfig(
        level=logging.DEBUG if verbose else logging.INFO,
        format="%(asctime)s %(levelname)-7s %(message)s",
        datefmt="%H:%M:%S",
        handlers=handlers,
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
    if args.real:
        ds = load_dataset()
        if not ds:
            raise SystemExit("data/bars 에 데이터가 없습니다. 먼저 python main.py collect")
        res = [run_real_day(s, bars) for bars in ds.values()]
        for r in res:
            print(f"{r.day}  거래 {len(r.trades):2d}건  손익 {r.pnl:+10,.0f}원  {r.halted}")
            if args.detail:
                for t in r.trades:
                    print(f"     {t.entry_time:%H:%M}→{t.exit_time:%H:%M} {t.code} {t.entry_price:,.0f}→{t.exit_price:,.0f} "
                          f"{t.pnl:+,.0f} [{t.reason}]")
        sm = summarize(res, s.risk.daily_profit_target)
        print(f"\n{sm['days']}일 | 누적 {sm['pnl']:+,.0f}원 | 하루평균 {sm['per_day']:+,.0f}원 | 거래 {sm['trades']} "
              f"승률 {sm['win_rate']:.0f}% 건당 {sm['avg_trade']:+,.0f}원 | 목표달성 {sm['hit_days']}일 손실 {sm['loss_days']}일")
        return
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


def cmd_check(s, args):
    """증권사 연결 확인만 (주문 안 냄). 키 값은 절대 출력하지 않음"""
    from trader.broker import mask
    print(f"점검 시각: {datetime.now():%Y-%m-%d %H:%M}")
    print(f"NH 키: {'있음' if s.nh.app_key and s.nh.app_secret else '없음 ❌'} / "
          f"네이버 뉴스 키: {'있음' if s.naver.client_id else '없음 (기본 종목으로 진행)'}")
    step = "증권사 접속"
    try:
        real, mock = make_broker(s)
        print(f"증권사: {'나무증권' if s.broker == 'nh' else '한국투자증권'} / {'모의투자' if mock else '⚠️ 실전'}")
        step = "계좌 조회"
        print(f"계좌: {mask(getattr(real, 'account', None) or getattr(getattr(real, 'cfg', None), 'account_no', ''))}")
        step = "현재가 조회"
        print(f"삼성전자 현재가: {real.get_price('005930'):,.0f}원")
        step = "주문가능금액 조회"
        print(f"주문가능금액: {real.get_cash():,.0f}원")
        if hasattr(real, "buyable_cash"):
            step = "매수가능금액 조회"
            print(f"매수가능금액(삼성전자 기준): {real.buyable_cash():,.0f}원")
    except Exception as e:
        print(f"❌ 실패 단계: {step}")
        print(f"오류: {redact(f'{type(e).__name__}: {e}')[:500]}")
        raise SystemExit(1)
    if s.naver.client_id:   # 네이버 검색 API 키 확인 (키 값은 출력 안 함)
        import requests
        cid, sec = s.naver.client_id, s.naver.client_secret
        print(f"네이버 키 모양: ID {len(cid)}자 / Secret {len(sec)}자"
              f"{' (앞뒤 공백 있음!)' if cid != cid.strip() or sec != sec.strip() else ''}")
        try:
            r = requests.get("https://openapi.naver.com/v1/search/news.json", params={"query": "삼성전자", "display": 1},
                             headers={"X-Naver-Client-Id": cid.strip(), "X-Naver-Client-Secret": sec.strip()}, timeout=10)
            msg = "정상" if r.status_code == 200 else redact(r.text[:200])
            print(f"네이버 뉴스 검색 API: HTTP {r.status_code} {msg}")
        except Exception as e:
            print(f"네이버 뉴스 검색 API: 접속 실패 {type(e).__name__}")
    print("✅ 연결 정상")


def cmd_screen(s, args):
    broker, _ = make_broker(s)
    picked = make_screener(s, broker).pick(parse_watch(args.watch))
    print("\n오늘의 감시 종목:")
    for c in picked:
        print(f"  {c.name}({c.code}) {c.price:,.0f}원 변동 {c.range_pct:.1f}% 뉴스 {c.news_count}건 점수 {c.swing_score:.1f}")
        for h in c.headlines:
            print(f"      - {h}")


def cmd_collect(s, args):
    codes = list(dict.fromkeys(DEFAULT_UNIVERSE + MARKET_CODES + read_watched()))
    if args.codes:
        codes = args.codes.split(",")
    print(f"{len(codes)}개 종목 1분봉 수집 (네이버는 최근 약 7거래일만 제공 → 매일 돌리세요)")
    collect(codes, days=args.days)
    ds = load_dataset()
    print(f"저장된 데이터: {len(ds)}일 ({min(ds) if ds else '-'} ~ {max(ds) if ds else '-'})")


def cmd_optimize(s, args):
    print("모은 데이터로 설정을 찾는 중... (몇 분 걸립니다)")
    out = optimize(s, write=not args.dry_run)
    print(out.get("msg"))
    if out.get("ok"):
        cur, best = out["current"], out["best"]
        print(f"  현재: 예전 건당 {cur['old_avg']:+,.0f}원({cur['old_n']}건) / 최근 건당 {cur['new_avg']:+,.0f}원({cur['new_n']}건)")
        print(f"  최고: 예전 건당 {best['old_avg']:+,.0f}원({best['old_n']}건) / 최근 건당 {best['new_avg']:+,.0f}원({best['new_n']}건)")
        print(f"  최고 설정: {best['params']}")


def cmd_forward(s, args):
    from trader.forward import run_forward
    print(run_forward(args.dir, args.start, args.end, args.capital,
                      do_collect=not args.no_collect, do_optimize=not args.no_optimize))


def cmd_report(s, args):
    print(journal.report())


def read_watched() -> list[str]:
    if not os.path.exists(WATCHED_FILE):
        return []
    with open(WATCHED_FILE, encoding="utf-8") as f:
        return [x.strip() for x in f if x.strip()]


def remember_watched(codes):
    os.makedirs(os.path.dirname(WATCHED_FILE), exist_ok=True)
    allc = list(dict.fromkeys(read_watched() + list(codes)))[-300:]
    with open(WATCHED_FILE, "w", encoding="utf-8") as f:
        f.write("\n".join(allc))


def cmd_run(s, args):
    real, mock = make_broker(s)
    if s.bar_source == "naver":
        real = FeedBroker(real, NaverBarFeed(s.screener.warmup_prev_day))
    broker = PaperBroker(cash=args.cash, price_source=real) if args.paper else real
    mode = "페이퍼(가짜 주문)" if args.paper else ("모의투자" if mock else "⚠️ 실전")
    from trader.notify import send, telegram_handler
    tag = "[가짜돈] " if args.paper else ("[모의] " if mock else "[실전] ")
    th = telegram_handler(tag)
    if th:
        th.addFilter(_Redact())
        th.setFormatter(logging.Formatter("%(asctime)s %(message)s", "%H:%M"))
        logging.getLogger().addHandler(th)
    logging.info("증권사: %s | 모드: %s | 목표 %s원 / 손실한도 %s원",
                 "나무증권" if s.broker == "nh" else "한국투자증권", mode,
                 f"{s.risk.daily_profit_target:,}", f"{s.risk.daily_max_loss:,}")
    tuned = getattr(s, "_tuned", None)
    if tuned:
        logging.info("tuned.json 적용 (%s, %s일 데이터): %s", tuned.get("date"), tuned.get("days"), tuned.get("params"))
    if not args.paper and not mock:
        if tuned and not tuned.get("edge_ok", True) and not args.force:
            raise SystemExit("최근 최적화 결과 '수수료·세금 뒤 이익인 설정이 없음' → 실전 매매를 막았습니다. "
                             "모의투자로 데이터를 더 쌓으세요. (그래도 하려면 --force)")
        ans = "YES" if args.yes else input("실전 계좌로 실제 돈이 주문됩니다. 계속하려면 YES 입력: ")
        if ans.strip() != "YES":
            return
    engine = Engine(broker, s)
    engine.market_codes = MARKET_CODES
    engine.journal_mode = "paper" if args.paper else ("mock" if mock else "real")
    engine.journal_params = str(tuned.get("params") if tuned else "")
    engine.resume_today()
    screener = make_screener(s, broker)
    extra = parse_watch(args.watch)
    # 백테스트로 검증한 기본 종목들도 항상 후보에 포함 (뉴스 키가 없어도 매매 가능)
    try:
        from trader.master import load_stocks
        names = {x.code: x.name for x in load_stocks()}
    except Exception:
        names = {}
    extra += [(c, names.get(c, c)) for c in DEFAULT_UNIVERSE]
    last_screen = None
    fh, fm = map(int, s.strategy.force_exit.split(":"))
    stop_at = f"{fh + (fm + 5) // 60:02d}:{(fm + 5) % 60:02d}"
    try:
        while True:
            now = datetime.now()
            if now.weekday() >= 5:
                logging.info("주말입니다"); break
            if now.hour < 9:
                time.sleep(30); continue
            if now.strftime("%H:%M") >= stop_at:   # 기본 15:20 (FORCE_EXIT 15:15 + 5분)
                engine.close_all("장 마감", now)
                break
            # 첫 선정(기본 09:25 — 오늘 분봉 25개 이상 필요, 전날 봉을 붙이면 더 일찍 가능), 이후 rescreen_minutes 마다
            if now.strftime("%H:%M") >= s.screener.first_screen and (
                    last_screen is None or (now - last_screen).seconds >= s.screener.rescreen_minutes * 60):
                engine.watch = screener.pick(extra)
                last_screen = now
                remember_watched(c.code for c in engine.watch)
                logging.info("감시 종목: %s", ", ".join(f"{c.name}({c.code})" for c in engine.watch) or "없음")
            engine.step(now)
            if engine.done_for_today:
                break
            time.sleep(s.poll_seconds)
    except KeyboardInterrupt:
        logging.warning("Ctrl+C — 보유 종목 정리 후 종료합니다")
        engine.close_all("사용자 중단")
    print(engine.summary())
    if th:
        send(tag + "오늘 끝\n" + redact(engine.summary()))
    print("매매 일지 저장: data/journal.csv  (분석: python main.py report)")


def cmd_review(s, args):
    from trader.review import run_review
    rec = run_review()
    print(open("forward/REVIEW.md", encoding="utf-8").read())
    print("가짜돈 변경:", rec["paper_change"])
    print("실전 변경:", rec["live_change"])


def cmd_flatten(s, args):
    """비상 정리: 저장된 상태(state.json)에 남은 봇 보유종목·미체결 주문을 전부 정리.
    작업이 중간에 끊겨도 봇이 산 주식이 다음 날로 넘어가지 않게 마지막에 항상 실행."""
    real, mock = make_broker(s)
    engine = Engine(real, s)
    engine.journal_mode = "mock" if mock else "real"
    if not engine.positions and not engine.pending:
        print("정리할 봇 보유종목 없음")
        return
    logging.warning("남은 봇 보유종목 정리: %s", list(engine.positions) + list(engine.pending))
    engine.close_all("비상 정리 (작업 종료 전)")
    print(engine.summary())


def main():
    p = argparse.ArgumentParser(description="뉴스+변동성 기반 단타 자동매매")
    p.add_argument("-v", "--verbose", action="store_true")
    sub = p.add_subparsers(dest="cmd", required=True)
    b = sub.add_parser("backtest")
    b.add_argument("--real", action="store_true", help="collect 로 모은 실제 1분봉 사용")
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
    r.add_argument("--force", action="store_true", help="최적화 결과가 나빠도 실전 진행")
    r.add_argument("--yes", action="store_true", help="실전 확인 질문 건너뛰기 (자동 실행용)")
    co = sub.add_parser("collect")
    co.add_argument("--codes", help="종목코드 쉼표구분 (기본: 기본 종목 + 지금까지 감시한 종목)")
    co.add_argument("--days", type=int, default=10)
    op = sub.add_parser("optimize")
    op.add_argument("--dry-run", action="store_true", help="결과만 보고 tuned.json 은 안 바꿈")
    sub.add_parser("report")
    sub.add_parser("check", help="증권사 연결 확인 (주문 안 냄)")
    sub.add_parser("flatten", help="봇이 산 종목 중 남은 것 전부 정리 (비상용)")
    sub.add_parser("review", help="장 마감 후: 실전·가짜돈 기준과 후보들을 쌓인 데이터로 비교 → forward/REVIEW.md")
    fw = sub.add_parser("forward", help="장 마감 후: 오늘 실제 데이터로 가상 모의투자 + 설정 점검 + 보고서")
    fw.add_argument("--dir", default="forward")
    fw.add_argument("--start", default="2026-12-02")
    fw.add_argument("--end", default="2027-01-08")
    fw.add_argument("--capital", type=int, default=300_000)
    fw.add_argument("--no-collect", action="store_true")
    fw.add_argument("--no-optimize", action="store_true")
    args = p.parse_args()

    s = load_settings()
    s, tuned = load_tuned(s)
    s._tuned = tuned
    setup_logging(s.log_file, args.verbose)
    if args.cmd in ("backtest", "optimize", "forward", "review"):
        logging.getLogger().setLevel(logging.ERROR if not args.verbose else logging.DEBUG)
    {"backtest": cmd_backtest, "screen": cmd_screen, "run": cmd_run, "collect": cmd_collect,
     "optimize": cmd_optimize, "report": cmd_report, "forward": cmd_forward, "check": cmd_check, "flatten": cmd_flatten,
     "review": cmd_review}[args.cmd](s, args)


if __name__ == "__main__":
    main()
