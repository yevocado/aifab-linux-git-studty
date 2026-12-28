"""지정가 주문 흐름 + 실제 데이터 백테스트 재현 검증"""
import sys
from datetime import datetime, timedelta
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from trader.backtest import ReplayBroker, run_day
from trader.broker import tick_size
from trader.config import Settings
from trader.engine import Engine
from trader.models import Bar, Candidate

D = datetime(2026, 3, 2)


def mkbars(closes, start=D.replace(hour=10)):
    out = []
    for i, c in enumerate(closes):
        p = closes[i - 1] if i else c
        out.append(Bar(start + timedelta(minutes=i), p, max(p, c), min(p, c), c, 1000))
    return out


def test_tick_size():
    assert tick_size(1_500) == 1 and tick_size(15_000) == 10 and tick_size(150_000) == 100
    assert tick_size(250_000) == 500 and tick_size(600_000) == 1000


def test_limit_buy_fills_when_price_touches():
    # 12/17: 실전은 지금가에 낸 지정가가 30~60초 안에 거의 다 체결됨 → 닿으면 체결로 맞춤
    bars = mkbars([10000, 10000, 9990, 10050])
    br = ReplayBroker({"A": bars}, cash=10**7)
    eng = Engine(br, Settings(), persist=False)
    br.now = bars[1].time
    assert eng._place("A", "A", "buy", 10, 9990, br.now, 2, "test")
    eng._process_pending(br.now)
    assert "A" in eng.pending                       # 지금가 10000 > 9990 → 아직 체결 X
    br.now = bars[2].time                           # 저가 9990 = 주문가 → 체결
    eng._process_pending(br.now)
    assert "A" in eng.positions and eng.positions["A"].entry_price == 9990
    br2 = ReplayBroker({"A": bars}, cash=10**7)
    eng2 = Engine(br2, Settings(), persist=False)
    br2.now = bars[1].time
    eng2._place("A", "A", "buy", 10, 10000, br2.now, 2, "test")
    eng2._process_pending(br2.now)                  # 지금가 = 주문가 → 바로 체결
    assert "A" in eng2.positions


def test_limit_buy_cancelled_after_wait():
    bars = mkbars([10000, 10010, 10020, 10030, 10040])
    br = ReplayBroker({"A": bars}, cash=10**7)
    eng = Engine(br, Settings(), persist=False)
    br.now = bars[0].time
    eng._place("A", "A", "buy", 10, 9990, br.now, 2, "test")
    for b in bars[1:]:
        br.now = b.time
        eng._process_pending(br.now)
    assert not eng.pending and not eng.positions    # 2분 지나 취소


def test_unfilled_limit_sell_falls_back_to_market():
    bars = mkbars([10000, 10100, 10100, 10090, 10080, 10070])
    br = ReplayBroker({"A": bars}, cash=10**7)
    eng = Engine(br, Settings(), persist=False)
    br.now = bars[0].time
    eng._place("A", "A", "buy", 10, 10000, br.now, 2, "t")
    br.holdings["A"] = 10
    from trader.models import Position
    eng.pending.clear()
    eng.positions["A"] = Position("A", "A", 10, 10000, br.now, peak=10000)
    br.now = bars[1].time
    eng._place("A", "A", "sell", 10, 10200, br.now, 1, "익절")   # 너무 높게 → 안 팔림
    for b in bars[2:4]:
        br.now = b.time
        eng._process_pending(br.now)
    assert not eng.positions and len(eng.trades) == 1          # 시장가로 정리됨
    assert "시장가" in eng.trades[0].reason


def test_replay_day_runs_and_flat_at_end():
    import random
    rng = random.Random(3)
    day = {}
    for code in ("A", "B", "069500"):
        p, closes = 10000.0, []
        for _ in range(380):
            p = max(1000, p + rng.gauss(0, 25) + 0.05 * (10000 - p))
            closes.append(round(p / 10) * 10)
        day[code] = mkbars(closes, D.replace(hour=9))
    s = Settings()
    s.strategy.bar_minutes = 3
    r = run_day(s, day)
    assert all(t.exit_time.time() <= datetime(2026, 1, 1, 15, 21).time() for t in r.trades)


def test_buy_size_capped_by_daily_loss():
    """손절(-2%)+비용+미끄러짐까지 맞아도 하루 손실한도(3,000원)를 못 넘는 수량만 산다"""
    bars = mkbars([10000, 10000, 9990])
    br = ReplayBroker({"A": bars}, cash=10**7)
    s = Settings()
    s.risk.budget_per_trade, s.risk.daily_max_loss = 300_000, 3_000
    eng = Engine(br, s, persist=False)
    br.now = bars[1].time
    assert eng._buy(Candidate(code="A", name="A"), 10000, "test", br.now, sl=2.0)
    qty = eng.pending["A"].qty
    worst = qty * 10000 * (2.0 + eng.round_trip_cost_pct + s.risk.slippage_buffer_pct) / 100
    assert qty == 11 and worst <= 3_000
    eng.realized_pnl = -2_000                       # 이미 2,000원 잃었으면 남은 1,000원 안에서만
    eng.pending.clear()
    assert eng._buy(Candidate(code="A", name="A"), 10000, "test", br.now, sl=2.0)
    assert eng.pending["A"].qty == 3


def test_sell_written_to_journal_immediately(tmp_path, monkeypatch):
    """작업이 중간에 끊겨도 매도 기록이 남도록, 팔 때마다 바로 매매일지에 기록"""
    from trader.models import Position
    monkeypatch.chdir(tmp_path)
    bars = mkbars([10000, 10000, 10100])
    br = ReplayBroker({"A": bars}, cash=10**7)
    eng = Engine(br, Settings(), persist=False)
    eng.journal_mode = "real"
    br.now = bars[1].time
    fill = br.buy_market("A", 5)
    eng.positions["A"] = Position("A", "A", 5, fill, bars[1].time, peak=fill)
    br.now = bars[2].time
    eng._sell_market(eng.positions["A"], 5, "test", br.now)
    text = (tmp_path / "data" / "journal.csv").read_text(encoding="utf-8")
    assert "real" in text and "A" in text


def test_naver_feed_warmup_adds_previous_day(monkeypatch):
    # 전날 봉을 앞에 붙여야 장 시작 직후(09:05)부터 RSI·볼린저 계산 가능
    from datetime import datetime as DT, timedelta as TD
    import trader.data as data
    from trader.models import Bar
    today = DT.now(data.ZoneInfo("Asia/Seoul")).replace(tzinfo=None, hour=9, minute=10, second=0, microsecond=0)
    prev = [Bar(today - TD(days=1, minutes=10 - i), 100, 100, 100, 100, 1) for i in range(200)]
    older = [Bar(today - TD(days=2, minutes=5 - i), 100, 100, 100, 100, 1) for i in range(5)]
    now_bars = [Bar(today.replace(minute=i), 100, 100, 100, 100, 1) for i in range(10)]
    monkeypatch.setattr(data, "fetch_minutes", lambda code, s, e: [b for b in older + prev + now_bars if s <= b.time])
    feed = data.NaverBarFeed(warmup_prev_day=True, warmup_bars=150)
    bars = feed.get_minute_bars("005930", 400)
    assert len(bars) == 160 and bars[0].time.date() == prev[-1].time.date()
    assert len(data.NaverBarFeed().get_minute_bars("005930", 400)) == 10


def test_time_exit_sells_at_market_right_away():
    """12/21: 보유시간 초과는 지정가로 기다리지 않고 바로 시장가."""
    from trader.models import Position
    bars = mkbars([10000] * 80)
    br = ReplayBroker({"A": bars}, cash=10**7)
    s = Settings()
    eng = Engine(br, s, persist=False)
    br.now = bars[-1].time
    br.holdings["A"] = 10
    eng.positions["A"] = Position("A", "A", 10, 10000, bars[-1].time - timedelta(minutes=s.strategy.max_hold_minutes + 1),
                                  peak=10000, tp_pct=2.0, sl_pct=1.0)
    eng.step(br.now)
    assert "A" not in eng.pending and "A" not in eng.positions


def test_second_run_same_day_keeps_daily_limits(tmp_path, monkeypatch):
    """12/28: 같은 날 두 번 켜져도 하루 목표·손실한도를 이어서 셈 (다른 모드·다른 날은 무시)."""
    from trader import journal
    from trader.models import Trade
    monkeypatch.chdir(tmp_path)
    now = datetime.now().replace(hour=10, minute=0)

    def tr(pnl, t):
        return Trade("A", "A", 1, 10000, 9900, t, t, "x", pnl)
    journal.append([tr(-2000, now), tr(-1200, now)], "real")
    journal.append([tr(9999, now)], "paper")
    journal.append([tr(-500, now - timedelta(days=3))], "real")
    s = Settings()
    s.risk.daily_max_loss = 3000
    eng = Engine(ReplayBroker({"A": mkbars([10000] * 5)}, cash=10**7), s, persist=False)
    eng.journal_mode = "real"
    eng.resume_today()
    assert eng.realized_pnl == -3200 and eng.trade_count == 2
    eng._check_daily_limits()
    assert eng.halted_reason and eng.done_for_today
