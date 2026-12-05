.PHONY: install check lint test test-coverage build

install:
	uv sync

check:
	uv check

lint:
	uv run ruff check src tests

test:
	uv run pytest

test-coverage:
	uv run pytest --cov=src/gendiff --cov-report=term-missing

build:
	uv build
