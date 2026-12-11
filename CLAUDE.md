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

`alert`는 uv로 관리하는 Python 앱입니다(`uv init --no-package`로 만든, 패키지가 아닌 구조). 아직 뼈대만 있는 단계로, [main.py](main.py)가 유일한 소스 파일이며 인사말만 출력합니다.

- Python 버전은 `.python-version`에서 3.13으로 고정되어 있고, [pyproject.toml](pyproject.toml)의 `requires-python`은 `">=3.13"`입니다. 두 설정을 항상 맞춰 두세요. `requires-python` 범위를 벗어난 버전은 `uv python pin`이 거부합니다.
- 런타임 의존성: `requests`(HTTP 요청), `python-dotenv`(`.env` 파일에서 설정 읽기). 비밀값은 `.env`에 두고, 이 파일은 절대 커밋하지 마세요.
- 테스트, 린터, 포매터는 아직 설정되어 있지 않습니다.

## 명령어

모든 작업에 uv를 사용하세요. pip를 쓰거나 `.venv`를 직접 활성화하지 마세요.

```sh
uv run main.py          # 앱 실행
uv add <pkg>            # 의존성 추가 (pyproject.toml과 uv.lock 갱신)
uv add --dev <pkg>      # 개발용 의존성 추가
uv sync                 # uv.lock 기준으로 .venv 다시 만들기
```
