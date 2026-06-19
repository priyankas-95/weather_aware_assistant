from __future__ import annotations

from typing import Any
import requests

from .models import WeatherData


GEOCODING_URL = "https://geocoding-api.open-meteo.com/v1/search"
FORECAST_URL = "https://api.open-meteo.com/v1/forecast"


def _map_weather_code(code: int) -> str:
    # Simplified mapping of Open-Meteo weather codes to human-friendly text.
    mapping = {
        0: "Clear",
        1: "Mainly clear",
        2: "Partly cloudy",
        3: "Overcast",
        45: "Fog",
        48: "Depositing rime fog",
        51: "Light drizzle",
        53: "Moderate drizzle",
        55: "Dense drizzle",
        61: "Slight rain",
        63: "Moderate rain",
        65: "Heavy rain",
        71: "Slight snow",
        73: "Moderate snow",
        75: "Heavy snow",
        80: "Rain showers",
        81: "Moderate rain showers",
        82: "Violent rain showers",
        95: "Thunderstorm",
        96: "Thunderstorm with slight hail",
        99: "Thunderstorm with heavy hail",
    }
    return mapping.get(code, "Unknown")


def _safe_float(value: Any) -> float:
    try:
        return float(value)
    except (TypeError, ValueError):
        return 0.0


def _normalize_location_for_geocoding(location: str) -> str:
    """Normalize a location string before sending it to Open-Meteo geocoding."""
    normalized = location.strip()
    if "," in normalized:
        normalized = normalized.split(",", 1)[0].strip()
    return normalized


def get_weather_for_location(location: str) -> WeatherData:
    """Return normalized weather data for a named location using Open-Meteo.

    Args:
        location: A city or place name (e.g., "Houston, TX").

    Raises:
        ValueError: If the location cannot be found.
        RuntimeError: For network or API errors with a clear message.

    Returns:
        WeatherData: normalized weather information.
    """
    normalized_location = _normalize_location_for_geocoding(location)
    if not normalized_location:
        raise ValueError("Location must not be empty.")

    try:
        geo_resp = requests.get(
            GEOCODING_URL,
            params={"name": normalized_location, "count": 1},
            timeout=10,
        )
        geo_resp.raise_for_status()
    except requests.RequestException as exc:
        raise RuntimeError(f"Network error during geocoding: {exc}") from exc

    geo_json = geo_resp.json()
    results = geo_json.get("results")
    if not results:
        raise ValueError(f"Location not found: {location}")

    first = results[0]
    latitude = first.get("latitude")
    longitude = first.get("longitude")
    if latitude is None or longitude is None:
        raise ValueError(f"Geocoding returned incomplete coordinates for: {location}")

    params = {
        "latitude": latitude,
        "longitude": longitude,
        "hourly": "temperature_2m,precipitation_probability,precipitation,windspeed_10m,weathercode",
        "current_weather": "true",
        "timezone": "auto",
    }

    try:
        fc_resp = requests.get(FORECAST_URL, params=params, timeout=10)
        fc_resp.raise_for_status()
    except requests.RequestException as exc:
        raise RuntimeError(f"Network error fetching forecast: {exc}") from exc

    data = fc_resp.json()

    # Prefer values from current_weather when available.
    current = data.get("current_weather") or {}
    temperature = _safe_float(current.get("temperature"))
    wind_speed = _safe_float(current.get("windspeed"))

    # Determine the index in hourly arrays that corresponds to the current time.
    hourly = data.get("hourly", {})
    times = hourly.get("time", [])
    index = 0
    current_time = current.get("time")
    if current_time and current_time in times:
        index = times.index(current_time)

    precip_prob_arr = hourly.get("precipitation_probability", [])
    precip_arr = hourly.get("precipitation", [])
    weathercode_arr = hourly.get("weathercode", [])

    precipitation_probability = _safe_float(precip_prob_arr[index]) if index < len(precip_prob_arr) else 0.0
    precipitation_amount = _safe_float(precip_arr[index]) if index < len(precip_arr) else 0.0

    # Determine condition using current weathercode if available, else hourly.
    weather_code = None
    if current.get("weathercode") is not None:
        weather_code = int(current.get("weathercode"))
    elif index < len(weathercode_arr):
        try:
            weather_code = int(weathercode_arr[index])
        except (TypeError, ValueError):
            weather_code = None

    condition = _map_weather_code(weather_code) if weather_code is not None else "Unknown"

    return WeatherData(
        temperature=temperature,
        precipitation_probability=precipitation_probability,
        precipitation_amount=precipitation_amount,
        wind_speed=wind_speed,
        condition=condition,
    )
