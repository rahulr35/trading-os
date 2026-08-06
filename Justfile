set shell := ["pwsh", "-NoProfile", "-Command"]

# Use the project virtual environment for all tools.
venv := ".venv\\Scripts"

run:
    {{venv}}\\python -m trading_os

format:
    {{venv}}\\ruff format .

lint:
    {{venv}}\\ruff check .

fix:
    {{venv}}\\ruff check --fix .

typecheck:
    {{venv}}\\pyright

test:
    {{venv}}\\python -m pytest

verify:
    just format
    just lint
    just typecheck
    just test
