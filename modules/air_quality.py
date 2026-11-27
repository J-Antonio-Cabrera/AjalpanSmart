
import requests

AIR_QUALITY_URL = (
    "https://air-quality-api.open-meteo.com/v1/air-quality"
)


def get_air_quality(latitude, longitude):
    """Consulta la calidad del aire mediante Open-Meteo."""

    variables = [
        "european_aqi",
        "pm2_5",
        "pm10",
        "carbon_monoxide",
        "nitrogen_dioxide",
        "sulphur_dioxide",
        "ozone"
    ]

    params = {
        "latitude": latitude,
        "longitude": longitude,
        "current": variables,
        "hourly": variables,
        "forecast_hours": 24,
        "timezone": "auto"
    }

    response = requests.get(
        AIR_QUALITY_URL,
        params=params,
        timeout=30
    )

    response.raise_for_status()

    return response.json()


def classify_aqi(value):
    """Clasifica el indice europeo de calidad del aire."""

    if value is None:
        return "Sin informacion"

    if value <= 20:
        return "Buena"
    elif value <= 40:
        return "Razonablemente buena"
    elif value <= 60:
        return "Moderada"
    elif value <= 80:
        return "Mala"
    elif value <= 100:
        return "Muy mala"
    else:
        return "Extremadamente mala"
