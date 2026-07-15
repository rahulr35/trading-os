set shell := ["pwsh", "-NoProfile", "-Command"]

run:
    python -m trading_os

test:
    pytest

lint:
    ruff check .

format:
    ruff format .

check:
    ruff check .
    ruff format --check .
    pyright
    pytest