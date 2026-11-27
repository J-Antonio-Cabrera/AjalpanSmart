
import requests
import unicodedata
import json

GEOCODING_URL = (
    "https://geocoding-api.open-meteo.com/v1/search"
)

WEATHER_URL = (
    "https://api.open-meteo.com/v1/forecast"
)


def normalize_text(value):
    """Normaliza texto para comparar nombres."""

    value = str(value or "").casefold()

    return "".join(
        character
        for character in unicodedata.normalize("NFD", value)
        if unicodedata.category(character) != "Mn"
    )


def get_location():
    """Busca Ajalpan en Puebla, Mexico."""

    params = {
        "name": "Ajalpan, Puebla",
        "count": 10,
        "language": "es",
        "countryCode": "MX",
        "format": "json"
    }

    response = requests.get(
        GEOCODING_URL,
        params=params,
        timeout=30
    )

    response.raise_for_status()

    try:
        data = response.json()
    except (requests.exceptions.JSONDecodeError, json.JSONDecodeError):
        raise ValueError(
            "Open-Meteo no devolvió información válida "
            "al buscar la ubicación de Ajalpan."
        )

    results = data.get("results", [])

    if not results:

        params["name"] = "Ajalpan"

        response = requests.get(
            GEOCODING_URL,
            params=params,
            timeout=30
        )

        response.raise_for_status()

        try:
            data = response.json()
        except (requests.exceptions.JSONDecodeError, json.JSONDecodeError):
            raise ValueError(
                "No se recibió una respuesta válida "
                "al realizar la segunda búsqueda."
            )

        results = data.get("results", [])

    for place in results:

        country = place.get("country_code", "")
        state = normalize_text(place.get("admin1", ""))

        if country == "MX" and "puebla" in state:
            return place

    candidates = [
        {
            "nombre": place.get("name"),
            "estado": place.get("admin1"),
            "pais": place.get("country"),
            "latitud": place.get("latitude"),
            "longitud": place.get("longitude")
        }
        for place in results
    ]

    raise ValueError(
        "No se pudo identificar Ajalpan en Puebla. "
        f"Resultados encontrados: {candidates}"
    )


def get_weather(latitude, longitude):
    """Obtiene el clima y pronostico."""

    params = {
        "latitude": latitude,
        "longitude": longitude,
        "current": [
            "temperature_2m",
            "relative_humidity_2m",
            "apparent_temperature",
            "is_day",
            "precipitation",
            "weather_code",
            "wind_speed_10m"
        ],
        "daily": [
            "weather_code",
            "temperature_2m_max",
            "temperature_2m_min",
            "precipitation_probability_max",
            "sunrise",
            "sunset"
        ],
        "timezone": "auto",
        "forecast_days": 7
    }

    response = requests.get(
        WEATHER_URL,
        params=params,
        timeout=30
    )

    # Comprobar errores del servidor
    response.raise_for_status()

    # Comprobar que la respuesta sea JSON válido
    try:
        data = response.json()

    except (requests.exceptions.JSONDecodeError, json.JSONDecodeError):

        raise ValueError(
            "Open-Meteo respondió, pero no devolvió "
            "información meteorológica válida. "
            "Es posible que el servicio esté temporalmente "
            "interrumpido. Intenta nuevamente en unos minutos."
        )

    # Comprobar que existan los datos necesarios
    if "current" not in data or "daily" not in data:

        raise ValueError(
            "La respuesta de Open-Meteo no contiene "
            "los datos actuales y el pronóstico esperado."
        )

    return data


def describe_weather(code):

    descriptions = {
        0: "Despejado",
        1: "Mayormente despejado",
        2: "Parcialmente nublado",
        3: "Nublado",
        45: "Niebla",
        48: "Niebla con escarcha",
        51: "Llovizna ligera",
        53: "Llovizna moderada",
        55: "Llovizna intensa",
        61: "Lluvia ligera",
        63: "Lluvia moderada",
        65: "Lluvia intensa",
        71: "Nevada ligera",
        73: "Nevada moderada",
        75: "Nevada intensa",
        80: "Chubascos ligeros",
        81: "Chubascos moderados",
        82: "Chubascos intensos",
        95: "Tormenta electrica",
        96: "Tormenta con granizo ligero",
        99: "Tormenta con granizo intenso"
    }

    return descriptions.get(
        code,
        "Condicion no identificada"
    )
