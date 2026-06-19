from __future__ import annotations

from unittest.mock import patch, MagicMock

import pytest

from assistant.weather_client import get_weather_for_location
from assistant.models import WeatherData


@patch("assistant.weather_client.requests.get")
def test_get_weather_for_location_success(mock_get):
    """Test successful weather fetching with mocked API responses."""
    # Mock geocoding response
    mock_geo_response = MagicMock()
    mock_geo_response.json.return_value = {
        "results": [
            {
                "name": "Houston",
                "latitude": 29.7604,
                "longitude": -95.3698,
            }
        ]
    }

    # Mock forecast response
    mock_forecast_response = MagicMock()
    mock_forecast_response.json.return_value = {
        "current_weather": {
            "temperature": 25.0,
            "windspeed": 12.0,
            "weathercode": 61,
            "time": "2026-06-20T14:00",
        },
        "hourly": {
            "time": ["2026-06-20T14:00"],
            "temperature_2m": [25.0],
            "precipitation_probability": [60.0],
            "precipitation": [2.5],
            "windspeed_10m": [12.0],
            "weathercode": [61],
        },
    }

    # Configure mock to return different responses for geo vs forecast
    mock_get.side_effect = [mock_geo_response, mock_forecast_response]

    weather = get_weather_for_location("Houston")

    assert isinstance(weather, WeatherData)
    assert weather.temperature == 25.0
    assert weather.wind_speed == 12.0
    assert weather.precipitation_probability == 60.0
    assert weather.precipitation_amount == 2.5
    assert weather.condition == "Slight rain"


@patch("assistant.weather_client.requests.get")
def test_get_weather_location_not_found(mock_get):
    """Test that ValueError is raised when location is not found."""
    mock_response = MagicMock()
    mock_response.json.return_value = {"results": []}

    mock_get.return_value = mock_response

    with pytest.raises(ValueError, match="Location not found"):
        get_weather_for_location("NonexistentCity")


@patch("assistant.weather_client.requests.get")
def test_get_weather_network_error_on_geocoding(mock_get):
    """Test that RuntimeError is raised for network errors during geocoding."""
    import requests

    mock_get.side_effect = requests.ConnectionError("Network error")

    with pytest.raises(RuntimeError, match="Network error"):
        get_weather_for_location("Houston")


@patch("assistant.weather_client.requests.get")
def test_get_weather_network_error_on_forecast(mock_get):
    """Test that RuntimeError is raised for network errors during forecast fetching."""
    import requests

    # First call (geocoding) succeeds
    mock_geo_response = MagicMock()
    mock_geo_response.json.return_value = {
        "results": [
            {
                "name": "Houston",
                "latitude": 29.7604,
                "longitude": -95.3698,
            }
        ]
    }

    # Second call (forecast) fails
    mock_get.side_effect = [
        mock_geo_response,
        requests.ConnectionError("Network error on forecast"),
    ]

    with pytest.raises(RuntimeError, match="Network error"):
        get_weather_for_location("Houston")


@patch("assistant.weather_client.requests.get")
def test_get_weather_clear_skies(mock_get):
    """Test weather fetching for clear skies (weather code 0)."""
    mock_geo_response = MagicMock()
    mock_geo_response.json.return_value = {
        "results": [
            {
                "name": "Austin",
                "latitude": 30.2672,
                "longitude": -97.7431,
            }
        ]
    }

    mock_forecast_response = MagicMock()
    mock_forecast_response.json.return_value = {
        "current_weather": {
            "temperature": 28.0,
            "windspeed": 8.0,
            "weathercode": 0,
            "time": "2026-06-20T10:00",
        },
        "hourly": {
            "time": ["2026-06-20T10:00"],
            "temperature_2m": [28.0],
            "precipitation_probability": [5.0],
            "precipitation": [0.0],
            "windspeed_10m": [8.0],
            "weathercode": [0],
        },
    }

    mock_get.side_effect = [mock_geo_response, mock_forecast_response]

    weather = get_weather_for_location("Austin")

    assert weather.temperature == 28.0
    assert weather.precipitation_probability == 5.0
    assert weather.condition == "Clear"


@patch("assistant.weather_client.requests.get")
def test_get_weather_thunderstorm(mock_get):
    """Test weather fetching for thunderstorm (weather code 95)."""
    mock_geo_response = MagicMock()
    mock_geo_response.json.return_value = {
        "results": [
            {
                "name": "Dallas",
                "latitude": 32.7767,
                "longitude": -96.7970,
            }
        ]
    }

    mock_forecast_response = MagicMock()
    mock_forecast_response.json.return_value = {
        "current_weather": {
            "temperature": 22.0,
            "windspeed": 35.0,
            "weathercode": 95,
            "time": "2026-06-20T16:00",
        },
        "hourly": {
            "time": ["2026-06-20T16:00"],
            "temperature_2m": [22.0],
            "precipitation_probability": [95.0],
            "precipitation": [8.0],
            "windspeed_10m": [35.0],
            "weathercode": [95],
        },
    }

    mock_get.side_effect = [mock_geo_response, mock_forecast_response]

    weather = get_weather_for_location("Dallas")

    assert weather.temperature == 22.0
    assert weather.wind_speed == 35.0
    assert weather.precipitation_probability == 95.0
    assert weather.condition == "Thunderstorm"


@patch("assistant.weather_client.requests.get")
def test_get_weather_snow(mock_get):
    """Test weather fetching for snow (weather code 73)."""
    mock_geo_response = MagicMock()
    mock_geo_response.json.return_value = {
        "results": [
            {
                "name": "Denver",
                "latitude": 39.7392,
                "longitude": -104.9903,
            }
        ]
    }

    mock_forecast_response = MagicMock()
    mock_forecast_response.json.return_value = {
        "current_weather": {
            "temperature": -5.0,
            "windspeed": 20.0,
            "weathercode": 73,
            "time": "2026-01-15T08:00",
        },
        "hourly": {
            "time": ["2026-01-15T08:00"],
            "temperature_2m": [-5.0],
            "precipitation_probability": [85.0],
            "precipitation": [4.0],
            "windspeed_10m": [20.0],
            "weathercode": [73],
        },
    }

    mock_get.side_effect = [mock_geo_response, mock_forecast_response]

    weather = get_weather_for_location("Denver")

    assert weather.temperature == -5.0
    assert weather.condition == "Moderate snow"


@patch("assistant.weather_client.requests.get")
def test_get_weather_incomplete_coordinates(mock_get):
    """Test that ValueError is raised if geocoding returns incomplete coordinates."""
    mock_geo_response = MagicMock()
    mock_geo_response.json.return_value = {
        "results": [
            {
                "name": "Unknown Place",
                "latitude": None,
                "longitude": -95.0,
            }
        ]
    }

    mock_get.return_value = mock_geo_response

    with pytest.raises(ValueError, match="incomplete coordinates"):
        get_weather_for_location("Unknown Place")
