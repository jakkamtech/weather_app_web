from fastapi import FastAPI, HTTPException
import httpx

app = FastAPI()

# Replace with your preferred free weather API
WEATHER_API_URL = "https://api.open-meteo.com/v1/forecast"

@app.get("/current-weather")
async def get_current_weather(latitude: float, longitude: float):
    params = {
        "latitude": latitude,
        "longitude": longitude,
        "current_weather": True
    }
    async with httpx.AsyncClient() as client:
        response = await client.get(WEATHER_API_URL, params=params)
        if response.status_code != 200:
            raise HTTPException(status_code=502, detail="Weather service error")
        return response.json().get("current_weather", {})

@app.get("/forecast")
async def get_forecast(latitude: float, longitude: float):
    params = {
        "latitude": latitude,
        "longitude": longitude,
        "hourly": "temperature_2m"
    }
    async with httpx.AsyncClient() as client:
        response = await client.get(WEATHER_API_URL, params=params)
        if response.status_code != 200:
            raise HTTPException(status_code=502, detail="Weather service error")
        return response.json().get("hourly", {})
