install:
	uv sync

lint:
	ruff check .

format:
	ruff format .

typecheck:
	pyright

test:
	pytest

run:
	python -m trading_os

check: lint typecheck test