from __future__ import annotations

import json
import tempfile
from pathlib import Path

import pytest

from assistant.calendar_reader import load_events
from assistant.models import CalendarEvent


def test_load_valid_events():
    """Test loading valid events from a calendar.json file."""
    events_data = [
        {
            "title": "Team Meeting",
            "start": "2026-06-20 09:00",
            "end": "2026-06-20 10:00",
            "location": "Houston",
        },
        {
            "title": "Lunch at Park",
            "start": "2026-06-20 12:00",
            "end": "2026-06-20 13:00",
            "location": "Memorial Park",
        },
    ]

    with tempfile.TemporaryDirectory() as tmpdir:
        calendar_path = Path(tmpdir) / "calendar.json"
        with calendar_path.open("w") as f:
            json.dump(events_data, f)

        events = load_events(calendar_path)

        assert len(events) == 2
        assert events[0].title == "Team Meeting"
        assert events[0].location == "Houston"
        assert events[1].title == "Lunch at Park"
        assert events[1].location == "Memorial Park"


def test_load_single_event():
    """Test loading a single event."""
    events_data = [
        {
            "title": "Walk in Park",
            "start": "2026-06-20 08:00",
            "end": "2026-06-20 09:00",
            "location": "Downtown Park",
        }
    ]

    with tempfile.TemporaryDirectory() as tmpdir:
        calendar_path = Path(tmpdir) / "calendar.json"
        with calendar_path.open("w") as f:
            json.dump(events_data, f)

        events = load_events(calendar_path)

        assert len(events) == 1
        assert isinstance(events[0], CalendarEvent)
        assert events[0].title == "Walk in Park"


def test_missing_title_raises_error():
    """Test that missing 'title' field raises ValueError."""
    events_data = [
        {
            "start": "2026-06-20 09:00",
            "end": "2026-06-20 10:00",
            "location": "Houston",
        }
    ]

    with tempfile.TemporaryDirectory() as tmpdir:
        calendar_path = Path(tmpdir) / "calendar.json"
        with calendar_path.open("w") as f:
            json.dump(events_data, f)

        with pytest.raises(ValueError, match="Missing required field"):
            load_events(calendar_path)


def test_missing_start_raises_error():
    """Test that missing 'start' field raises ValueError."""
    events_data = [
        {
            "title": "Team Meeting",
            "end": "2026-06-20 10:00",
            "location": "Houston",
        }
    ]

    with tempfile.TemporaryDirectory() as tmpdir:
        calendar_path = Path(tmpdir) / "calendar.json"
        with calendar_path.open("w") as f:
            json.dump(events_data, f)

        with pytest.raises(ValueError, match="Missing required field"):
            load_events(calendar_path)


def test_missing_end_raises_error():
    """Test that missing 'end' field raises ValueError."""
    events_data = [
        {
            "title": "Team Meeting",
            "start": "2026-06-20 09:00",
            "location": "Houston",
        }
    ]

    with tempfile.TemporaryDirectory() as tmpdir:
        calendar_path = Path(tmpdir) / "calendar.json"
        with calendar_path.open("w") as f:
            json.dump(events_data, f)

        with pytest.raises(ValueError, match="Missing required field"):
            load_events(calendar_path)


def test_missing_location_raises_error():
    """Test that missing 'location' field raises ValueError."""
    events_data = [
        {
            "title": "Team Meeting",
            "start": "2026-06-20 09:00",
            "end": "2026-06-20 10:00",
        }
    ]

    with tempfile.TemporaryDirectory() as tmpdir:
        calendar_path = Path(tmpdir) / "calendar.json"
        with calendar_path.open("w") as f:
            json.dump(events_data, f)

        with pytest.raises(ValueError, match="Missing required field"):
            load_events(calendar_path)


def test_file_not_found():
    """Test that FileNotFoundError is raised if calendar.json does not exist."""
    with pytest.raises(FileNotFoundError):
        load_events(Path("/nonexistent/calendar.json"))


def test_invalid_json():
    """Test that ValueError is raised for invalid JSON."""
    with tempfile.TemporaryDirectory() as tmpdir:
        calendar_path = Path(tmpdir) / "calendar.json"
        with calendar_path.open("w") as f:
            f.write("{invalid json content")

        with pytest.raises(ValueError, match="Invalid JSON"):
            load_events(calendar_path)


def test_empty_list():
    """Test loading an empty events list."""
    events_data = []

    with tempfile.TemporaryDirectory() as tmpdir:
        calendar_path = Path(tmpdir) / "calendar.json"
        with calendar_path.open("w") as f:
            json.dump(events_data, f)

        events = load_events(calendar_path)

        assert len(events) == 0
