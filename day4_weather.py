import httpx
from pydantic import BaseModel


class Current(BaseModel):
    time: str
    temperature_2m: float
    wind_speed_10m: float


class Weather(BaseModel):
    latitude: float
    longitude: float
    current: Current


url = "https://api.open-meteo.com/v1/forecast"
params = {
    "latitude": 33.69,
    "longitude": 73.04,
    "current": "temperature_2m,wind_speed_10m",
}

response = httpx.get(url, params=params)       # send the request
print("Status code:", response.status_code)    # 200 means success

data = response.json()                         # JSON text -> Python dictionary
print("Raw JSON:", data)

weather = Weather.model_validate(data)         # check the data with Pydantic
print(f"Lahore now: {weather.current.temperature_2m} C, wind {weather.current.wind_speed_10m} km/h")
print("Status code:", response.status_code)