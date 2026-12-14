# alert

달러 환율과 서울 날씨를 확인해서 알려 주는 작은 파이썬 프로그램입니다.
공개 REST API를 `requests`로 호출하는 방법을 연습하는 스크립트들도 함께 들어 있습니다.

## 알림 기능

`main.py`를 실행하면 최신 달러 환율과 서울의 현재 날씨를 확인하고 `[알림]`을 보여 줍니다.

| 조건 | 알림 |
|---|---|
| 달러 환율이 기준 환율 이하 | 달러 환율이 ○원 이하입니다. 환전하기 좋은 때입니다! |
| 날씨 설명에 "비"나 "눈"이 있음 | 우산을 챙기세요! |

실행 예시:

```text
달러 환율: 1,324.71원 (기준일: 2026-12-14, 알림 기준: 1,350.00원)
서울 날씨: 튼구름

[알림]
- 달러 환율이 1,350원 이하입니다. 환전하기 좋은 때입니다!
```

## 시작하기

### 필요한 것

- [uv](https://docs.astral.sh/uv/) (파이썬과 패키지를 관리하는 도구)
- Python 3.13 이상
- [OpenWeather API 키](https://home.openweathermap.org/api_keys) (날씨를 확인할 때 필요)

### 설치

```sh
git clone https://github.com/northblackbear/vibe-alert.git
cd vibe-alert
uv sync
```

### 설정

`.env.example`을 복사해 `.env` 파일을 만듭니다.

```sh
cp .env.example .env
```

`.env` 파일에 값을 넣습니다.

| 이름 | 설명 | 비워 두면 |
|---|---|---|
| `OPENWEATHER_API_KEY` | OpenWeather에서 발급받은 API 키 | 날씨 확인을 건너뜁니다 |
| `TARGET_USD_RATE` | 환율 알림 기준 (원) | 1350 |

> `.env` 파일에는 비밀 정보가 들어가므로 git에 올리지 마세요. (`.gitignore`에 등록되어 있습니다.)

### 실행

```sh
uv run main.py
```

## 스크립트 목록

| 파일 | 하는 일 | 사용하는 API | API 키 |
|---|---|---|---|
| `main.py` | 환율·날씨 알림 | Frankfurter, OpenWeather | OpenWeather |
| `exchange.py` | 원화 환율 조회 (1 USD, 1 EUR, 100 JPY) | [Frankfurter](https://frankfurter.dev/) | 불필요 |
| `holidays.py` | 2026년 한국 공휴일 조회 (응답 원문과 목록 출력) | [Nager.Date](https://date.nager.at/) | 불필요 |
| `weather.py` | 서울의 현재 날씨·기온·습도 조회 | [OpenWeather](https://openweathermap.org/current) | 필요 |
| `mini_webserver.py` | 내 컴퓨터에서만 접속되는 작은 웹 서버 (127.0.0.1:8000) | - | - |
| `mini_webclient.py` | 소켓으로 위 서버에 GET 요청을 보내고 응답 출력 | - | - |

각 파일은 `uv run 파일이름`으로 실행합니다.

### 미니 웹 서버와 클라이언트

터미널 두 개를 열고 차례로 실행합니다.

```sh
# 터미널 1: 서버 실행 (Ctrl+C로 종료)
uv run mini_webserver.py

# 터미널 2: 서버에 요청 보내기
uv run mini_webclient.py
```

## 알아 둘 점

- `exchange.py`의 조회 날짜(`TARGET_DATE`)와 `holidays.py`의 연도(2026)는 코드에 고정되어 있습니다. `main.py`는 항상 최신 환율을 사용합니다.
- 우산 알림은 날씨 설명의 글자로 판단하므로, "비"나 "눈"이라는 글자가 없는 날씨(예: 소나기, 뇌우)에는 나오지 않을 수 있습니다.
