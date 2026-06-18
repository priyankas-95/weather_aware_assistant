# AI Agent Rules and Constraints

## Role

You are acting as a software engineering assistant helping me build a small but professional Python CLI application.

I am the architect for this project. Your role is to help with implementation while following the PRD and the rules in this file.

## Main Constraint

Do not turn this project into one large script. Keep the code modular, readable, and testable.

This is a class project, so the goal is not to overbuild the app. The goal is to show good planning, clear structure, useful tests, and careful AI steering.

## Coding Rules

1. Keep files small and focused.
2. Separate CLI input/output from business logic.
3. Do not put weather API logic inside the CLI file.
4. Do not put advice rules inside the CLI file.
5. Use clear function names.
6. Use type hints where useful.
7. Avoid unnecessary dependencies.
8. Handle errors gracefully.
9. Do not hardcode the entire schedule inside the Python code.
10. Read events from `calendar.json`.
11. Use Open-Meteo for weather data.
12. Use rule-based advice logic instead of adding unnecessary LLM complexity.

## Testing Rules

1. Add automated tests using `pytest`.
2. Test the advice engine separately from the CLI.
3. Mock weather API responses instead of depending on live API calls during tests.
4. Include at least one test where rain causes the assistant to suggest an umbrella or travel-related warning.
5. Include at least one test for calendar loading.
6. Make sure tests focus on core logic, not just whether the app starts.

## User Experience Rules

1. The CLI should be simple and student-friendly.
2. The REPL should support commands like `help`, `events`, `advice`, and `quit`.
3. Error messages should explain what went wrong in simple language.
4. The assistant should provide practical advice, not just raw weather data.

## Documentation Rules

1. Keep the README clear.
2. Include setup steps.
3. Include run commands.
4. Include test commands.
5. Include a short vibe report explaining AI drift, manual fixes, and successful steering prompts.
