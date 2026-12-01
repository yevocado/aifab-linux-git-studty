# 하루 용돈 단타 자동매매

**뉴스로 종목을 고르고 → 오르락내리락하는 종목을 골라 → 떨어졌을 때 사서 → 반등하면 파는** 국내주식 단타 봇입니다.
하루 목표 금액(기본 3만 원)을 벌면 그날은 매매를 멈춥니다.

> ⚠️ **꼭 읽어주세요**
> - 이 프로그램은 수익을 보장하지 않습니다. 단타는 수수료·세금(왕복 약 0.23%) 때문에 **잃는 사람이 더 많은** 매매 방식입니다.
> - 반드시 **백테스트 → 페이퍼(`--paper`) → 모의투자 → 소액 실전** 순서로 진행하세요.
> - 실제 돈 주문은 `.env` 에서 `KIS_MOCK=false` 로 **직접 바꾸고**, 실행 시 `YES` 를 입력해야만 나갑니다.

## 동작 방식

| 단계 | 하는 일 | 파일 |
|---|---|---|
| 1. 후보 찾기 | 거래량 상위 30종목 (사람이 몰리는 종목) | `trader/screener.py` |
| 2. 뉴스 확인 | 네이버 뉴스에서 종목명 검색 → **악재(횡령·상장폐지·유상증자 등) 있으면 제외**, 이슈 많으면 가산점 | `trader/news.py` |
| 3. 출렁임 점수 | 오늘 분봉에서 변동폭 × 이동평균 교차 횟수 × (1-추세강도) → **한 방향으로만 가는 종목은 제외** | `trader/indicators.py` |
| 4. 매수 | 볼린저밴드 하단 터치 + RSI 35 미만 + **반등 시작한 봉**에서 시장가 매수 | `trader/strategy.py` |
| 5. 매도 | +1.2% 익절 / -1.0% 손절 / 상단밴드 도달 / 40분 넘게 보유 / 15:15 강제청산 | `trader/strategy.py` |
| 6. 하루 규칙 | 목표 달성 → 매매 종료, 손실 한도 → 매매 종료, 최대 2종목 동시 보유 | `trader/engine.py` |

종목은 09:05에 처음 고르고 30분마다 다시 고릅니다. 09:10 이전·14:50 이후에는 새로 사지 않고, 다음 날로 넘기는 종목은 없습니다.

## 설치

```bash
cd auto_trader
pip install requests pytest
cp .env.example .env    # 키와 계좌번호 입력
```

필요한 키
- **한국투자증권 Open API**: 계좌 개설 후 [KIS Developers](https://apiportal.koreainvestment.com)에서 App Key/Secret을 발급받습니다. 모의투자 신청도 함께 하세요.
- **네이버 검색 API** (선택): [developers.naver.com](https://developers.naver.com)에서 '검색' 애플리케이션을 만들면 됩니다. 없으면 뉴스 필터 없이 동작합니다.

## 실행

```bash
python main.py backtest                 # 가상 데이터로 동작 확인 (키 필요 없음)
python main.py backtest --detail        # 거래 내역까지 표시
python main.py backtest --csv 분봉.csv  # 실제 1분봉으로 (컬럼: time,open,high,low,close,volume)

python main.py screen                   # 오늘 고른 종목 + 뉴스 헤드라인 확인
python main.py run --paper              # 실시간 시세 + 가짜 주문 (처음 1~2주 추천)
python main.py run                      # 모의투자 계좌(KIS_MOCK=true)로 실제 주문
python main.py run --watch 005930:삼성전자,035720:카카오   # 관심종목 추가
```

8시 50분쯤 `run` 을 켜두면 장 시작을 기다렸다가 매매하고, 목표 달성·손실 한도·장 마감 중 하나가 오면 결과를 출력하고 종료합니다.
`Ctrl+C` 를 누르면 보유 종목을 모두 판 뒤 종료합니다. 기록은 `trader.log`, 상태는 `state.json` 에 남습니다(프로그램이 죽어도 다시 켜면 보유 종목을 이어서 관리합니다).

## 설정 바꾸기

자주 바꾸는 값은 `.env` 에서, 나머지는 `trader/config.py` 에서 수정합니다.

- `DAILY_PROFIT_TARGET` 하루 목표 (기본 30,000원)
- `DAILY_MAX_LOSS` 하루 최대 손실 (기본 20,000원) — **목표보다 작게** 두는 게 좋습니다
- `BUDGET_PER_TRADE` 한 종목에 넣는 돈 (기본 100만 원). 100만 원 × 1.2% ≈ 1.2만 원이 한 번 익절 금액입니다
- `TAKE_PROFIT_PCT` / `STOP_LOSS_PCT` 익절·손절 %
- `sell_tax_pct` 증권거래세는 연도·시장마다 바뀌니 직접 확인해서 맞추세요

## 알아둘 한계

- 시장가 주문이라 체결가가 화면 가격과 조금 다를 수 있습니다(슬리피지). 체결가는 주문 직후 현재가로 근사합니다.
- 두 종목을 동시에 들고 있다 같이 떨어지면 일일 손실 한도를 조금 넘을 수 있습니다.
- 거래량 순위 API는 모의투자 서버에서 안 될 수 있습니다. 그럴 땐 `--watch` 로 종목을 직접 넣어주세요.
- 가상 데이터 백테스트는 "프로그램이 제대로 돈다"는 확인일 뿐, 실제 수익률과 무관합니다.

## 테스트

```bash
python -m pytest -q tests
```
