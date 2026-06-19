from __future__ import annotations

from .models import CalendarEvent, WeatherData

# Keywords that identify outdoor events
OUTDOOR_KEYWORDS = {"walk", "run", "picnic", "park", "hike", "outdoor", "game"}


def _is_outdoor_event(event: CalendarEvent) -> bool:
    """Check if an event title suggests an outdoor activity."""
    title_lower = event.title.lower()
    return any(keyword in title_lower for keyword in OUTDOOR_KEYWORDS)


def _build_advice_parts(event: CalendarEvent, weather: WeatherData) -> list[str]:
    """Build a list of advice parts based on weather conditions."""
    advice_parts = []
    is_outdoor = _is_outdoor_event(event)

    # High precipitation probability
    if weather.precipitation_probability > 50:
        advice_parts.append("☔ High chance of rain: bring an umbrella")
        advice_parts.append("⏰ Plan to leave early—about 10-15 minutes ahead of schedule")

    # Any precipitation amount
    if weather.precipitation_amount > 0:
        advice_parts.append("💧 Rain expected: wear waterproof clothing or shoes")

    # High temperature
    if weather.temperature > 29:  # ~85°F
        advice_parts.append("🌡️ It's hot: bring water and stay hydrated")

    # Low temperature
    if weather.temperature < 10:  # ~50°F
        advice_parts.append("❄️ It's cold: wear a jacket or warm layers")

    # Strong wind
    if weather.wind_speed > 20:
        if is_outdoor:
            advice_parts.append("💨 Strong wind: take extra caution for outdoor activities")
        else:
            advice_parts.append("💨 Windy conditions: be aware if traveling")

    # Emphasize for outdoor events
    if is_outdoor and (
        weather.precipitation_probability > 30
        or weather.precipitation_amount > 0
        or weather.wind_speed > 15
    ):
        advice_parts.insert(0, "⚠️ This is an outdoor event—weather matters more!")

    return advice_parts


def generate_advice(event: CalendarEvent, weather: WeatherData) -> str:
    """Generate practical, rule-based advice for an event given weather conditions.

    Args:
        event: A calendar event with title, start, end, and location.
        weather: Current weather data for the event location.

    Returns:
        A user-friendly advice message.
    """
    advice_parts = _build_advice_parts(event, weather)

    if not advice_parts:
        return f"✅ Weather looks manageable for {event.title}. No special precautions needed."

    advice_text = "\n".join(advice_parts)
    return f"📋 Advice for {event.title}:\n{advice_text}"
