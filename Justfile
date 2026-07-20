set shell := ["pwsh", "-NoProfile", "-Command"]

run:
    python -m trading_os

format:
    ruff format .


lint:
    ruff check .


fix:
    ruff check --fix .


typecheck:
    pyright


test:
    pytest


verify:
    just format
    just lint
    just typecheck
    just test