import sys
from datetime import datetime, timedelta
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from trader.config import Settings
from trader.engine import Engine
from trader.broker import PaperBroker
from trader.indicators import bollinger, rsi, swing_score
from trader.models import Bar, Candidate, Position
from trader.strategy import MeanReversionStrategy
from trader.simulator import backtest_synthetic

T0 = datetime(2026, 3, 2, 11, 0)


def classic():
    """테스트용 고정 설정 (기본값이 바뀌어도 테스트 의미 유지)"""
    st = Settings().strategy
    st.bar_minutes, st.take_profit_pct, st.stop_loss_pct = 1, 1.2, 1.0
    return st


def bars_from(closes, start=T0):
    out = []
    for i, c in enumerate(closes):
        prev = closes[i - 1] if i else c
        out.append(Bar(start + timedelta(minutes=i), prev, max(prev, c), min(prev, c), c, 100))
    return out


def test_indicators():
    assert rsi([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16]) == 100.0
    lo, mid, hi = bollinger([10] * 19 + [10], 20)
    assert lo == mid == hi == 10
    flat_trend = list(range(100, 160))
    _, _, crosses, trend = swing_score(flat_trend, flat_trend, flat_trend)
    assert trend > 0.9 and crosses == 0


def test_buy_signal_after_drop_and_bounce():
    s = MeanReversionStrategy(classic())
    closes = [10000, 10010] * 15 + [9950, 9900, 9850, 9800, 9750, 9700, 9720]
    sig = s.entry_signal(bars_from(closes), T0 + timedelta(minutes=len(closes)))
    assert sig.action == "BUY", sig.reason


def test_no_buy_while_still_falling():
    s = MeanReversionStrategy(classic())
    closes = [10000, 10010] * 15 + [9950, 9900, 9850, 9800, 9750, 9700, 9650]
    assert s.entry_signal(bars_from(closes), T0).action == "HOLD"


def test_exit_rules():
    s = MeanReversionStrategy(classic())
    pos = Position("X", "X", 10, 10000, T0)
    assert s.exit_signal(pos, bars_from([10130]), T0, 0.23).action == "SELL"   # 익절 +1.3%
    assert s.exit_signal(pos, bars_from([9890]), T0, 0.23).action == "SELL"    # 손절 -1.1%
    assert s.exit_signal(pos, bars_from([10010]), T0, 0.23).action == "HOLD"
    late = T0.replace(hour=15, minute=16)
    assert s.exit_signal(pos, bars_from([10010]), late, 0.23).action == "SELL"  # 장마감


def test_engine_stops_after_daily_target():
    st = Settings()
    st.risk.daily_profit_target = 1_000
    eng = Engine(PaperBroker(), st, persist=False)
    eng.realized_pnl = 1_500
    eng._check_daily_limits()
    assert eng.halted_reason and eng.done_for_today


def test_fees_reduce_pnl():
    eng = Engine(PaperBroker(), Settings(), persist=False)
    assert eng._net_pnl(10, 10000, 10000) < 0   # 같은 값에 사고팔면 수수료만큼 손해


def test_backtest_runs_and_never_holds_overnight():
    for e in backtest_synthetic(Settings(), days=5, seed=1):
        assert not e.positions
        for t in e.trades:
            assert t.exit_time.time() <= datetime(2026, 1, 1, 15, 30).time()


def test_day_drop_filter_only_from_given_time():
    # 장 초반 급락 반등은 사고, 10:30 이후엔 '오늘 1% 넘게 빠진 종목 제외' 필터 적용 (가짜돈 시험 설정)
    st = classic()
    st.entry_start, st.min_day_change_pct, st.min_day_change_from = "09:25", -1.0, "10:30"
    s = MeanReversionStrategy(st)
    closes = [10000, 10010] * 15 + [9950, 9900, 9850, 9800, 9750, 9700, 9720]
    early = datetime(2026, 3, 2, 9, 0)
    assert s.entry_signal(bars_from(closes, early), early + timedelta(minutes=len(closes))).action == "BUY"
    late = datetime(2026, 3, 2, 10, 0)
    assert s.entry_signal(bars_from(closes, late), late + timedelta(minutes=len(closes))).action == "HOLD"
    st.min_day_change_from = ""
    assert s.entry_signal(bars_from(closes, early), early + timedelta(minutes=len(closes))).action == "HOLD"


def test_review_reads_only_strategy_settings_from_workflows():
    # 기준 점검은 전략 설정만 읽고 바꿈 — 손실 한도·금액·키는 절대 안 건드림
    from trader.review import TUNABLE, workflow_env
    root = Path(__file__).resolve().parents[2] / ".github" / "workflows"
    live = workflow_env(str(root / "live-trading.yml"))
    assert live.get("STOP_LOSS_PCT") == "1.0"
    for bad in ("DAILY_MAX_LOSS", "BUDGET_PER_TRADE", "MAX_POSITIONS", "NH_APP_KEY", "NH_MOCK"):
        assert bad not in live and bad not in TUNABLE


def test_paper_limit_fills_on_touch():
    """12/17: 실전은 주문가에 닿기만 해도 체결됐는데 가짜돈은 '뚫어야' 체결이라 미체결이 많았음."""
    from datetime import datetime as _dt
    from types import SimpleNamespace
    from trader.models import Bar
    b = PaperBroker(cash=1_000_000)
    t = lambda m: _dt(2026, 12, 17, 9, m)
    b.feed("047810", [Bar(t(13), 96600, 96800, 96600, 96800, 1)])
    oid = b.place_limit("047810", "buy", 2, 96600)
    po = SimpleNamespace(order_id=oid)
    b.feed("047810", [Bar(t(13), 96600, 96800, 96600, 96800, 1), Bar(t(14), 96700, 96900, 96700, 96900, 1)])
    assert b.order_status(po)[2] == 2          # 아직 안 닿음 (지금가 96,900)
    b.feed("047810", [Bar(t(13), 96600, 96800, 96600, 96800, 1), Bar(t(14), 96700, 96900, 96600, 96900, 1)])
    assert b.order_status(po) == (2, 96600, 0)  # 저가가 딱 주문가 → 체결
    oid2 = b.place_limit("047810", "sell", 2, 97200)
    po2 = SimpleNamespace(order_id=oid2)
    assert b.order_status(po2)[2] == 2
    b.feed("047810", b._bars["047810"] + [Bar(t(15), 96900, 97200, 96900, 97000, 1)])
    assert b.order_status(po2) == (2, 97200, 0)
