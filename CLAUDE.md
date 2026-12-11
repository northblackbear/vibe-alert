# CLAUDE.md

이 파일은 이 저장소에서 작업하는 Claude Code(claude.ai/code)를 위한 안내입니다.

## 작업 규칙

- 사용자는 코딩 초보자입니다. 설명은 쉬운 한국어로 하세요.
- 코드에는 한국어 주석을 다세요.
- 파이썬 실행은 `uv run`, 패키지 설치는 `uv add`를 사용하세요.
- API 키 같은 비밀 정보는 절대 코드에 쓰지 말고, `.env` 파일에서 읽어 오세요(`python-dotenv`의 `load_dotenv()` 사용).
- `.env` 파일의 내용은 읽거나 출력하지 마세요. 키는 사용자가 직접 넣습니다.
- 커밋 메시지는 한국어로 쓰세요.

## 프로젝트

`alert`는 uv로 관리하는 Python 앱입니다(`uv init --no-package`로 만든, 패키지가 아닌 구조). 공개 REST API를 `requests`로 호출해 정보를 출력하는 스크립트들이 있으며, 각 파일은 따로 실행하는 독립 스크립트입니다(서로 import하지 않음).

| 파일 | 하는 일 | API | 키 |
|---|---|---|---|
| [exchange.py](exchange.py) | 원화 환율(USD·EUR·100 JPY) 조회 | Frankfurter `https://api.frankfurter.dev/v2/rate/{통화}/KRW` | 불필요 |
| [holidays.py](holidays.py) | 2026년 한국 공휴일 목록 | Nager.Date `https://date.nager.at/api/v3/PublicHolidays/2026/KR` | 불필요 |
| [weather.py](weather.py) | 서울(시청 좌표) 현재 날씨 | OpenWeather `https://api.openweathermap.org/data/2.5/weather` | `OPENWEATHER_API_KEY` |
| [main.py](main.py) | 아직 인사말만 출력하는 뼈대 | - | - |

- 날짜·연도가 코드에 고정되어 있습니다: `exchange.py`의 `TARGET_DATE`, `holidays.py`의 URL 속 `2026`.
- 새 스크립트도 기존 패턴을 따르세요: 모든 요청에 `timeout=10`, 실패는 `raise_for_status()`로 처리, 키가 없거나 틀리면(401) 사용자에게 한국어로 안내.
- 필요한 환경 변수는 [.env.example](.env.example)에 키 값 없이 적어 둡니다. 새 키를 쓰게 되면 이 파일도 함께 고치세요.
- Python 버전은 `.python-version`에서 3.13으로 고정되어 있고, [pyproject.toml](pyproject.toml)의 `requires-python`은 `">=3.13"`입니다. 두 설정을 항상 맞춰 두세요. `requires-python` 범위를 벗어난 버전은 `uv python pin`이 거부합니다.
- 런타임 의존성: `requests`(HTTP 요청), `python-dotenv`(`.env` 파일에서 설정 읽기). 비밀값은 `.env`에 두고, 이 파일은 절대 커밋하지 마세요.
- 테스트, 린터, 포매터는 아직 설정되어 있지 않습니다.

## 명령어

모든 작업에 uv를 사용하세요. pip를 쓰거나 `.venv`를 직접 활성화하지 마세요.

```sh
uv run main.py          # 앱 실행
uv run exchange.py      # 환율 조회
uv run holidays.py      # 공휴일 조회
uv run weather.py       # 날씨 조회 (.env에 OPENWEATHER_API_KEY 필요)
uv add <pkg>            # 의존성 추가 (pyproject.toml과 uv.lock 갱신)
uv add --dev <pkg>      # 개발용 의존성 추가
uv sync                 # uv.lock 기준으로 .venv 다시 만들기
```

## Git / GitHub

- 원격 저장소: GitHub 비공개 저장소 `northblackbear/alert` (`origin`), 기본 브랜치는 `master`입니다.
- 커밋 전에 `.env`가 커밋 대상에 없는지 확인하세요(`.gitignore`에 들어 있음).
