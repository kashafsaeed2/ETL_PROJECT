import requests
import json
import time

url = "https://air-quality-api.open-meteo.com/v1/air-quality"

params = {
    "latitude": 31.5204,
    "longitude": 74.3587,
    "hourly": [
        "pm10",
        "pm2_5",
        "carbon_monoxide",
        "nitrogen_dioxide",
        "sulphur_dioxide",
        "ozone"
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
            with open("air_quality_raw.json", "w") as file:
                json.dump(response.json(), file, indent=4)
            print("Air quality data saved in air_quality_raw.json")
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