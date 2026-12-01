"""브로커(증권사) 연결.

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

from .config import KisConfig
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
class PaperBroker:
    """시세는 외부(시뮬레이터나 실제 KIS 시세)에서 받고, 주문만 가짜로 체결."""

    def __init__(self, cash: float = 3_000_000, price_source: "Broker | None" = None,
                 slippage_pct: float = 0.05):
        self.cash = cash
        self.price_source = price_source
        self.slippage_pct = slippage_pct
        self.holdings: dict[str, int] = {}
        self._bars: dict[str, list[Bar]] = {}   # 시뮬레이터가 채워 넣는 분봉

    # 시뮬레이터용
    def feed(self, code: str, bars: list[Bar]):
        self._bars[code] = bars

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

    def buy_market(self, code: str, qty: int) -> float | None:
        price = self.get_price(code) * (1 + self.slippage_pct / 100)
        if price * qty > self.cash:
            return None
        self.cash -= price * qty
        self.holdings[code] = self.holdings.get(code, 0) + qty
        return price

    def sell_market(self, code: str, qty: int) -> float | None:
        if self.holdings.get(code, 0) < qty:
            return None
        price = self.get_price(code) * (1 - self.slippage_pct / 100)
        self.cash += price * qty
        self.holdings[code] -= qty
        return price

    def get_cash(self) -> float:
        return self.cash
