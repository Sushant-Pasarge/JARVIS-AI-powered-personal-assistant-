 


# features/weather.py
import requests
import re
from config.settings import OPENWEATHER_API_KEY

def extract_city(command):
    patterns = [
        r"weather (in|at|for)\s+([a-zA-Z\s]+)",
        r"in\s+([a-zA-Z\s]+)\s+weather",
        r"weather.*\b([a-zA-Z\s]+)$",
        r"forecast for\s+([a-zA-Z\s]+)",
        r"update\s+([a-zA-Z\s]+)"
    ]
    for pattern in patterns:
        match = re.search(pattern, command.lower())
        if match:
            city = match.group(2).strip() if len(match.groups()) > 1 else match.group(1).strip()
            # print(f"[DEBUG] Extracted city: {city}")  # ✅ Debug
            return city
    return "Delhi"

def get_weather(command):
    city = extract_city(command)
    print(f"[DEBUG] Final city used: {city}")  # ✅ Confirm city being used

    try:
        url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={OPENWEATHER_API_KEY}&units=metric"
        res = requests.get(url).json()
        if res.get("cod") != 200:
            return f"Failed to fetch weather. Reason: {res.get('message')}"
        temp = res['main']['temp']
        description = res['weather'][0]['description']
        return f"The weather in {city.title()} is {description} with a temperature of {temp}°C."
    except Exception as e:
        return "Sorry, I couldn't fetch the weather information."
