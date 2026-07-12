run:
    python -m trading_os

test:
    pytest

lint:
    ruff check .

format:
    ruff format .

typecheck:
    pyright

check:
    ruff check .
    pyright
    pytest