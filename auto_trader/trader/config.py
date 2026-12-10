"""설정값. 환경변수(.env)로 덮어쓸 수 있다."""
from __future__ import annotations

import os
from dataclasses import dataclass, field


def _load_dotenv(path: str = ".env") -> None:
    """python-dotenv 없이 간단히 .env 읽기 (KEY=VALUE 형식)."""
    if not os.path.exists(path):
        return
    with open(path, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            k, v = line.split("=", 1)
            v = v.split(" #", 1)[0]  # 줄 끝 주석 제거
            os.environ.setdefault(k.strip(), v.strip().strip('"').strip("'"))


def _env(key: str, default):
    raw = os.environ.get(key)
    if raw is None or raw == "":
        return default
    if isinstance(default, bool):
        return raw.lower() in ("1", "true", "yes", "y")
    return type(default)(raw)


@dataclass
class StrategyConfig:
    bar_minutes: int = 3              # 신호 계산용 봉 길이(분). 3·5분봉이면 잡음이 줄고 노리는 폭이 커짐
    entry_mode: str = "bb"            # "bb"(볼린저 역추세) / "vwap"(VWAP 역추세) / "pullback"(눌림목) / "breakout"(돌파)
    vwap_k: float = 2.0
    # 볼린저밴드 / RSI (1분봉 기준)
    bb_period: int = 20
    bb_k: float = 2.0
    rsi_period: int = 14
    rsi_buy_below: float = 35.0       # RSI가 이 값보다 낮으면 '충분히 떨어졌다'
    # 추세형(눌림목/돌파) 공통
    trend_min_day_change_pct: float = 2.0   # 시가 대비 이만큼 오른 '강한' 종목만
    trend_max_day_change_pct: float = 15.0  # 너무 많이 오른 종목(상한가 근처)은 제외
    pb_lookback: int = 15             # 눌림목: 최근 몇 분 안에 고점을 찍었어야 하나
    pb_min_depth_pct: float = 0.7     # 눌림목: 고점 대비 최소 눌림 %
    pb_max_depth_pct: float = 3.0     # 눌림목: 이보다 깊으면 추세 깨진 것
    pb_touch_pct: float = 0.3         # 눌림목: 20분선/VWAP 에 이 % 이내로 다가와야 함
    bo_lookback: int = 30             # 돌파: 최근 몇 분 고점을 넘어야 하나
    bo_vol_mult: float = 2.0          # 돌파: 거래량이 평균의 몇 배 이상
    bo_max_ext_pct: float = 3.0       # 돌파: VWAP 보다 이 % 넘게 위면 추격 안 함
    vol_confirm: float = 0.0          # 반등 봉 거래량 ≥ 최근평균×이 값 (0=끔)
    min_day_change_pct: float = -100  # 시가 대비 이 % 아래로 무너진 종목은 안 삼 (-100=끔)
    min_day_change_from: str = ""     # 이 시각부터만 위 필터 적용 (""=하루 종일). 장 초반 급락 반등은 허용할 때
    max_drop_from_high_pct: float = 0 # 당일 고점 대비 이 % 넘게 빠진 종목은 안 삼 (0=끔)
    # 청산 규칙
    take_profit_pct: float = 2.0      # +2.0% 면 익절
    stop_loss_pct: float = 2.0        # -2.0% 면 손절
    use_atr: bool = False             # 종목 변동성(ATR)에 맞춰 익절/손절 자동 조절
    tp_atr: float = 3.0
    sl_atr: float = 3.0
    min_tp_pct: float = 0.6
    max_tp_pct: float = 2.5
    min_sl_pct: float = 0.6
    max_sl_pct: float = 2.0
    trail_start_pct: float = 0.0      # 고점 수익이 이 % 넘으면 트레일링 시작 (0=끔, 고정 익절 사용)
    trail_gap_pct: float = 0.5        # 고점 대비 이만큼 밀리면 매도
    peak_uses_high: bool = False
    breakeven_after_pct: float = 0.0  # 이만큼 올랐다 비용 수준으로 돌아오면 정리 (0=끔)
    exit_at_mean: str = "upper"       # ""=안씀, "mean"=중앙(VWAP/MA)에서, "upper"=상단밴드에서 익절
    max_hold_minutes: int = 40        # 너무 오래 안 오르면 정리
    # 거래 시간 (장 초반 10분 / 막판은 피함)
    entry_start: str = "10:30"       # 장 초반 1시간 반은 너무 거칠어서 손절이 잦음 (실데이터 검증)
    entry_end: str = "14:00"         # 늦게 사면 반등 전에 장마감 청산됨
    force_exit: str = "15:15"         # 무조건 전량 청산 (오버나잇 금지)
    skip_lunch: bool = False          # 점심 시간대(거래 적고 지루한 구간) 진입 안 함
    lunch_start: str = "11:30"
    lunch_end: str = "13:00"


@dataclass
class RiskConfig:
    daily_profit_target: int = 30_000   # 오늘 용돈 목표(원). 달성하면 그날 매매 종료
    daily_max_loss: int = 20_000        # 이만큼 잃으면 그날 매매 종료
    budget_per_trade: int = 1_000_000   # 한 종목에 넣을 최대 금액
    max_positions: int = 2              # 동시에 보유할 최대 종목 수
    max_trades_per_day: int = 10
    reentry_cooldown_min: int = 10      # 같은 종목 청산 후 재진입 대기시간
    max_consecutive_losses: int = 0     # 연속 손절 이 횟수면 그날 중단 (0=끔)
    cap_by_daily_loss: bool = True      # 손절돼도 하루 손실한도를 못 넘게 매수 금액을 줄임
    slippage_buffer_pct: float = 0.3    # 손절 때 -손절%보다 더 밀려 팔릴 수 있는 여유분
    market_filter_pct: float = 0.0      # 지수ETF가 최근 15분간 이 % 넘게 빠지면 신규매수 중단 (0=끔)
    # 주문 방식: 시장가는 매번 호가 1칸씩 손해(스프레드) → 지정가가 유리
    entry_order: str = "limit"          # "limit"(지정가) / "market"(시장가)
    entry_offset_ticks: int = 0         # 지정가 매수: 현재가에서 몇 호가 아래에 걸지
    entry_wait_min: float = 2           # 이 시간 안에 안 사지면 주문 취소
    exit_order: str = "limit"           # 익절/시간청산은 지정가, 손절·장마감은 항상 시장가
    exit_offset_ticks: int = 0
    exit_wait_min: float = 1            # 이 시간 안에 안 팔리면 시장가로 정리
    commission_pct: float = 0.01        # 매수/매도 각각 수수료(%) — 나무 API 기본 0.01%, 증권사마다 다름
    sell_tax_pct: float = 0.20          # 매도 시 증권거래세(%) — 연도/시장별로 확인할 것


@dataclass
class ScreenerConfig:
    candidates_from_volume_rank: int = 30   # (한투) 거래량 상위 몇 종목을 후보로 볼지
    candidates_from_news: int = 25          # 뉴스에 많이 나온 종목 몇 개를 후보로 볼지
    # 오늘 '움직이는 종목'을 찾을 때 쓰는 뉴스 검색어
    discover_queries: tuple = ("특징주", "급등", "강세 종목", "상한가", "수주 공시", "거래량 급증")
    watch_count: int = 5                    # 최종적으로 감시할 종목 수
    min_price: int = 2_000
    max_price: int = 200_000
    min_range_pct: float = 2.0              # 장중 변동폭(고가-저가)/시가 최소
    max_range_pct: float = 15.0             # 너무 미친 듯이 움직이는(상한가 근처) 종목 제외
    max_change_pct: float = 20.0            # 전일대비 등락률 상한 (상한가 추격 금지)
    mode: str = "swing"                     # "swing"(출렁이는 종목) / "momentum"(오늘 강하게 오르는 종목)
    momentum_min_change_pct: float = 2.0    # momentum: 시가 대비 최소 상승률
    max_tick_pct: float = 0.15              # 호가 1칸이 가격의 이 % 넘는 종목 제외 (스프레드 비용 큼)
    max_trend_ratio: float = 0.7            # 한방향 추세 정도가 이 값 넘으면 제외 (1=완전 일방향)
    rescreen_minutes: int = 20              # 감시 종목 다시 고르는 주기(분)
    first_screen: str = "09:25"              # 첫 감시 종목 선정 시각
    warmup_prev_day: bool = False           # 전날 분봉을 앞에 붙여 장 시작 직후부터 지표 계산 (급락 잡기)
    news_lookback_hours: int = 18
    # 이런 단어가 뉴스에 있으면 그 종목은 아예 제외
    blacklist_keywords: tuple = (
        "횡령", "배임", "상장폐지", "거래정지", "감사의견", "불성실공시",
        "유상증자", "관리종목", "투자경고", "투자위험", "파산", "회생",
    )
    positive_keywords: tuple = (
        "수주", "계약", "호실적", "흑자", "최대 실적", "신고가", "승인", "특허",
        "공급", "MOU", "협력", "인수", "급등", "상승",
    )


@dataclass
class KisConfig:
    app_key: str = ""
    app_secret: str = ""
    account_no: str = ""        # 계좌번호 앞 8자리
    account_product: str = "01" # 계좌상품코드 뒤 2자리
    mock: bool = True           # True = 모의투자 서버 (기본값! 실전은 직접 False로 바꿔야 함)


@dataclass
class NhConfig:
    """NH투자증권 나무 PLUG (www.nhplug.com)"""
    app_key: str = ""
    app_secret: str = ""
    account_no: str = ""        # 비워두면 계좌목록에서 자동 선택 (모의=03, 실전=01/02)
    mock: bool = True           # True = 모의투자 서버 (기본값!)


@dataclass
class NaverConfig:
    client_id: str = ""
    client_secret: str = ""


@dataclass
class Settings:
    broker: str = "nh"          # "nh"(나무증권) 또는 "kis"(한국투자증권)
    nh: NhConfig = field(default_factory=NhConfig)
    kis: KisConfig = field(default_factory=KisConfig)
    naver: NaverConfig = field(default_factory=NaverConfig)
    strategy: StrategyConfig = field(default_factory=StrategyConfig)
    risk: RiskConfig = field(default_factory=RiskConfig)
    screener: ScreenerConfig = field(default_factory=ScreenerConfig)
    poll_seconds: int = 30
    bar_source: str = "naver"   # 분봉 출처: "naver"(백테스트와 같은 데이터) / "broker"(증권사 API)
    state_file: str = "state.json"
    log_file: str = "trader.log"


def load_settings(dotenv_path: str = ".env") -> Settings:
    _load_dotenv(dotenv_path)
    s = Settings()
    s.broker = _env("BROKER", s.broker).lower()
    s.nh = NhConfig(
        app_key=_env("NH_APP_KEY", ""),
        app_secret=_env("NH_APP_SECRET", ""),
        account_no=_env("NH_ACCOUNT_NO", ""),
        mock=_env("NH_MOCK", True),
    )
    s.kis = KisConfig(
        app_key=_env("KIS_APP_KEY", ""),
        app_secret=_env("KIS_APP_SECRET", ""),
        account_no=_env("KIS_ACCOUNT_NO", ""),
        account_product=_env("KIS_ACCOUNT_PRODUCT", "01"),
        mock=_env("KIS_MOCK", True),
    )
    s.naver = NaverConfig(
        client_id=_env("NAVER_CLIENT_ID", ""),
        client_secret=_env("NAVER_CLIENT_SECRET", ""),
    )
    r = s.risk
    r.daily_profit_target = _env("DAILY_PROFIT_TARGET", r.daily_profit_target)
    r.daily_max_loss = _env("DAILY_MAX_LOSS", r.daily_max_loss)
    r.budget_per_trade = _env("BUDGET_PER_TRADE", r.budget_per_trade)
    r.max_positions = _env("MAX_POSITIONS", r.max_positions)
    r.commission_pct = _env("COMMISSION_PCT", r.commission_pct)
    r.sell_tax_pct = _env("SELL_TAX_PCT", r.sell_tax_pct)
    st = s.strategy
    st.take_profit_pct = _env("TAKE_PROFIT_PCT", st.take_profit_pct)
    st.stop_loss_pct = _env("STOP_LOSS_PCT", st.stop_loss_pct)
    st.min_day_change_pct = _env("MIN_DAY_CHANGE_PCT", float(st.min_day_change_pct))
    st.min_day_change_from = _env("MIN_DAY_CHANGE_FROM", st.min_day_change_from)
    st.entry_start = _env("ENTRY_START", st.entry_start)
    st.force_exit = _env("FORCE_EXIT", st.force_exit)
    st.entry_end = _env("ENTRY_END", st.entry_end)
    st.rsi_buy_below = _env("RSI_BUY_BELOW", float(st.rsi_buy_below))
    st.max_hold_minutes = _env("MAX_HOLD_MINUTES", st.max_hold_minutes)
    st.trail_start_pct = _env("TRAIL_START_PCT", float(st.trail_start_pct))
    st.trail_gap_pct = _env("TRAIL_GAP_PCT", float(st.trail_gap_pct))
    st.breakeven_after_pct = _env("BREAKEVEN_AFTER_PCT", float(st.breakeven_after_pct))
    em = _env("EXIT_AT_MEAN", st.exit_at_mean)
    st.exit_at_mean = "" if em == "none" else em      # 환경변수로 '안 씀'은 none
    sc = s.screener
    sc.first_screen = _env("FIRST_SCREEN", sc.first_screen)
    sc.warmup_prev_day = _env("WARMUP_PREV_DAY", sc.warmup_prev_day)
    sc.watch_count = _env("WATCH_COUNT", sc.watch_count)
    s.poll_seconds = _env("POLL_SECONDS", s.poll_seconds)
    s.bar_source = _env("BAR_SOURCE", s.bar_source).lower()
    return s
