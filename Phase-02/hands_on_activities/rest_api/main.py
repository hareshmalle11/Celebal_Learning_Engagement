from pathlib import Path

import pandas as pd
import requests


API_URL = "https://api.open-meteo.com/v1/forecast"
API_PARAMETERS = {
    "latitude": 17.385,
    "longitude": 78.487,
    "hourly": [
        "temperature_2m",
        "relative_humidity_2m",
        "precipitation",
        "wind_speed_10m",
        "cloud_cover",
    ],
    "forecast_days": 1,
    "timezone": "Asia/Kolkata",
}
OUTPUT_FILE = Path(__file__).parent / "weather.csv"


def main():
    # Request one day of hourly weather data for Hyderabad.
    response = requests.get(API_URL, params=API_PARAMETERS, timeout=30)
    response.raise_for_status()
    hourly_weather = response.json()["hourly"]

    # Convert the API's hourly weather fields into a Pandas table.
    weather_table = pd.DataFrame(hourly_weather)
    weather_table.insert(0, "city", "Hyderabad")

    # Save the table to a CSV file so it can be reused later.
    weather_table.to_csv(OUTPUT_FILE, index=False)
    print(f"Saved {len(weather_table)} hourly weather records to {OUTPUT_FILE}")

    # Read the CSV back and show its fields and first few weather records.
    saved_weather = pd.read_csv(OUTPUT_FILE)
    print("\nCSV fields:")
    print(", ".join(saved_weather.columns))
    print("\nFirst five hourly readings:")
    print(saved_weather.head().to_string(index=False))


if __name__ == "__main__":
    main()