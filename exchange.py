import requests

# Frankfurter 환율 API(v2) 주소. 키 없이 무료로 쓸 수 있습니다
BASE_URL = "https://api.frankfurter.dev/v2/rate"

# 알고 싶은 기준 날짜 (YYYY-MM-DD 형식)
TARGET_DATE = "2026-12-11"

# 가져올 통화와, 몇 단위 기준으로 보여 줄지 정합니다
# 엔화는 우리나라에서 보통 100엔 기준으로 말하므로 100으로 둡니다
CURRENCIES = [
    ("USD", "미국 달러", 1),
    ("EUR", "유로", 1),
    ("JPY", "일본 엔", 100),
]


def get_rate(currency, date=TARGET_DATE):
    """통화 1단위가 몇 원(KRW)인지 API에서 가져옵니다. date=None이면 최신 환율을 받습니다."""
    url = f"{BASE_URL}/{currency}/KRW"
    # 날짜를 지정해서 요청하고, 10초 안에 응답이 없으면 포기합니다
    # (값이 None인 항목은 requests가 주소에 붙이지 않습니다)
    response = requests.get(url, params={"date": date}, timeout=10)
    # 요청이 실패했으면(예: 404, 500) 여기서 오류를 냅니다
    response.raise_for_status()
    # 응답 예: {"date": "2026-12-11", "base": "USD", "quote": "KRW", "rate": 1380.5}
    return response.json()


def main():
    print(f"요청한 기준 날짜: {TARGET_DATE}\n")

    for currency, name, unit in CURRENCIES:
        data = get_rate(currency)
        # 1단위 환율에 단위(엔화는 100)를 곱해서 원화 금액을 구합니다
        won = data["rate"] * unit

        # 그날 환율이 아직 없으면 API가 가장 최근 날짜 환율을 대신 줍니다
        # 그래서 실제로 받은 날짜(data["date"])를 함께 보여 줍니다
        note = ""
        if data["date"] != TARGET_DATE:
            note = f"  ※ {TARGET_DATE} 환율이 아직 없어 {data['date']} 기준입니다"

        print(f"{name} {unit:,} {currency} = {won:,.2f}원  (기준일: {data['date']}){note}")


if __name__ == "__main__":
    main()
