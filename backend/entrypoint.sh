#!/bin/sh
set -eu

echo "==> Running backend test suite..."
pytest -q

echo "==> Tests passed. Starting FastAPI..."
exec uvicorn app.main:app --host 0.0.0.0 --port 8000
