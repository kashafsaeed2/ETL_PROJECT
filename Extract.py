
import requests
import json
import time

url = "https://api.open-meteo.com/v1/forecast"

params = {
    "latitude": 31.5204,
    "longitude": 74.3587,
    "hourly": [
        "temperature_2m",
        "relative_humidity_2m",
        "precipitation",
        "wind_speed_10m"
    ],
    "past_days": 7,
    "forecast_days": 1,
    "timezone": "Asia/Karachi"
}

# 3 dafa koshish karo
for attempt in range(1, 4):
    try:
        response = requests.get(url, params=params, timeout=20)
    except requests.RequestException as error:
        print("Connection error:", error)
    else:
        if response.status_code == 200:
            with open("weather_raw.json", "w") as file:
                json.dump(response.json(), file, indent=4)
            print("Weather data saved in weather_raw.json")
            break

        print("Error:", response.status_code)

        # 429 aur 500+ ke ilawa retry ka faida nahi
        if response.status_code != 429 and response.status_code < 500:
            raise SystemExit("Request ghalat hai, parameters check karo.")

    if attempt < 3:
        print("Dobara koshish ho rahi hai...")
        time.sleep(5 * attempt)
else:
    raise SystemExit("3 koshishon ke baad bhi data nahi mila.")