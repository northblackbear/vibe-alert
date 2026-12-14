import os

import requests
from dotenv import load_dotenv

# 환율·날씨 조회는 이미 만들어 둔 파일의 함수를 가져다 씁니다
from exchange import get_rate
from weather import get_api_key, get_weather

# .env에 TARGET_USD_RATE가 없을 때 사용할 기준 환율 (원)
DEFAULT_TARGET_USD_RATE = 1350.0


def get_target_usd_rate():
    """.env의 TARGET_USD_RATE를 읽습니다. 없거나 숫자가 아니면 기본값을 씁니다."""
    load_dotenv()  # .env 파일 내용을 환경 변수로 불러옵니다
    value = os.getenv("TARGET_USD_RATE", "").strip()
    if not value:
        return DEFAULT_TARGET_USD_RATE

    try:
        # "1,350"처럼 쉼표를 넣어 적어도 읽을 수 있게 쉼표를 지웁니다
        return float(value.replace(",", ""))
    except ValueError:
        print(
            f"TARGET_USD_RATE 값이 숫자가 아니어서 기본값 {DEFAULT_TARGET_USD_RATE:,.0f}원을 사용합니다."
        )
        return DEFAULT_TARGET_USD_RATE


def check_exchange():
    """달러 환율을 확인하고, 알릴 내용이 있으면 문장을 돌려줍니다. 없으면 None입니다."""
    target = get_target_usd_rate()

    try:
        data = get_rate("USD", date=None)  # date=None: 가장 최신 환율
    except requests.RequestException:
        print("환율을 가져오지 못했습니다. 인터넷 연결을 확인해 주세요.")
        return None

    rate = data["rate"]
    print(f"달러 환율: {rate:,.2f}원 (기준일: {data['date']}, 알림 기준: {target:,.2f}원)")

    if rate <= target:
        # 1,350.0은 "1,350"으로, 1,350.5는 "1,350.5"로 보여 줍니다
        target_text = f"{target:,}".removesuffix(".0")
        return f"달러 환율이 {target_text}원 이하입니다. 환전하기 좋은 때입니다!"
    return None


def check_weather():
    """서울 날씨를 확인하고, 알릴 내용이 있으면 문장을 돌려줍니다. 없으면 None입니다."""
    api_key = get_api_key()
    if api_key is None:
        print("OpenWeather API 키가 없어 날씨는 확인하지 못했습니다. (.env의 OPENWEATHER_API_KEY)")
        return None

    try:
        data = get_weather(api_key)
    except requests.RequestException:
        # 오류 내용에는 API 키가 든 주소가 섞일 수 있어 그대로 출력하지 않습니다
        print("날씨를 가져오지 못했습니다. 인터넷 연결을 확인해 주세요.")
        return None
    if data is None:  # 키가 틀린 경우 (안내는 get_weather가 이미 했습니다)
        return None

    description = data["weather"][0]["description"]  # 날씨 설명 (예: 맑음)
    print(f"서울 날씨: {description}")

    if "비" in description or "눈" in description:
        return "우산을 챙기세요!"
    return None


def main():
    # 두 가지를 확인해서, 알릴 내용이 있는 것만 모읍니다
    results = [check_exchange(), check_weather()]
    alerts = [message for message in results if message]

    print("\n[알림]")
    if not alerts:
        print("- 지금은 알릴 내용이 없습니다.")
    for message in alerts:
        print(f"- {message}")


if __name__ == "__main__":
    main()
