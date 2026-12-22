"""나무증권 클라이언트를 가짜 서버로 검증 (실제 네트워크 사용 안 함)."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from trader.broker import NhBroker
from trader.config import NhConfig
from trader.master import NameMatcher, Stock


class Resp:
    def __init__(self, body, status=200, headers=None):
        self._body, self.status_code, self.headers = body, status, headers or {}
        self.text = json.dumps(body, ensure_ascii=False)

    def json(self):
        return self._body


class FakeSession:
    def __init__(self):
        self.calls = []

    def post(self, url, params=None, headers=None, data=None, timeout=None):
        body = json.loads(data)["Input_0"] if data else None
        self.calls.append((url, params, headers, body))
        if url.endswith("/oauth2/token"):
            return Resp({"access_token": "TKN", "expires_in": 86400})
        if url.endswith("/n2/acctinfo"):
            return Resp({"rsp_cd": "00000", "Output_0": [
                {"acct_no": "11111111101", "acct_type": "01"},
                {"acct_no": "33333333303", "acct_type": "03"}]})
        if url.endswith("/currentExecution"):
            # 최신순 체결 (09:31 2건, 09:30 3건)
            return Resp({"rsp_cd": "00000", "Output_0": [
                {"bsop_hour": "09:31:40", "stck_prpr": 10100, "cntg_vol": 5},
                {"bsop_hour": "09:31:05", "stck_prpr": 10050, "cntg_vol": 3},
                {"bsop_hour": "09:30:50", "stck_prpr": -10000, "cntg_vol": 2},
                {"bsop_hour": "09:30:20", "stck_prpr": 9900, "cntg_vol": 1},
                {"bsop_hour": "09:30:01", "stck_prpr": 9950, "cntg_vol": 4}]}, headers={"cts_flag": "N"})
        if url.endswith("/currentPrice"):
            return Resp({"rsp_cd": "00000", "Output_0": {"stck_prpr": 10100, "mrkt_alrm_code": "2"}})
        if url.endswith("/dailyOrderExecution"):
            return Resp({"rsp_cd": "00000", "Output_0": [
                {"itg_orr_no": 123, "iem_cd": "005930", "orr_qty": 3, "orr_pr": 0,
                 "tot_cns_qty": 3, "cns_avg_uit_pr": 10080, "ny_cns_qty": 0}]})
        if url.endswith("/cancel"):
            return Resp({"rsp_cd": "00000", "Output_0": {"mkt_orr_no": 124}})
        if url.endswith("/cashBuy") or url.endswith("/cashSell"):
            return Resp({"rsp_cd": "00040", "rsp_msg": "주문이 완료되었습니다", "Output_0": {"mkt_orr_no": 123}})
        raise AssertionError(url)


def make(tmp_path, monkeypatch, mock=True):
    monkeypatch.chdir(tmp_path)
    b = NhBroker.__new__(NhBroker)
    fake = FakeSession()
    b.cfg = NhConfig(app_key="KEY123456", app_secret="SEC", mock=mock)
    b.base = NhBroker.MOCK_URL if mock else NhBroker.LIVE_URL
    b.session, b._token, b._token_exp, b._calls, b._bars, b._order_info = fake, None, 0.0, [], {}, {}
    b.account = b._pick_account()
    return b, fake


def test_token_from_live_and_mock_account(tmp_path, monkeypatch):
    b, fake = make(tmp_path, monkeypatch, mock=True)
    assert fake.calls[0][0] == "https://api.nhplug.com:8443/oauth2/token"   # 토큰은 운영 서버
    assert fake.calls[1][0].startswith("https://moapi.nhplug.com:8443")      # 호출은 모의 서버
    assert b.account == "33333333303"                                        # 03 = 모의투자 계좌
    b2, _ = make(tmp_path, monkeypatch, mock=False)
    assert b2.account == "11111111101"


def test_token_cached_between_runs(tmp_path, monkeypatch):
    make(tmp_path, monkeypatch)
    _, fake2 = make(tmp_path, monkeypatch)
    assert not any(c[0].endswith("/oauth2/token") for c in fake2.calls)    # 재발급 안 함


def test_minute_bars_from_ticks(tmp_path, monkeypatch):
    b, _ = make(tmp_path, monkeypatch)
    bars = b.get_minute_bars("005930", 60)
    assert [x.time.strftime("%H:%M") for x in bars] == ["09:30", "09:31"]
    first = bars[0]
    assert (first.open, first.high, first.low, first.close, first.volume) == (9950, 10000, 9900, 10000, 7)
    assert (bars[1].open, bars[1].close) == (10050, 10100)


def test_market_order_body(tmp_path, monkeypatch):
    b, fake = make(tmp_path, monkeypatch)
    assert b.buy_market("005930", 3) == 10080          # 실제 체결 평균가 사용
    url, _, headers, body = [c for c in fake.calls if c[0].endswith("/cashBuy")][0]
    assert headers["authorization"] == "Bearer TKN"
    assert body["act_no"] == "33333333303" and body["iem_cd"] == "005930" and body["orr_qty"] == 3
    assert body["nmn_pr_tp_cd"] == "05" and body["rmt_mkt_cd"] == "KRX" and body["sor_mkt_sli_yn"] == "N"


def test_warning_reason(tmp_path, monkeypatch):
    b, _ = make(tmp_path, monkeypatch)
    assert b.warning_reason("005930") == ""            # 모의서버는 시세 API 없음 → 생략
    b.cfg.mock = False
    assert b.warning_reason("005930") == "투자경고"


def test_name_matcher_prefers_longer_names():
    st = [Stock("003550", "LG", "1", False, False, False, False),
          Stock("066570", "LG전자", "1", False, False, False, False),
          Stock("069500", "KODEX 200", "1", False, False, False, False)]
    found = {s.name for s in NameMatcher(st).find("LG전자 수주에 강세, KODEX 200 상승")}
    assert found == {"LG전자"}


def test_limit_order_status_and_cancel(tmp_path, monkeypatch):
    b, fake = make(tmp_path, monkeypatch)
    oid = b.place_limit("005930", "buy", 3, 10050)
    body = [c for c in fake.calls if c[0].endswith("/cashBuy")][-1][3]
    assert body["nmn_pr_tp_cd"] == "01" and body["orr_pr"] == 10050      # 01 = 지정가
    from trader.models import PendingOrder
    from datetime import datetime
    po = PendingOrder("005930", "삼성전자", "buy", oid, 3, 10050, datetime.now(), 2)
    assert b.order_status(po) == (3, 10080.0, 0)
    assert b.cancel(po)
    cbody = [c for c in fake.calls if c[0].endswith("/cancel")][-1][3]
    assert cbody["org_mkt_orr_no"] == 123 and cbody["all_pat_dit_cd"] == "1"


def test_token_retries_when_call_limit_exceeded(tmp_path, monkeypatch):
    # 실전·가짜돈이 동시에 토큰을 받다가 '호출 건수 초과'가 나도 쉬었다가 다시 받아야 함 (12/8 실전 미시작 원인)
    import trader.broker as br
    monkeypatch.setattr(br._time, "sleep", lambda s: None)
    busy = {"n": 2}
    orig = FakeSession.post

    def post(self, url, **kw):
        if url.endswith("/oauth2/token") and busy["n"] > 0:
            busy["n"] -= 1
            self.calls.append((url, None, None, None))
            return Resp({"error_description": "API 호출 거래건수를 초과하였습니다.", "error_code": "IGW42903"}, 403)
        return orig(self, url, **kw)
    monkeypatch.setattr(FakeSession, "post", post)
    b, fake = make(tmp_path, monkeypatch, mock=False)
    assert b._token == "TKN"
    assert sum(c[0].endswith("/oauth2/token") for c in fake.calls) == 3


def test_token_retries_when_server_unreachable(tmp_path, monkeypatch):
    # 12/23: 나무 서버가 잠깐 응답이 없어서 가짜돈이 시작하자마자 죽음 → 쉬었다가 다시
    import pytest
    import requests
    import trader.broker as br
    monkeypatch.setattr(br._time, "sleep", lambda s: None)
    down = {"n": 2}
    orig = FakeSession.post

    def post(self, url, **kw):
        if url.endswith("/oauth2/token") and down["n"] > 0:
            down["n"] -= 1
            raise requests.ConnectTimeout("url?appsecretkey=SECRET")
        return orig(self, url, **kw)
    monkeypatch.setattr(FakeSession, "post", post)
    b, _ = make(tmp_path, monkeypatch, mock=False)
    assert b._token == "TKN" and down["n"] == 0
    down["n"] = 99
    with pytest.raises(RuntimeError) as e:
        b._token_now(force=True)
    assert "SECRET" not in str(e.value)      # 오류 문구에 키가 새면 안 됨
