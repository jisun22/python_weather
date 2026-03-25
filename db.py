import pymysql
import json

# DB 연결
conn = pymysql.connect(
    host="localhost",
    user="root",
    password="1234",
    database="weather_db",
    charset="utf8mb4"
)

cursor = conn.cursor()

# cities.json 읽어서 저장
with open("cities.json", "r", encoding="utf-8") as f:
    cities = json.load(f)

for w in cities:
    sql = """
        INSERT INTO weather_log
        (city, country, temp_c, feels_like, humidity, desc_text, wind_kmph, updated_at)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
    """
    cursor.execute(sql, (
        w["city"], w["country"], w["temp_c"], w["feels_like"],
        w["humidity"], w["desc"], w["wind_kmph"], w["updated_at"]
    ))
    print(f"저장 완료: {w['city']}")

conn.commit()
cursor.close()
conn.close()

print("\nDB 저장 완료!")