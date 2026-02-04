#!/usr/bin/env bash
set -euo pipefail
ROOT_DIR=$(cd "$(dirname "$0")" && pwd)
VENV_DIR="$ROOT_DIR/.venv"

echo "Creating virtualenv in $VENV_DIR (if needed)..."
python -m venv "$VENV_DIR" || true
# shellcheck disable=SC1091
source "$VENV_DIR/bin/activate"

echo "Installing test requirements..."
pip install --upgrade pip >/dev/null
pip install pytest >/dev/null

echo "Running tests..."
pytest -q
