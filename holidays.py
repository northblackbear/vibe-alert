import requests

# 2026년 한국 공휴일을 알려 주는 무료 API 주소
URL = "https://date.nager.at/api/v3/PublicHolidays/2026/KR"


def main():
    # API에 요청을 보내고, 10초 안에 응답이 없으면 포기합니다
    response = requests.get(URL, timeout=10)
    # 요청이 실패했으면(예: 404, 500) 여기서 오류를 냅니다
    response.raise_for_status()

    # 서버에서 응답한 JSON 문자열을 그대로 출력합니다
    print(response.text)

    # 응답(JSON)을 파이썬 리스트로 바꿉니다
    holidays = response.json()

    # 공휴일마다 날짜와 한국어 이름(localName)을 출력합니다
    for holiday in holidays:
        print(holiday["date"], holiday["localName"])


if __name__ == "__main__":
    main()
