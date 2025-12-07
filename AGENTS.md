create# Repository Guidelines

## Project Structure & Module Organization
- Keep the root clean: main modules live under `ai_project/`, while standalone scripts stay under `bin/` and configuration files remain at the repository root.
- Tests belong inside `tests/`, mirroring the package structure from `ai_project/` so it is easy to locate coverage gaps.
- Store reusable assets (data fixtures, sample responses) in `assets/` and reference them with relative paths to stay sandbox-friendly.

## Build, Test, and Development Commands
- `python -m pip install -r requirements.txt` installs dependencies defined for development and CI; rerun whenever requirements change.
- `python -m pytest tests` executes the automated test suite and should pass before any merge; use `-k` to limit scope while developing locally.
- `python -m black ai_project tests` formats Python files in place; run before committing to prevent lint churn.
- `python -m mypy ai_project` keeps type coverage healthy; fix reported issues promptly so CI stays green.

## Coding Style & Naming Conventions
- Follow standard Python style: 4-space indentation, snake_case for functions/variables, PascalCase for classes, and UPPER_SNAKE for constants.
- Keep lines under 88 characters to stay compatible with `black` and editor defaults.
- Favor descriptive names and small helper functions; avoid global state and side effects whenever possible.
- Run `pre-commit` hooks (once configured) before pushing to catch formatting or import-order problems.

## Testing Guidelines
- Tests leverage `pytest`; name files `test_*.py` and mirror the module path so `tests/test_module.py` targets `src/module.py`.
- Write one or more assertions per test and keep fixtures scoped narrowly to avoid cross-test contamination.
- Ensure `tests/fixtures/` contains any small data payloads required; reference them with `pathlib.Path(__file__).parent / 'fixtures'` so tests stay portable.

## Commit & Pull Request Guidelines
- Commit messages use `type: short description` (e.g., `feat: add helper for payload generation`).
- Each PR must include a clear description of the change, mention any related issue, and summarize testing steps.
- When adding UI artifacts or dataset changes, attach a short screenshot or sample result so reviewers can verify impact without running everything.

## Additional Notes
- Keep secrets out of the repo: use environment variables or a `.env.template` file for reference while `.env` is listed in `.gitignore`.
- Document non-obvious decisions directly in the code or in the `docs/` subdirectory so future contributors can understand trade-offs quickly.
