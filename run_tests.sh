#!/usr/bin/env bash
set -euo pipefail

# Create venv if missing
if [ ! -d .venv ]; then
  python -m venv .venv
fi

# Activate venv
# shellcheck disable=SC1091
source .venv/bin/activate

pip install -U pip pytest
python -m pytest -q
