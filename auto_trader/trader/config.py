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
    # 볼린저밴드 / RSI (1분봉 기준)
    bb_period: int = 20
    bb_k: float = 2.0
    rsi_period: int = 14
    rsi_buy_below: float = 35.0       # RSI가 이 값보다 낮으면 '충분히 떨어졌다'
    # 청산 규칙
    take_profit_pct: float = 1.2      # +1.2% 면 익절
    stop_loss_pct: float = 1.0        # -1.0% 면 손절
    max_hold_minutes: int = 40        # 너무 오래 안 오르면 정리
    # 거래 시간 (장 초반 10분 / 막판은 피함)
    entry_start: str = "09:10"
    entry_end: str = "14:50"
    force_exit: str = "15:15"         # 무조건 전량 청산 (오버나잇 금지)


@dataclass
class RiskConfig:
    daily_profit_target: int = 30_000   # 오늘 용돈 목표(원). 달성하면 그날 매매 종료
    daily_max_loss: int = 20_000        # 이만큼 잃으면 그날 매매 종료
    budget_per_trade: int = 1_000_000   # 한 종목에 넣을 최대 금액
    max_positions: int = 2              # 동시에 보유할 최대 종목 수
    max_trades_per_day: int = 10
    reentry_cooldown_min: int = 10      # 같은 종목 청산 후 재진입 대기시간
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
    s.poll_seconds = _env("POLL_SECONDS", s.poll_seconds)
    return s
