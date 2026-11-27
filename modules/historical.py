
import requests

HISTORICAL_URL = "https://archive-api.open-meteo.com/v1/archive"


def get_historical_weather(latitude, longitude, start_date, end_date):

    params = {
        "latitude": latitude,
        "longitude": longitude,
        "start_date": start_date,
        "end_date": end_date,
        "daily": [
            "temperature_2m_max",
            "temperature_2m_min",
            "precipitation_sum",
            "weather_code"
        ],
        "timezone": "auto"
    }

    response = requests.get(
        HISTORICAL_URL,
        params=params,
        timeout=30
    )

    response.raise_for_status()

    return response.json()
