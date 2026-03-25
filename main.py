from fastapi import FastAPI
from weather import get_weather, get_emoji

app = FastAPI()

@app.get("/weather/{city}")
def weather(city: str):
    w     = get_weather(city)
    emoji = get_emoji(w["desc"])
    w["emoji"] = emoji
    return w