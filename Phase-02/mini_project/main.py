

import requests
import pandas as pd

import sqlite3

import logging
import os

# Create logs directory if it doesn't exist
os.makedirs("logs", exist_ok=True)

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    handlers=[
        logging.FileHandler("logs/ingestion.log"),
        logging.StreamHandler()
    ]
)

logging.info("========== PIPELINE EXECUTION STARTED ==========")




#  Configure the API


API_URL = "https://api.open-meteo.com/v1/forecast"

params = {
    "latitude": 17.385,
    "longitude": 78.487,
    "hourly": [
        "temperature_2m",
        "relative_humidity_2m",
        "precipitation",
        "wind_speed_10m",
        "cloud_cover"
    ],
    "forecast_days": 1,
    "timezone": "Asia/Kolkata"
}





# Make your first API request and exception handling

try:
    logging.info("Starting API data extraction")

    response = requests.get(
        API_URL,
        params=params,
        timeout=30
    )

    response.raise_for_status()

    data = response.json()

    logging.info("Successfully fetched API data")

except requests.exceptions.Timeout:
    logging.exception("API request timed out")
    raise

except requests.exceptions.HTTPError:
    logging.exception("API returned an HTTP error")
    raise

except requests.exceptions.RequestException:
    logging.exception("API connection failed")
    raise

except ValueError:
    logging.exception("Invalid JSON response")
    raise

# print(data)(check the data structure in the console)
# Extract hourly weather information

hourly_data = data["hourly"]

# Convert JSON data into Pandas DataFrame

df = pd.DataFrame(hourly_data)

#print(df)








# -------------------------------
# DATA CLEANING AND TRANSFORMATION
# -------------------------------

try:
    logging.info("Starting data transformation")

    # 1. Convert time column into datetime
    df["time"] = pd.to_datetime(df["time"], errors="coerce")

    # 2. Remove rows with invalid timestamps
    df = df.dropna(subset=["time"])

    # 3. Remove duplicate timestamps
    df = df.drop_duplicates(subset=["time"])

    # 4. Handle missing weather values
    weather_columns = [
        "temperature_2m",
        "relative_humidity_2m",
        "precipitation",
        "wind_speed_10m",
        "cloud_cover"
    ]

    df[weather_columns] = df[weather_columns].apply(
        pd.to_numeric,
        errors="coerce"
    )

    # Remove rows where all weather measurements are missing
    df = df.dropna(subset=weather_columns, how="all")

    # 5. Validate weather values
    df = df[
        df["relative_humidity_2m"].between(0, 100)
        & df["cloud_cover"].between(0, 100)
        & (df["precipitation"] >= 0)
        & (df["wind_speed_10m"] >= 0)
    ]

    # 6. Add city information
    df["city"] = "Hyderabad"

    # 7. Add ingestion timestamp
    df["ingested_at"] = pd.Timestamp.now(tz="UTC")

    # 8. Reset index
    df = df.reset_index(drop=True)

    logging.info(
        "Transformation completed. Records: %d",
        len(df)
    )

except Exception:
    logging.exception("Data transformation failed")
    raise























# -------------------------------
# DATABASE LOADING
# -------------------------------

DB_NAME = "data/weather.db"

try:
    os.makedirs("data", exist_ok=True)

    # Connect to SQLite database
    connection = sqlite3.connect(DB_NAME)
    cursor = connection.cursor()

    # Create table if it doesn't exist
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS weather_records (

            city TEXT,

            time TEXT,

            temperature_2m REAL,

            relative_humidity_2m REAL,

            precipitation REAL,

            wind_speed_10m REAL,

            cloud_cover REAL,

            ingested_at TEXT,

            PRIMARY KEY (city, time)
        )
    """)

    # Prepare records for insertion
    records = df.to_dict(orient="records")

    # Insert records into database
    query = """
        INSERT INTO weather_records (
            city,
            time,
            temperature_2m,
            relative_humidity_2m,
            precipitation,
            wind_speed_10m,
            cloud_cover,
            ingested_at
        )
        VALUES (
            :city,
            :time,
            :temperature_2m,
            :relative_humidity_2m,
            :precipitation,
            :wind_speed_10m,
            :cloud_cover,
            :ingested_at
        )
        ON CONFLICT(city, time)
        DO UPDATE SET
            temperature_2m = excluded.temperature_2m,
            relative_humidity_2m = excluded.relative_humidity_2m,
            precipitation = excluded.precipitation,
            wind_speed_10m = excluded.wind_speed_10m,
            cloud_cover = excluded.cloud_cover,
            ingested_at = excluded.ingested_at
    """

    # Convert Pandas values into SQLite-compatible values
    for record in records:
        for key, value in record.items():
            if pd.isna(value):
                record[key] = None
            elif key in ["time", "ingested_at"]:
                record[key] = str(value)

    cursor.executemany(query, records)
    connection.commit()

    logging.info(
        "Successfully loaded %d records into SQLite",
        len(records)
    )

except Exception:
    if "connection" in locals():
        connection.rollback()
    logging.exception("Database loading failed")
    raise

finally:
    if "connection" in locals():
        connection.close()
        logging.info("Database connection closed")

logging.info("========== PIPELINE EXECUTION SUCCESSFUL ==========")
