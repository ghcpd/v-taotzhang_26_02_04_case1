#!/usr/bin/env bash
set -euo pipefail
python -m venv .venv || true
. .venv/bin/activate
pip install --upgrade pip
pip install pytest
pytest -q
