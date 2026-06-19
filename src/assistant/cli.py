from __future__ import annotations

from typing import List
from .calendar_reader import load_events
from .weather_client import get_weather_for_location
from .advice_engine import generate_advice
from .models import CalendarEvent


def _print_help() -> None:
    print("Commands:")
    print("  help    Show this help message")
    print("  events  List events from calendar.json")
    print("  advice  Fetch weather and show advice for each event")
    print("  quit    Exit the program")


def _print_events(events: List[CalendarEvent]) -> None:
    if not events:
        print("No events found in calendar.json.")
        return

    for i, ev in enumerate(events, start=1):
        print(f"{i}. {ev.title} | {ev.start} - {ev.end} @ {ev.location}")


def _handle_events_command() -> None:
    try:
        events = load_events()
    except Exception as exc:
        print(f"Error loading calendar: {exc}")
        return

    _print_events(events)


def _handle_advice_command() -> None:
    try:
        events = load_events()
    except Exception as exc:
        print(f"Error loading calendar: {exc}")
        return

    if not events:
        print("No events to provide advice for.")
        return

    for ev in events:
        print("-" * 40)
        print(f"Event: {ev.title} ({ev.start} - {ev.end}) @ {ev.location}")
        try:
            weather = get_weather_for_location(ev.location)
        except Exception as exc:
            print(f"  Could not fetch weather for {ev.location}: {exc}")
            continue

        advice = generate_advice(ev, weather)
        print(advice)

    print("-" * 40)


def main() -> None:
    print("Weather-Aware Personal Assistant (type 'help' for commands)")
    while True:
        try:
            command = input("> ").strip().lower()
        except (KeyboardInterrupt, EOFError):
            print("\nGoodbye.")
            break

        if not command:
            continue

        if command in ("help", "h"):
            _print_help()
        elif command == "events":
            _handle_events_command()
        elif command == "advice":
            _handle_advice_command()
        elif command in ("quit", "q", "exit"):
            print("Goodbye.")
            break
        else:
            print("Unknown command. Type 'help' for a list of commands.")


if __name__ == "__main__":
    main()
