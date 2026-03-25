import json  
import requests
from datetime import datetime


def get_weather(city: str) -> dict:
    url      = f"https://wttr.in/{city}?format=j1&lang=ko"
    response = requests.get(url, timeout=30)
    response.raise_for_status()

    data    = response.json()
    current = data["current_condition"][0]
    area    = data["nearest_area"][0]

    return {
        "city"      : area["areaName"][0]["value"],
        "country"   : area["country"][0]["value"],
        "temp_c"    : int(current["temp_C"]),
        "feels_like": int(current["FeelsLikeC"]),
        "humidity"  : int(current["humidity"]),
        "desc"      : current["lang_ko"][0]["value"],
        "wind_kmph" : int(current["windspeedKmph"]),
        "updated_at": datetime.now().strftime("%Y-%m-%d %H:%M"),
    }


def get_emoji(desc: str) -> str:
    if any(k in desc for k in ["맑", "화창"]):   return "☀️"
    if any(k in desc for k in ["구름", "흐림"]):  return "☁️"
    if any(k in desc for k in ["비", "소나기"]): return "🌧️"
    if "눈" in desc: return "❄️"
    return "🌤️"


if __name__ == "__main__":
    city  = input("도시명 입력 (영어): ")
    w     = get_weather(city)
    emoji = get_emoji(w["desc"])

    print(f"\n{emoji} {w['city']}, {w['country']}")
    print(f"  기온     : {w['temp_c']}°C (체감 {w['feels_like']}°C)")
    print(f"  날씨     : {w['desc']}")
    print(f"  습도     : {w['humidity']}%")
    print(f"  바람     : {w['wind_kmph']} km/h")
    print(f"  업데이트 : {w['updated_at']}")

    with open("result.json", "w", encoding="utf-8") as f:
        json.dump(w, f, ensure_ascii=False, indent=2)  

# `open()` — 파일 열기. `"w"` 는 쓰기 모드
#  `with` — 파일 다 쓰면 자동으로 닫아줌
#  `json.dump()` — 딕셔너리를 JSON 파일로 저장
#  `ensure_ascii=False` — 한글 깨지지 않게
#  `indent=2` — 보기 좋게 들여쓰기

    print("result.json 저장 완료!")

