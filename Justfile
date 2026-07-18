set shell := ["pwsh", "-NoProfile", "-Command"]

run:
    python -m trading_os

test:
    pytest

lint:
    ruff check .

format:
    ruff format .

fix:
    ruff check --fix .

check:
    ruff check .
    ruff check --fix .
    ruff format .
    pyright
    pytest