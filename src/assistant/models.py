from __future__ import annotations

from dataclasses import dataclass


@dataclass
class CalendarEvent:
    title: str
    start: str
    end: str
    location: str


@dataclass
class WeatherData:
    temperature: float
    precipitation_probability: float
    precipitation_amount: float
    wind_speed: float
    condition: str
