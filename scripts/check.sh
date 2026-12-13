#!/bin/sh
# Run every quality gate of the project: lint, format check, strict type check, tests.
# Creates the local virtualenv with uv on first run.
# Usage (from the project root): sh scripts/check.sh
set -eu

PYTHON_VERSION="3.15"

if [ ! -d .venv ]; then
    uv venv --quiet --python "$PYTHON_VERSION"
    uv pip install --quiet -r requirements-dev.txt
fi

uv run --no-project ruff check .
uv run --no-project ruff format --check .
uv run --no-project pyright
uv run --no-project pytest -q
