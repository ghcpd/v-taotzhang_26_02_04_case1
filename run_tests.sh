#!/bin/bash
python3 -m venv .venv
. .venv/bin/activate
pip install -q pytest
pytest -q
