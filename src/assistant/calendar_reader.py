from __future__ import annotations

import json
from pathlib import Path
from typing import List

from .models import CalendarEvent

REQUIRED_EVENT_FIELDS = ["title", "start", "end", "location"]


def load_events(calendar_path: Path | str = Path("calendar.json")) -> List[CalendarEvent]:
    """Load calendar events from a local calendar.json file."""
    if isinstance(calendar_path, str):
        calendar_path = Path(calendar_path)

    if not calendar_path.exists():
        raise FileNotFoundError(f"Calendar file not found: {calendar_path}")

    with calendar_path.open("r", encoding="utf-8") as calendar_file:
        try:
            data = json.load(calendar_file)
        except json.JSONDecodeError as exc:
            raise ValueError(f"Invalid JSON in calendar file: {exc}") from exc

    if not isinstance(data, list):
        raise ValueError("Calendar file must contain a list of events.")

    events: List[CalendarEvent] = []
    for index, event_data in enumerate(data):
        if not isinstance(event_data, dict):
            raise ValueError(f"Event at index {index} must be a JSON object.")

        missing_fields = [field for field in REQUIRED_EVENT_FIELDS if field not in event_data]
        if missing_fields:
            raise ValueError(
                f"Missing required field(s) in event at index {index}: {', '.join(missing_fields)}"
            )

        events.append(
            CalendarEvent(
                title=str(event_data["title"]),
                start=str(event_data["start"]),
                end=str(event_data["end"]),
                location=str(event_data["location"]),
            )
        )

    return events
