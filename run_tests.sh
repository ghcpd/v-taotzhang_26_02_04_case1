#!/bin/bash

# One-click test runner for Unix-like systems

set -e

echo "Setting up virtual environment..."
python3 -m venv venv

echo "Activating virtual environment..."
source venv/bin/activate

echo "Installing dependencies..."
pip install pytest

echo "Running tests..."
pytest tests/

echo "Tests completed successfully!"