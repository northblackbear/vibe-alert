import os

import requests
from dotenv import load_dotenv

# OpenWeather 현재 날씨 API 주소
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"

# 서울시청 좌표. 문서에서 도시 이름 검색(q=Seoul)은 더 이상 권장하지 않고,
# 위도/경도로 요청하는 방식이 가장 정확하다고 안내합니다
SEOUL_LAT = 37.5665
SEOUL_LON = 126.9780


def get_api_key():
    """.env 파일에서 OPENWEATHER_API_KEY를 읽어 옵니다. 없으면 None을 돌려줍니다."""
    load_dotenv()  # .env 파일 내용을 환경 변수로 불러옵니다
    key = os.getenv("OPENWEATHER_API_KEY", "").strip()
    return key or None  # 빈 값("OPENWEATHER_API_KEY=")이면 None


def get_weather(api_key):
    """서울의 현재 날씨를 API에서 가져옵니다."""
    params = {
        "lat": SEOUL_LAT,
        "lon": SEOUL_LON,
        "appid": api_key,
        "units": "metric",  # 온도를 섭씨(°C)로 받습니다
        "lang": "kr",  # 날씨 설명을 한국어로 받습니다 (문서상 한국어 코드는 'kr')
    }
    # 10초 안에 응답이 없으면 포기합니다
    response = requests.get(BASE_URL, params=params, timeout=10)

    # 401은 API 키가 틀렸거나 아직 활성화되지 않았다는 뜻입니다
    if response.status_code == 401:
        print("API 키가 올바르지 않습니다. .env의 OPENWEATHER_API_KEY 값을 확인해 주세요.")
        print("(키를 막 발급받았다면 활성화까지 시간이 조금 걸릴 수 있습니다.)")
        return None

    # 그 밖의 실패(예: 404, 500)는 여기서 오류를 냅니다
    response.raise_for_status()
    return response.json()


def main():
    api_key = get_api_key()
    if api_key is None:
        print("OpenWeather API 키가 없습니다.")
        print("1. https://home.openweathermap.org/api_keys 에서 키를 발급받으세요.")
        print("2. .env 파일에 아래처럼 키를 넣어 주세요.")
        print("   OPENWEATHER_API_KEY=발급받은_키")
        return

    data = get_weather(api_key)
    if data is None:
        return

    # 응답에서 필요한 값만 꺼냅니다
    description = data["weather"][0]["description"]  # 날씨 설명 (예: 맑음)
    temp = data["main"]["temp"]  # 기온
    feels_like = data["main"]["feels_like"]  # 체감 온도
    humidity = data["main"]["humidity"]  # 습도 (%)

    print("서울의 현재 날씨")
    print(f"- 날씨: {description}")
    print(f"- 기온: {temp:.1f}°C")
    print(f"- 체감 온도: {feels_like:.1f}°C")
    print(f"- 습도: {humidity}%")


if __name__ == "__main__":
    main()
