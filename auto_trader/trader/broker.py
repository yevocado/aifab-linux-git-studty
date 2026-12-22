"""브로커(증권사) 연결.

- NhBroker    : NH투자증권 나무 PLUG Open API (모의투자/실전)  ← 기본
- KisBroker   : 한국투자증권 Open API (모의투자/실전)
- PaperBroker : 내 컴퓨터 안에서만 가짜로 체결 (백테스트·드라이런용)
"""
from __future__ import annotations

import json
import logging
import os
import time as _time
from datetime import datetime, timedelta
from typing import Protocol

import requests

from .config import KisConfig, NhConfig
from .models import Bar

log = logging.getLogger(__name__)


class Broker(Protocol):
    def get_price(self, code: str) -> float: ...
    def get_minute_bars(self, code: str, count: int = 60) -> list[Bar]: ...
    def buy_market(self, code: str, qty: int) -> float | None: ...
    def sell_market(self, code: str, qty: int) -> float | None: ...
    def get_cash(self) -> float: ...
    def volume_rank(self) -> list[dict]: ...


# --------------------------------------------------------------------------
# 한국투자증권
# --------------------------------------------------------------------------
class KisBroker:
    REAL_URL = "https://openapi.koreainvestment.com:9443"
    MOCK_URL = "https://openapivts.koreainvestment.com:29443"
    TOKEN_CACHE = ".kis_token.json"

    def __init__(self, cfg: KisConfig):
        if not (cfg.app_key and cfg.app_secret and cfg.account_no):
            raise ValueError("KIS_APP_KEY / KIS_APP_SECRET / KIS_ACCOUNT_NO 를 .env 에 넣어주세요")
        self.cfg = cfg
        self.base = self.MOCK_URL if cfg.mock else self.REAL_URL
        self.session = requests.Session()
        self._token: str | None = None
        self._token_exp: datetime | None = None
        self._last_call = 0.0

    # ---- 공통 ----
    def _ensure_token(self) -> str:
        if self._token and self._token_exp and datetime.now() < self._token_exp:
            return self._token
        # 토큰은 1분에 1번만 발급 가능 → 파일에 캐시
        if os.path.exists(self.TOKEN_CACHE):
            with open(self.TOKEN_CACHE) as f:
                c = json.load(f)
            exp = datetime.fromisoformat(c["exp"])
            if c.get("base") == self.base and datetime.now() < exp:
                self._token, self._token_exp = c["token"], exp
                return self._token
        r = self.session.post(f"{self.base}/oauth2/tokenP", json={
            "grant_type": "client_credentials",
            "appkey": self.cfg.app_key,
            "appsecret": self.cfg.app_secret,
        }, timeout=10)
        r.raise_for_status()
        data = r.json()
        self._token = data["access_token"]
        self._token_exp = datetime.now() + timedelta(seconds=int(data.get("expires_in", 86400)) - 600)
        with open(self.TOKEN_CACHE, "w") as f:
            json.dump({"token": self._token, "exp": self._token_exp.isoformat(), "base": self.base}, f)
        os.chmod(self.TOKEN_CACHE, 0o600)
        return self._token

    def _headers(self, tr_id: str) -> dict:
        return {
            "content-type": "application/json; charset=utf-8",
            "authorization": f"Bearer {self._ensure_token()}",
            "appkey": self.cfg.app_key,
            "appsecret": self.cfg.app_secret,
            "tr_id": tr_id,
            "custtype": "P",
        }

    def _throttle(self):
        # 모의투자는 초당 호출 제한이 빡빡함(대략 초당 2회) → 여유있게
        gap = 0.55 if self.cfg.mock else 0.06
        wait = self._last_call + gap - _time.monotonic()
        if wait > 0:
            _time.sleep(wait)
        self._last_call = _time.monotonic()

    def _get(self, path: str, tr_id: str, params: dict) -> dict:
        self._throttle()
        r = self.session.get(f"{self.base}{path}", headers=self._headers(tr_id), params=params, timeout=10)
        r.raise_for_status()
        data = r.json()
        if data.get("rt_cd") not in (None, "0"):
            raise RuntimeError(f"KIS 오류 {tr_id}: {data.get('msg_cd')} {data.get('msg1')}")
        return data

    def _post(self, path: str, tr_id: str, body: dict) -> dict:
        self._throttle()
        r = self.session.post(f"{self.base}{path}", headers=self._headers(tr_id), json=body, timeout=10)
        r.raise_for_status()
        data = r.json()
        if data.get("rt_cd") != "0":
            raise RuntimeError(f"KIS 주문 오류 {tr_id}: {data.get('msg_cd')} {data.get('msg1')}")
        return data

    # ---- 시세 ----
    def get_price(self, code: str) -> float:
        d = self._get("/uapi/domestic-stock/v1/quotations/inquire-price", "FHKST01010100",
                      {"FID_COND_MRKT_DIV_CODE": "J", "FID_INPUT_ISCD": code})
        return float(d["output"]["stck_prpr"])

    def get_minute_bars(self, code: str, count: int = 60) -> list[Bar]:
        """당일 1분봉. API 한번에 30개씩이라 여러 번 호출해서 이어붙임."""
        bars: dict[str, Bar] = {}
        cursor = datetime.now().strftime("%H%M%S")
        today = datetime.now().date()
        for _ in range((count + 29) // 30):
            d = self._get("/uapi/domestic-stock/v1/quotations/inquire-time-itemchartprice", "FHKST03010200", {
                "FID_ETC_CLS_CODE": "",
                "FID_COND_MRKT_DIV_CODE": "J",
                "FID_INPUT_ISCD": code,
                "FID_INPUT_HOUR_1": cursor,
                "FID_PW_DATA_INCU_YN": "N",
            })
            rows = d.get("output2") or []
            if not rows:
                break
            for row in rows:
                hhmmss = row["stck_cntg_hour"]
                if not row.get("stck_prpr"):
                    continue
                t = datetime.combine(today, datetime.strptime(hhmmss, "%H%M%S").time())
                bars[hhmmss] = Bar(t, float(row["stck_oprc"]), float(row["stck_hgpr"]),
                                   float(row["stck_lwpr"]), float(row["stck_prpr"]),
                                   int(row.get("cntg_vol") or 0))
            oldest = min(r["stck_cntg_hour"] for r in rows)
            if oldest <= "090000":
                break
            cursor = (datetime.strptime(oldest, "%H%M%S") - timedelta(minutes=1)).strftime("%H%M%S")
        return [bars[k] for k in sorted(bars)][-count:]

    def volume_rank(self) -> list[dict]:
        """거래량 상위 종목 (실전 서버에서만 지원될 수 있음)."""
        d = self._get("/uapi/domestic-stock/v1/quotations/volume-rank", "FHPST01710000", {
            "FID_COND_MRKT_DIV_CODE": "J",
            "FID_COND_SCR_DIV_CODE": "20171",
            "FID_INPUT_ISCD": "0000",
            "FID_DIV_CLS_CODE": "0",
            "FID_BLNG_CLS_CODE": "0",
            "FID_TRGT_CLS_CODE": "111111111",
            "FID_TRGT_EXLS_CLS_CODE": "0000000000",
            "FID_INPUT_PRICE_1": "",
            "FID_INPUT_PRICE_2": "",
            "FID_VOL_CNT": "",
            "FID_INPUT_DATE_1": "",
        })
        out = []
        for row in d.get("output", []):
            out.append({
                "code": row["mksc_shrn_iscd"],
                "name": row["hts_kor_isnm"],
                "price": float(row["stck_prpr"]),
                "change_pct": float(row["prdy_ctrt"]),
                "volume": int(row["acml_vol"]),
            })
        return out

    # ---- 주문/잔고 ----
    def _order(self, code: str, qty: int, side: str) -> float | None:
        if self.cfg.mock:
            tr_id = "VTTC0012U" if side == "buy" else "VTTC0011U"
        else:
            tr_id = "TTTC0012U" if side == "buy" else "TTTC0011U"
        body = {
            "CANO": self.cfg.account_no,
            "ACNT_PRDT_CD": self.cfg.account_product,
            "PDNO": code,
            "ORD_DVSN": "01",          # 01 = 시장가
            "ORD_QTY": str(int(qty)),
            "ORD_UNPR": "0",
        }
        d = self._post("/uapi/domestic-stock/v1/trading/order-cash", tr_id, body)
        log.info("주문 접수 %s %s %s주 (주문번호 %s)", side, code, qty, d.get("output", {}).get("ODNO"))
        # 시장가는 거의 즉시 체결되므로 현재가를 체결가 근사치로 사용
        return self.get_price(code)

    def buy_market(self, code: str, qty: int) -> float | None:
        return self._order(code, qty, "buy")

    def sell_market(self, code: str, qty: int) -> float | None:
        return self._order(code, qty, "sell")

    def get_cash(self) -> float:
        tr_id = "VTTC8434R" if self.cfg.mock else "TTTC8434R"
        d = self._get("/uapi/domestic-stock/v1/trading/inquire-balance", tr_id, {
            "CANO": self.cfg.account_no,
            "ACNT_PRDT_CD": self.cfg.account_product,
            "AFHR_FLPR_YN": "N", "OFL_YN": "", "INQR_DVSN": "02", "UNPR_DVSN": "01",
            "FUND_STTL_ICLD_YN": "N", "FNCG_AMT_AUTO_RDPT_YN": "N", "PRCS_DVSN": "00",
            "CTX_AREA_FK100": "", "CTX_AREA_NK100": "",
        })
        out2 = d.get("output2") or [{}]
        # 주문가능금액에 가까운 값: 익일정산금액(prvs_rcdl_excc_amt) 없으면 예수금
        return float(out2[0].get("prvs_rcdl_excc_amt") or out2[0].get("dnca_tot_amt") or 0)


# --------------------------------------------------------------------------
# 가짜 브로커 (시뮬레이션)
# --------------------------------------------------------------------------
def mask(acct: str) -> str:
    """계좌번호 가리기 (공개 로그에 남지 않게)"""
    acct = str(acct)
    return acct[:3] + "*" * max(len(acct) - 5, 0) + acct[-2:] if len(acct) > 5 else "***"


def naver_last_price(code: str) -> float:
    """네이버 1분봉의 마지막 체결가 (지연 1분 이내). 장 전/후면 최근 거래일 종가."""
    from datetime import timedelta
    from zoneinfo import ZoneInfo
    from .data import fetch_minutes
    now = datetime.now(ZoneInfo("Asia/Seoul")).replace(tzinfo=None)
    for back in (timedelta(minutes=30), timedelta(days=5)):
        bars = fetch_minutes(code, now - back, now)
        if bars:
            return bars[-1].close
    raise RuntimeError(f"{code} 네이버 시세 없음")


def tick_size(price: float) -> float:
    """KRX 호가단위 (2023년 개편 기준)"""
    for limit, tick in ((2_000, 1), (5_000, 5), (20_000, 10), (50_000, 50),
                        (200_000, 100), (500_000, 500)):
        if price < limit:
            return tick
    return 1_000


class PaperBroker:
    """시세는 외부(시뮬레이터나 실제 시세)에서 받고, 주문만 가짜로 체결.

    백테스트에서는 '신호가 난 봉의 다음 봉 시가'에 1호가 불리하게 체결시킴
    (신호 보고 주문 넣는 사이 가격이 움직이는 것 + 시장가 스프레드 반영).
    """

    def __init__(self, cash: float = 3_000_000, price_source: "Broker | None" = None,
                 slippage_pct: float = 0.05, slippage_ticks: int = 0):
        self.cash = cash
        self.price_source = price_source
        self.slippage_pct = slippage_pct
        self.slippage_ticks = slippage_ticks
        self.holdings: dict[str, int] = {}
        self._bars: dict[str, list[Bar]] = {}   # 시뮬레이터가 채워 넣는 분봉
        self._next_open: dict[str, float] = {}
        self.orders: dict[str, dict] = {}
        self._oid = 0

    # 시뮬레이터용
    def feed(self, code: str, bars: list[Bar], next_open: float | None = None):
        self._bars[code] = bars
        if next_open is not None:
            self._next_open[code] = next_open

    def _fill(self, code: str, side: int) -> float:
        if not self.price_source and code in self._next_open:
            p = self._next_open[code]
            if self.slippage_ticks:
                return p + side * tick_size(p) * self.slippage_ticks
        else:
            p = self.get_price(code)
        return p * (1 + side * self.slippage_pct / 100)

    def get_minute_bars(self, code: str, count: int = 60) -> list[Bar]:
        if self.price_source:
            return self.price_source.get_minute_bars(code, count)
        return self._bars.get(code, [])[-count:]

    def get_price(self, code: str) -> float:
        if self.price_source:
            return self.price_source.get_price(code)
        return self._bars[code][-1].close

    def volume_rank(self) -> list[dict]:
        if self.price_source:
            return self.price_source.volume_rank()
        return []

    def warning_reason(self, code: str) -> str:
        fn = getattr(self.price_source, "warning_reason", None)
        return fn(code) if fn else ""

    def buy_market(self, code: str, qty: int) -> float | None:
        price = self._fill(code, +1)
        if price * qty > self.cash:
            return None
        self.cash -= price * qty
        self.holdings[code] = self.holdings.get(code, 0) + qty
        return price

    def sell_market(self, code: str, qty: int) -> float | None:
        if self.holdings.get(code, 0) < qty:
            return None
        price = self._fill(code, -1)
        self.cash += price * qty
        self.holdings[code] -= qty
        return price

    def get_cash(self) -> float:
        return self.cash

    # ---- 지정가 주문 흉내: 주문 이후 지금가나 봉의 저가/고가가 주문가에 닿으면 체결 ----
    # 12/17: 예전엔 '뚫고 지나가야' 체결로 해서 가짜돈 매수 17번 중 8번이 미체결이었는데
    #   실전(같은 방식으로 지금가에 지정가 주문)은 8번 중 7번이 30~60초 안에 체결됨.
    #   예) 12/17 한국항공우주 96,600원: 실전은 체결, 가짜돈은 저가가 딱 96,600이라 미체결.
    def place_limit(self, code: str, side: str, qty: int, price: float) -> str | None:
        if side == "sell" and self.holdings.get(code, 0) < qty:
            return None
        if side == "buy" and price * qty > self.cash:
            return None
        last = self.get_minute_bars(code, 1)
        self._oid += 1
        oid = str(self._oid)
        self.orders[oid] = {"code": code, "side": side, "qty": qty, "price": price,
                            "after": last[-1].time if last else None, "filled": 0, "canceled": False}
        return oid

    def order_status(self, po) -> tuple[int, float, int]:
        o = self.orders[po.order_id]
        if not o["filled"] and not o["canceled"]:
            try:
                now_p = self.get_price(o["code"])
            except Exception:
                now_p = None
            bars = [b for b in self.get_minute_bars(o["code"], 400)
                    if o["after"] is None or b.time > o["after"]]
            lows = [b.low for b in bars] + ([now_p] if now_p else [])
            highs = [b.high for b in bars] + ([now_p] if now_p else [])
            if (o["side"] == "buy" and lows and min(lows) <= o["price"]) or \
               (o["side"] == "sell" and highs and max(highs) >= o["price"]):
                o["filled"] = o["qty"]
                if o["side"] == "buy":
                    self.cash -= o["price"] * o["qty"]
                    self.holdings[o["code"]] = self.holdings.get(o["code"], 0) + o["qty"]
                else:
                    self.cash += o["price"] * o["qty"]
                    self.holdings[o["code"]] -= o["qty"]
        open_qty = 0 if (o["filled"] or o["canceled"]) else o["qty"]
        return o["filled"], o["price"], open_qty

    def cancel(self, po) -> bool:
        o = self.orders[po.order_id]
        if not o["filled"]:
            o["canceled"] = True
        return True


# --------------------------------------------------------------------------
# NH투자증권 나무 (PLUG Open API) — https://www.nhplug.com/llms.txt (명세 261015 기준)
# --------------------------------------------------------------------------
class NhBroker:
    """나무증권 PLUG REST API.

    - 모든 호출: POST + {"Input_0": {...}} / 응답 Output_0, Output_1 … + rsp_cd, rsp_msg
    - 토큰은 운영 서버(api)에서만 발급되고, 모의투자(moapi)에서도 같은 토큰을 씀
    - 토큰 재발급 = 보안 알림 → 24시간 파일 캐시, 401일 때만 재발급
    - 초당 5건 제한 → 초당 4건으로 스로틀
    - 분봉 API가 없어서 '당일시간대별체결'을 1분 단위로 묶어서 분봉을 만듦
    - 거래량 순위 API가 없음 → 종목 후보는 뉴스에서 찾음 (screener 참고)
    """
    LIVE_URL = "https://api.nhplug.com:8443"
    MOCK_URL = "https://moapi.nhplug.com:8443"
    TOKEN_CACHE = ".nh_token.json"

    def __init__(self, cfg: NhConfig):
        if not (cfg.app_key and cfg.app_secret):
            raise ValueError("NH_APP_KEY / NH_APP_SECRET 을 .env 에 넣어주세요 (www.nhplug.com 에서 발급)")
        self.cfg = cfg
        self.base = self.MOCK_URL if cfg.mock else self.LIVE_URL
        self.session = requests.Session()
        self._token: str | None = None
        self._token_exp = 0.0
        self._calls: list[float] = []
        self._bars: dict[str, dict[str, Bar]] = {}   # 종목별 분봉 캐시 {HHMM: Bar}
        self._order_info: dict[str, tuple] = {}
        self.account = cfg.account_no or self._pick_account()

    # ---- 공통 ----
    def _token_now(self, force: bool = False) -> str:
        now = _time.time()
        if not force and self._token and self._token_exp > now + 60:
            return self._token
        if not force and os.path.exists(self.TOKEN_CACHE):
            try:
                with open(self.TOKEN_CACHE) as f:
                    c = json.load(f)
                if c.get("key") == self.cfg.app_key[-6:] and c["exp"] > now + 60:
                    self._token, self._token_exp = c["token"], c["exp"]
                    return self._token
            except Exception:
                pass
        for attempt in range(6):
            try:
                r = self.session.post(f"{self.LIVE_URL}/oauth2/token", params={
                    "appkey": self.cfg.app_key,
                    "appsecretkey": self.cfg.app_secret,
                    "grant_type": "client_credentials",
                    "scope": "oob",
                }, headers={"content-type": "application/x-www-form-urlencoded"}, timeout=10)
            except (requests.ConnectionError, requests.Timeout) as e:
                # 12/23 가짜돈 미시작 원인: 나무 서버가 잠깐 응답 없음. 토큰 요청은 주문이 아니라 다시 보내도 안전함
                # (원래 오류에는 키가 든 주소가 있어서 종류만 남김)
                if attempt == 5:
                    raise RuntimeError(f"나무 서버 접속 실패 ({type(e).__name__})") from None
                log.info("나무 서버 접속 실패(%s) → %d초 쉬고 다시", type(e).__name__, 5 * (attempt + 1))
                _time.sleep(5 * (attempt + 1))
                continue
            # 실전·가짜돈 작업이 같은 순간에 토큰을 받으면 '호출 건수 초과'(IGW42903/429)가 남 → 쉬고 다시
            busy = r.status_code == 429 or "IGW42903" in r.text
            if not busy or attempt == 5:
                break
            log.info("나무 토큰 발급 호출 제한 → %d초 쉬고 다시", 3 * (attempt + 1))
            _time.sleep(3 * (attempt + 1))
        if r.status_code != 200:
            raise RuntimeError(f"나무 토큰 발급 실패 HTTP {r.status_code}: {r.text[:200]}")
        d = r.json()
        self._token = d["access_token"]
        self._token_exp = now + int(d.get("expires_in", 86400))
        with open(self.TOKEN_CACHE, "w") as f:
            json.dump({"token": self._token, "exp": self._token_exp, "key": self.cfg.app_key[-6:]}, f)
        os.chmod(self.TOKEN_CACHE, 0o600)
        log.info("나무 접근토큰 발급 (24시간 유효)")
        return self._token

    def _throttle(self):
        while True:
            now = _time.monotonic()
            self._calls = [t for t in self._calls if now - t < 1.0]
            if len(self._calls) < (2 if self.cfg.mock else 4):   # 모의서버는 제한이 더 빡빡함
                self._calls.append(now)
                return
            _time.sleep(1.0 - (now - self._calls[0]) + 0.01)

    def _call(self, path: str, inp: dict, cts: str | None = None, cts_flag: str | None = None):
        """(본문, 응답헤더) 반환. HTTP 200 이 아니면 예외."""
        reissued = False
        for attempt in range(5):
            headers = {"authorization": f"Bearer {self._token_now(force=reissued)}",
                       "content-type": "application/json; charset=UTF-8"}
            if cts:
                headers["cts"] = cts
            if cts_flag:
                headers["cts_flag"] = cts_flag
            self._throttle()
            r = self.session.post(f"{self.base}{path}", headers=headers,
                                  data=json.dumps({"Input_0": inp}), timeout=10)
            if (r.status_code == 401 or "IGW40043" in r.text) and not reissued:
                reissued = True
                continue  # 토큰 무효 → 1번만 재발급
            if r.status_code == 429 and attempt < 4:
                log.info("나무 호출 제한(429) → %d초 쉬고 다시", attempt + 1)
                _time.sleep(attempt + 1)   # 호출 제한은 토큰 문제가 아님 → 재발급 없이 간격만 늘림
                continue
            break
        try:
            data = r.json()
        except ValueError:
            data = {"raw": r.text}
        if r.status_code != 200:
            raise RuntimeError(f"나무 API 오류 {path} HTTP {r.status_code}: "
                               f"{data.get('rsp_msg') or data.get('error_description') or r.text[:200]}")
        return data, {k.lower(): v for k, v in r.headers.items()}

    @staticmethod
    def _fail(path: str, data: dict) -> RuntimeError:
        return RuntimeError(f"나무 {path} 실패 [{data.get('rsp_cd')}] {data.get('rsp_msg')}")

    def _pick_account(self) -> str:
        data, _ = self._call("/n2/acctinfo", {})
        want = ("03",) if self.cfg.mock else ("01", "02")
        for a in data.get("Output_0") or []:
            if a.get("acct_type") in want:
                log.info("나무 계좌 자동 선택: %s (%s)", mask(a["acct_no"]), "모의투자" if self.cfg.mock else "실전")
                return a["acct_no"]
        raise RuntimeError(f"{'모의투자(03)' if self.cfg.mock else '실전(01/02)'} 계좌가 없습니다. "
                           f"nhplug.com 에서 계좌 연동/모의투자 신청을 확인하세요. 응답: {data.get('rsp_msg')}")

    # ---- 시세 ----
    def quote(self, code: str) -> dict:
        path = "/krstock/quote/v1/currentPrice"
        data, _ = self._call(path, {"market_cd": "KRX", "iem_cd": code})
        o = data.get("Output_0")
        if not o or not o.get("stck_prpr"):
            raise self._fail(path, data)
        return o

    def get_price(self, code: str) -> float:
        if self.cfg.mock:   # 모의투자 서버는 현재가 API를 안 줌 → 네이버 1분봉 마지막 가격
            return naver_last_price(code)
        return float(self.quote(code)["stck_prpr"])

    def warning_reason(self, code: str) -> str:
        """투자경고·단기과열·VI 등 단타하면 안 되는 상태면 사유 반환."""
        if self.cfg.mock:   # 모의투자 서버에서는 조회 불가 → 생략
            return ""
        o = self.quote(code)
        alarm = {"1": "투자주의", "2": "투자경고", "3": "투자위험예고", "4": "투자위험예고", "5": "투자위험"}
        if o.get("mrkt_alrm_code") in alarm and o.get("mrkt_alrm_code") != "1":
            return alarm[o["mrkt_alrm_code"]]
        if o.get("short_over_code") in ("2", "3"):
            return "단기과열종목"
        if o.get("sltr_yn") == "Y":
            return "정리매매"
        if o.get("invt_epmd_yn") == "Y":
            return "투자유의"
        return ""

    def get_minute_bars(self, code: str, count: int = 60) -> list[Bar]:
        """당일시간대별체결을 1분 단위로 묶어 분봉 생성. 이미 받은 시간대는 캐시 재사용."""
        path = "/krstock/quote/v1/currentExecution"
        cache = self._bars.setdefault(code, {})
        today = datetime.now().date()
        known_upto = max(cache) if cache else ""
        ticks: list[tuple[str, float, int]] = []
        cts = flag = None
        for _ in range(8 if not cache else 2):
            data, hdr = self._call(path, {"market_cd": "KRX", "iem_cd": code,
                                          "array_cnt": "500", "view_main_yn": "Y"}, cts, flag)
            rows = data.get("Output_0") or []
            if not rows:
                break
            reached_known = False
            for row in rows:
                digits = "".join(ch for ch in str(row.get("bsop_hour", "")) if ch.isdigit())
                if len(digits) < 4 or not row.get("stck_prpr"):
                    continue
                hhmm = digits[:4]
                ticks.append((digits[:6].ljust(6, "0"), abs(float(row["stck_prpr"])), int(row.get("cntg_vol") or 0)))
                if known_upto and hhmm < known_upto:
                    reached_known = True
            mins = {t[0][:4] for t in ticks}
            if reached_known or (len(mins) >= count + 1):
                break
            new_cts, flag = hdr.get("cts"), hdr.get("cts_flag")
            if not new_cts or new_cts == cts or (flag or "").upper() == "N":
                break
            cts = new_cts
        # 1분 단위로 묶기 (시간순)
        ticks.sort(key=lambda t: t[0])
        fresh: dict[str, Bar] = {}
        for hhmmss, price, vol in ticks:
            hhmm = hhmmss[:4]
            b = fresh.get(hhmm)
            if b is None:
                t = datetime.combine(today, datetime.strptime(hhmm, "%H%M").time())
                fresh[hhmm] = Bar(t, price, price, price, price, vol)
            else:
                b.high, b.low, b.close, b.volume = max(b.high, price), min(b.low, price), price, b.volume + vol
        # 새로 받은 데이터 중 가장 오래된 분은 잘려서 불완전할 수 있으니 캐시에 있으면 캐시 우선
        oldest_new = min(fresh) if fresh else None
        for hhmm, b in fresh.items():
            if hhmm == oldest_new and hhmm in cache:
                continue
            cache[hhmm] = b
        keys = sorted(cache)[-max(count, 120):]
        self._bars[code] = {k: cache[k] for k in keys}
        return [cache[k] for k in keys][-count:]

    def volume_rank(self) -> list[dict]:
        return []  # 나무 API 에는 순위 조회가 없음 → 뉴스에서 후보를 찾음

    # ---- 주문/잔고 ----
    def _send(self, code: str, qty: int, side: str, price: float | None) -> str | None:
        """price=None 이면 시장가(05), 아니면 지정가(01 보통가). 주문번호 반환."""
        path = "/krstock/order/v1/cashBuy" if side == "buy" else "/krstock/order/v1/cashSell"
        data, _ = self._call(path, {
            "act_no": self.account,
            "iem_cd": code,
            "orr_qty": int(qty),
            "orr_pr": 0 if price is None else int(price),
            "nmn_pr_tp_cd": "05" if price is None else "01",
            "orr_cnd_dit_cd": "00",      # 조건 없음
            "ssl_nmn_pr_dit_cd": "00",   # 공매도 아님
            "rmt_mkt_cd": "KRX",
            "sor_mkt_sli_yn": "N",
        })
        o = data.get("Output_0") or {}
        no = o.get("mkt_orr_no") or o.get("anw_cld_mkt_orr_no1")
        if not no:
            log.error("주문 거부: %s", self._fail(path, data))
            return None
        log.info("주문 접수 %s %s %s주 %s (주문번호 %s) %s", side, code, qty,
                 "시장가" if price is None else f"@{price:,.0f}", no, data.get("rsp_msg", ""))
        self._order_info[str(no)] = (code, side, int(qty), price)
        return str(no)

    def _order(self, code: str, qty: int, side: str) -> float | None:
        no = self._send(code, qty, side, None)
        if not no:
            return None
        # 실제 체결 평균가 확인 (최대 3초), 못 받으면 현재가로 근사
        for _ in range(6):
            _time.sleep(0.5)
            try:
                filled, avg, _ = self._status(no)
                if filled >= qty and avg:
                    return avg
            except Exception as e:
                log.debug("체결 조회 실패: %s", e)
        return self.get_price(code)

    def _status(self, order_no: str) -> tuple[int, float, int]:
        path = "/krstock/inquiry/v1/dailyOrderExecution"
        data, _ = self._call(path, {"orr_dt": datetime.now().strftime("%Y%m%d"), "act_no": self.account,
                                    "itg_orr_no": int(order_no), "orr_mkt_cd": "00", "ost_cns_dit": "0"})
        rows = data.get("Output_0") or []
        row = next((r for r in rows if str(r.get("itg_orr_no")) == order_no), None)
        if row is None:
            # 주문번호 체계가 달라 못 찾으면 같은 종목·수량·가격의 가장 최근 주문으로 대체
            code, side, qty, price = self._order_info.get(order_no, (None, None, None, None))
            cands = [r for r in rows if r.get("iem_cd", "").endswith(code or "?") and int(r.get("orr_qty") or 0) == qty
                     and (price is None or int(float(r.get("orr_pr") or 0)) == int(price))]
            row = cands[0] if cands else None
        if row is None:
            raise RuntimeError(f"주문 {order_no} 체결내역을 못 찾음: {data.get('rsp_msg')}")
        return (int(row.get("tot_cns_qty") or 0), float(row.get("cns_avg_uit_pr") or 0),
                int(row.get("ny_cns_qty") or 0))

    def place_limit(self, code: str, side: str, qty: int, price: float) -> str | None:
        return self._send(code, qty, side, price)

    def order_status(self, po) -> tuple[int, float, int]:
        return self._status(po.order_id)

    def cancel(self, po) -> bool:
        path = "/krstock/order/v1/cancel"
        data, _ = self._call(path, {"act_no": self.account, "org_mkt_orr_no": int(po.order_id),
                                    "all_pat_dit_cd": "1", "iem_cd": po.code})
        ok = bool((data.get("Output_0") or {}).get("mkt_orr_no"))
        if not ok:
            log.warning("취소 응답 확인 필요: [%s] %s", data.get("rsp_cd"), data.get("rsp_msg"))
        return ok

    def buy_market(self, code: str, qty: int) -> float | None:
        return self._order(code, qty, "buy")

    def sell_market(self, code: str, qty: int) -> float | None:
        return self._order(code, qty, "sell")

    def get_cash(self) -> float:
        path = "/krstock/inquiry/v1/balance"
        data, _ = self._call(path, {"act_no": self.account, "bnc_bse_cd": "1", "ltg_aot_dit_cd": "1",
                                    "aet_bse": "1", "qut_dit_cd": "KRX", "aly_qut_cd": "1"})
        o = data.get("Output_0")
        if not o:
            raise self._fail(path, data)
        # 100% 주문가능금액(미수 안 쓰는 범위) → 없으면 D+2 예수금
        cash = float(o.get("orr_pbl_amt4") or o.get("nxt2_dd_dca") or o.get("dca") or 0)
        if not cash:   # 잔고조회가 0이면 매수가능조회로 한 번 더 확인
            try:
                cash = self.buyable_cash()
            except Exception as e:
                log.debug("매수가능금액 조회 실패: %s", e)
        return cash

    def buyable_cash(self, code: str = "005930") -> float:
        """매수가능수량조회의 '미수 없는 현금 주문가능금액'"""
        path = "/krstock/inquiry/v1/buyableQuantity"
        data, _ = self._call(path, {"ost_dit_cd": "1", "act_no": self.account, "iem_cd": code,
                                    "nmn_pr_tp_cd": "05"})
        o = data.get("Output_0")
        if not o:
            raise self._fail(path, data)
        return float(o.get("csh_orr_pbl_amt") or o.get("orr_pbl_amt3") or o.get("dca") or 0)
