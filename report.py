import requests
import json
from weather import get_weather, get_emoji

cities = ["Seoul", "Incheon", "Busan", "Jeju"]

results = []
for city in cities:
    w = get_weather(city)
    w["emoji"] = get_emoji(w["desc"])
    results.append(w)
    print(f"{w['emoji']} {w['city']} {w['temp_c']}°C 완료")

with open("cities.json", "w", encoding="utf-8") as f:
    json.dump(results, f, ensure_ascii=False, indent=2)

print("\ncities.json 저장 완료!")


# HTML 리포트 생성
html = f"""<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="UTF-8">
<title>날씨 리포트</title>
<style>
  body {{ font-family: sans-serif; background: #f8f7f4; padding: 40px 20px; }}
  h1 {{ text-align: center; margin-bottom: 30px; }}
  .grid {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 16px; max-width: 900px; margin: 0 auto; }}
  .card {{ background: white; border-radius: 12px; padding: 24px; text-align: center; box-shadow: 0 2px 12px rgba(0,0,0,.08); }}
  .emoji {{ font-size: 2.5rem; }}
  .city {{ font-size: .8rem; color: #999; margin: 8px 0 4px; }}
  .temp {{ font-size: 2rem; font-weight: 700; }}
  .desc {{ font-size: .85rem; color: #4361ee; margin: 4px 0 16px; }}
  .stat {{ display: flex; justify-content: space-between; font-size: .8rem; color: #666; padding: 4px 0; border-top: 1px solid #eee; }}
</style>
</head>
<body>
<h1>🌍 도시별 날씨 리포트</h1>
<div class="grid">
"""

for w in results:
    html += f"""
  <div class="card">
    <div class="emoji">{w['emoji']}</div>
    <div class="city">{w['city']}, {w['country']}</div>
    <div class="temp">{w['temp_c']}°C</div>
    <div class="desc">{w['desc']}</div>
    <div class="stat"><span>💧 습도</span><span>{w['humidity']}%</span></div>
    <div class="stat"><span>💨 바람</span><span>{w['wind_kmph']} km/h</span></div>
    <div class="stat"><span>🌡️ 체감</span><span>{w['feels_like']}°C</span></div>
  </div>"""

html += """
</div>
</body>
</html>"""

with open("weather_report.html", "w", encoding="utf-8") as f:
    f.write(html)

print("weather_report.html 생성 완료!")