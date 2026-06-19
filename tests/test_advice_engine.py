from __future__ import annotations

import pytest

from assistant.advice_engine import generate_advice
from assistant.models import CalendarEvent, WeatherData


def test_high_precipitation_suggests_umbrella():
    """Test that high precipitation probability suggests an umbrella."""
    event = CalendarEvent(
        title="Outdoor Meeting",
        start="2026-06-20 09:00",
        end="2026-06-20 10:00",
        location="Houston",
    )
    weather = WeatherData(
        temperature=20.0,
        precipitation_probability=70.0,
        precipitation_amount=2.0,
        wind_speed=10.0,
        condition="Rain",
    )

    advice = generate_advice(event, weather)

    assert "umbrella" in advice.lower()
    assert "leaving early" in advice.lower() or "leave" in advice.lower()


def test_precipitation_amount_suggests_rain_prep():
    """Test that precipitation amount suggests waterproof clothing."""
    event = CalendarEvent(
        title="Picnic",
        start="2026-06-20 12:00",
        end="2026-06-20 13:00",
        location="Memorial Park",
    )
    weather = WeatherData(
        temperature=25.0,
        precipitation_probability=30.0,
        precipitation_amount=5.0,
        wind_speed=10.0,
        condition="Light rain",
    )

    advice = generate_advice(event, weather)

    assert "waterproof" in advice.lower() or "water" in advice.lower()


def test_high_temperature_suggests_water():
    """Test that high temperature suggests carrying water or hydration."""
    event = CalendarEvent(
        title="Run",
        start="2026-06-20 08:00",
        end="2026-06-20 09:00",
        location="Houston",
    )
    weather = WeatherData(
        temperature=32.0,
        precipitation_probability=10.0,
        precipitation_amount=0.0,
        wind_speed=5.0,
        condition="Clear",
    )

    advice = generate_advice(event, weather)

    assert "water" in advice.lower() or "hydrat" in advice.lower()


def test_low_temperature_suggests_jacket():
    """Test that low temperature suggests wearing a jacket."""
    event = CalendarEvent(
        title="Walk in Park",
        start="2026-06-20 08:00",
        end="2026-06-20 09:00",
        location="Downtown Park",
    )
    weather = WeatherData(
        temperature=8.0,
        precipitation_probability=20.0,
        precipitation_amount=0.0,
        wind_speed=8.0,
        condition="Clear",
    )

    advice = generate_advice(event, weather)

    assert "jacket" in advice.lower() or "layer" in advice.lower() or "cold" in advice.lower()


def test_strong_wind_suggests_caution():
    """Test that strong wind suggests caution, especially for outdoor events."""
    event = CalendarEvent(
        title="Outdoor Game",
        start="2026-06-20 15:00",
        end="2026-06-20 16:00",
        location="Sports Field",
    )
    weather = WeatherData(
        temperature=22.0,
        precipitation_probability=10.0,
        precipitation_amount=0.0,
        wind_speed=25.0,
        condition="Windy",
    )

    advice = generate_advice(event, weather)

    assert "wind" in advice.lower() or "caution" in advice.lower()


def test_outdoor_event_gets_stronger_warning():
    """Test that outdoor events receive stronger weather warnings."""
    event = CalendarEvent(
        title="Hike",
        start="2026-06-20 10:00",
        end="2026-06-20 12:00",
        location="Nature Trail",
    )
    weather = WeatherData(
        temperature=20.0,
        precipitation_probability=40.0,
        precipitation_amount=1.0,
        wind_speed=12.0,
        condition="Cloudy with rain",
    )

    advice = generate_advice(event, weather)

    assert "outdoor" in advice.lower()


def test_normal_weather_returns_manageable_message():
    """Test that normal weather returns a manageable weather message."""
    event = CalendarEvent(
        title="Team Meeting",
        start="2026-06-20 09:00",
        end="2026-06-20 10:00",
        location="Houston",
    )
    weather = WeatherData(
        temperature=22.0,
        precipitation_probability=10.0,
        precipitation_amount=0.0,
        wind_speed=5.0,
        condition="Clear",
    )

    advice = generate_advice(event, weather)

    assert "manageable" in advice.lower()


def test_combined_bad_weather():
    """Test that multiple bad weather conditions are all mentioned."""
    event = CalendarEvent(
        title="Walk",
        start="2026-06-20 14:00",
        end="2026-06-20 15:00",
        location="Park",
    )
    weather = WeatherData(
        temperature=5.0,
        precipitation_probability=80.0,
        precipitation_amount=3.0,
        wind_speed=22.0,
        condition="Snow",
    )

    advice = generate_advice(event, weather)

    # Should mention umbrella/rain, cold, and wind
    assert "umbrella" in advice.lower() or "rain" in advice.lower()
    assert "jacket" in advice.lower() or "cold" in advice.lower() or "layer" in advice.lower()
    assert "wind" in advice.lower() or "caution" in advice.lower()


def test_event_title_included_in_advice():
    """Test that the event title is included in the advice message."""
    event = CalendarEvent(
        title="Special Picnic",
        start="2026-06-20 12:00",
        end="2026-06-20 13:00",
        location="Park",
    )
    weather = WeatherData(
        temperature=25.0,
        precipitation_probability=15.0,
        precipitation_amount=0.0,
        wind_speed=8.0,
        condition="Sunny",
    )

    advice = generate_advice(event, weather)

    assert "Special Picnic" in advice
