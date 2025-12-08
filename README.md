# AI Test Project

Lightweight example repo showing how AI helpers, a minimal API, and a console UI can be wired together for demos and testing purposes.

## Features
- `ai_project/ai_engine.py`: deterministic prompt response helper with configurable styles.
- `ai_project/api/server.py`: builds the `/generate` payload before sending JSON back to callers.
- `ai_project/ui/console.py`: formats prompts and prints responses for guided interactions.
- `examples/`: shows how to run the API client and console UI demo.

## Getting Started

1. Install dependencies: `python3 -m pip install -r requirements.txt`.
2. Run the unit tests with `PYTHONPATH=src python3 -m unittest discover tests`.

## Running Demos

- Start the API server via `python examples/run_api.py` and then call `python examples/api_client.py` to preview `/generate` responses.
- Exercise the console UI by running `python examples/ui_demo.py`.
- See a full conversation workflow via `python examples/conversation_demo.py`.

## Testing

- `python3 -m unittest discover tests`: verifies AI helpers, API payload composition, and console output formatting.

## Automation

- Add `python3 -m unittest discover tests` to a `pre-commit` hook or CI workflow (e.g., GitHub Actions) so the suite runs before every push/merge.
- Use the same command inside the workflow runner so the local developer experience matches CI.

## Project Layout

- `ai_project`: core package with helpers, API handler, and UI utilities.
- `examples`: scripts showcasing the API client and UI demo.
- `tests`: unit tests covering each module.
- `AGENTS.md`: contributor guidelines and workflow notes.
