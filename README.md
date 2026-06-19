# Weather-Aware Personal Assistant

## Overview

This project is a command line weather aware personal assistant. It reads a local schedule from `calendar.json`, fetches weather data using the Open-Meteo API, and gives practical advice for each scheduled event.

The purpose of this project is not just to build a working app, but to practice AI-assisted software development through orchestration. I used the PRD and rules files to guide the AI agent instead of asking it to generate the whole project at once.

## Features

* Reads events from a local `calendar.json` file
* Validates that each event has a title, start time, end time, and location
* Uses Open-Meteo geocoding to convert city names into latitude and longitude
* Fetches weather data from Open-Meteo
* Generates rule-based advice based on rain, temperature, wind, and outdoor activity keywords
* Provides a simple CLI/REPL interface
* Includes automated tests using `pytest`

## Project Structure

```text
weather-aware-assistant/
│
├── README.md
├── requirements.txt
├── calendar.json
├── main.py
│
├── specs/
│   └── PRD.md
│
├── docs/
│   └── rules.md
│
├── src/
│   └── assistant/
│       ├── __init__.py
│       ├── cli.py
│       ├── calendar_reader.py
│       ├── weather_client.py
│       ├── advice_engine.py
│       └── models.py
│
└── tests/
    ├── __init__.py
    ├── test_calendar_reader.py
    ├── test_advice_engine.py
    └── test_weather_client.py
```

## How to Install

First, install the required dependencies:

```bash
pip install -r requirements.txt
```

## How to Run the App

From the project root folder, run:

```bash
python main.py
```

The app opens a simple REPL. Available commands include:

```text
help
events
advice
quit
```

## Example Usage

```text
Weather-Aware Personal Assistant
Type 'help' to see available commands.

> events
1. Morning Class - Houston, TX
2. Grocery Shopping - Sunnyvale, CA
3. Evening Walk - Sunnyvale, CA

> advice
Morning Class:
Carry an umbrella and consider leaving early if rain is expected.

> quit
Goodbye!
```

## How to Run Tests

On Windows PowerShell, run:

```powershell
$env:PYTHONPATH="src"
python -m pytest
```
Latest local test results:
26 passed

The tests cover:

* Calendar loading and validation
* Advice generation for different weather conditions
* Mocked Open-Meteo API responses so tests do not depend on live API calls

## AI Orchestration Process

For this project, I used GitHub Copilot in VS Code as the AI coding assistant. I acted as the architect by first creating the project structure, `specs/PRD.md`, and `docs/rules.md`. After that, I asked Copilot to summarize the architecture before writing any code.

Instead of asking the AI to build everything in one prompt, I guided it step by step:

1. Create the data models and calendar reader
2. Create the weather client
3. Create the advice engine
4. Create the CLI/REPL interface
5. Create automated tests
6. Review and fix issues found by tests

This helped keep the project modular and easier to debug.

## Vibe Report

### Where did the AI's vibe drift?

The AI mostly followed the structure well, but there were a few places where I had to slow it down. For example, it sometimes wanted to continue into the next step, such as adding tests or README content, before I had verified and committed the current module. I redirected the workflow so that each file was created, checked, tested, and committed before moving on.

Another small drift happened in the advice output. The logic was correct, but one test failed because the advice wording said “consider leaving 10-15 minutes early” instead of using a clearer “leave early” phrase. This showed me that even when the code works logically, the wording still matters when tests are checking expected behavior.

### When did I use the Builder Hammer?

I used the Builder Hammer in small places rather than rewriting the whole project manually. One example was when the rain-advice test failed because the advice wording did not clearly include “leave early.” I inspected the pytest failure, understood that the problem was wording rather than logic, and then steered the AI to update only advice_engine.py.

Another Builder Hammer moment happened after the tests passed. When I ran the actual app manually, the events command worked, but the advice command could not fetch weather for locations like Houston, TX and Sunnyvale, CA. This showed me that passing the full city/state string directly into Open-Meteo geocoding was not reliable. I had to step in, identify that the issue was in the location-normalization step, and steer the AI to update only weather_client.py so it could handle city/state locations better.

I also manually created the initial project structure, added the PRD and rules files, set up Git, and added a .gitignore file when Python generated a __pycache__ folder. These were small but important manual steps to keep the project organized.

### What was my most successful steering prompt?

My most successful steering prompt was asking Copilot to read `specs/PRD.md` and `docs/rules.md`, summarize the architecture first, and not write code immediately. This helped keep the AI focused on the product requirements instead of jumping straight into implementation.

Another useful steering approach was asking Copilot to create only one or two files at a time. This made it easier to review the changes, run syntax checks, run tests, and commit each step cleanly.

## AI Collaboration Log

| Step | Human Steering                                     | AI Output                                     | Human Review                             |
| ---- | -------------------------------------------------- | --------------------------------------------- | ---------------------------------------- |
| 1    | Created PRD and rules before coding                | No code yet                                   | Confirmed project intent and constraints |
| 2    | Asked AI to summarize architecture first           | Proposed modular file responsibilities        | Accepted                                 |
| 3    | Asked AI to create models and calendar reader only | Created data models and validation logic      | Ran syntax check and committed           |
| 4    | Asked AI to create weather client only             | Added Open-Meteo geocoding and forecast logic | Checked changed files and committed      |
| 5    | Asked AI to create advice engine only              | Added rule-based weather advice               | Reviewed rules and committed             |
| 6    | Asked AI to create CLI and main file               | Added REPL commands                           | Tested app flow                          |
| 7    | Asked AI to create tests                           | Added pytest tests with mocked API calls      | Ran tests and fixed one wording issue    |

## Reflection

This project helped me understand that AI coding tools are most useful when the human gives clear direction. The best results came when I gave the AI a clear PRD, specific file boundaries, and testing expectations. I also learned that reviewing the AI output is important because small issues, like wording mismatches or unnecessary file changes, can still happen even when the overall code looks correct.
