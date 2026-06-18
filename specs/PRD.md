# Product Requirements Document: Weather-Aware Personal Assistant

## 1. Project Title

Weather-Aware Personal Assistant

## 2. Mission

The goal of this project is to build a command-line personal assistant that reads a local schedule from `calendar.json`, fetches weather data from a public weather API, and provides practical advice for each scheduled event.

This project focuses on orchestration rather than manual coding. The human role is to define the product intent, architecture, constraints, and guardrails. The AI agent is used to generate most of the implementation while following the PRD and project rules.

## 3. Target User

The target user is a student or working professional who wants quick weather-aware advice before attending scheduled events.

## 4. Core Problem

People often check their calendar and weather separately. This app combines both pieces of information and gives useful advice such as whether to carry an umbrella, leave early, drink water, wear a jacket, or reconsider an outdoor activity.

## 5. Core Features

### 5.1 Calendar Loading

The app must read a local `calendar.json` file. Each event must include:

- `title`
- `start`
- `end`
- `location`

### 5.2 Weather Fetching

For this project, I plan to use Open-Meteo because it is free and does not require an API key, which makes it easier for classmates and reviewers to run the app.

The weather client should use Open-Meteo's geocoding API to convert a location name into latitude and longitude before requesting forecast data.

The weather client should return useful fields such as:

- temperature
- precipitation probability
- precipitation amount
- wind speed
- weather condition

### 5.3 Advice Generation

For the first version of the project, I am choosing rule-based advice instead of LLM-powered advice. This keeps the project simple, explainable, and easier to test. It should synthesize event and weather information into practical advice.

Example rules:

- If precipitation probability is high, suggest carrying an umbrella.
- If rain is expected, suggest leaving early.
- If temperature is high, suggest carrying water.
- If temperature is low, suggest wearing a jacket.
- If wind is strong, suggest caution for outdoor activities.
- If the event appears outdoor-related, weather warnings should be emphasized.

### 5.4 CLI / REPL Interface

The app should run as a command-line REPL. The user should be able to enter commands such as:

- `help`
- `events`
- `advice`
- `quit`

The UI should only handle user input and output. Business logic should remain in separate modules.

## 6. Non-Goals

The app does not need to connect to Google Calendar.

The app does not need a graphical user interface.

The app does not need user authentication.

The app does not need to use a paid API.

The app does not need to use an LLM for advice generation.

## 7. System Architecture

The project should be modular.

- `cli.py` handles the REPL and user-facing text.
- `calendar_reader.py` loads and validates calendar events.
- `weather_client.py` fetches weather data.
- `advice_engine.py` generates advice based on weather and event data.
- `models.py` defines shared data structures.

The CLI should not contain weather logic or advice rules.

## 8. Design Choice

For this project, I am intentionally keeping the advice engine rule-based instead of using an LLM. I chose this approach because the assignment is focused on orchestration, modular design, and testing. Rule-based advice also makes it easier to prove the app works through automated tests.

I am also choosing Open-Meteo as the weather API because it is free and does not require an API key. This should make the project easier to run during peer review.

The main goal is not to build a perfect commercial weather app. The goal is to show that I can act as the architect by defining the product requirements, setting rules for the AI agent, keeping the code modular, and adding tests as guardrails.

## 9. Acceptance Criteria

The app is complete when:

1. It can load events from `calendar.json`.
2. It can fetch weather data for an event location.
3. It can generate advice based on weather and event details.
4. It provides a working CLI/REPL interface.
5. It includes automated tests for the core logic.
6. The codebase is modular and easy to understand.
7. The README includes a vibe report explaining AI steering, drift, and manual fixes.

## 10. Testing Requirements

The `tests/` folder must include automated tests for:

- Calendar file loading.
- Advice generation.
- Weather client behavior using mocked API data.

Important test example:

If an event has high rain probability, the advice engine should suggest an umbrella or travel-related warning.