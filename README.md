# 🌤 python_weather

Python으로 날씨 API를 호출하고, FastAPI 서버와 MySQL DB까지 연결한 프로젝트입니다.  
Java 개발자가 Python을 처음 시작하면서 만든 첫 번째 프로젝트입니다.

---

## 구현 내용

| 단계 | 내용 |
|---|---|
| 01 | wttr.in API 호출 → 터미널 출력 |
| 02 | 결과를 result.json 파일로 저장 |
| 03 | FastAPI 서버 → 브라우저에서 조회 |
| 04 | 여러 도시 날씨 HTML 리포트 자동 생성 |
| 05 | pymysql로 MySQL DB에 저장 |

---

## 파일 구조

```
python_weather/
├── weather.py          # 날씨 API 호출 함수
├── main.py             # FastAPI 서버
├── report.py           # 여러 도시 조회 + HTML 리포트 생성
├── db.py               # MySQL 저장
├── cities.json         # 도시별 날씨 결과
├── result.json         # 단일 도시 결과
└── weather_report.html # 자동 생성된 HTML 리포트
```

---

## 실행 방법

```bash
# 라이브러리 설치
pip install requests fastapi uvicorn pymysql

# 날씨 조회
python weather.py

# FastAPI 서버 실행
uvicorn main:app --reload

# 여러 도시 리포트 생성
python report.py

# MySQL 저장
python db.py
```

---

## API

```
GET http://127.0.0.1:8000/weather/{city}
GET http://127.0.0.1:8000/docs  ← Swagger 문서
```

---

## 사용 기술

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=flat-square&logo=fastapi&logoColor=white)
![MySQL](https://img.shields.io/badge/MySQL-4479A1?style=flat-square&logo=mysql&logoColor=white)

---

## 관련 포스팅

- [Python #01 · 외부 API 호출](https://jiddon2.tistory.com)
- [Python #02 · 파일 저장 + FastAPI + MySQL](https://jiddon2.tistory.com)
