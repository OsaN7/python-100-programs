import json
import urllib.request

lat = input("Latitude (e.g. 51.5): ")
lon = input("Longitude (e.g. -0.12): ")
url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current_weather=true"
with urllib.request.urlopen(url, timeout=10) as response:
    weather = json.load(response)["current_weather"]
print(f"Temperature: {weather['temperature']}°C, wind: {weather['windspeed']} km/h")
