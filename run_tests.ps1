# One-click test runner for Windows

Write-Host "Setting up virtual environment..."
python -m venv venv

Write-Host "Activating virtual environment..."
& .\venv\Scripts\Activate.ps1

Write-Host "Installing dependencies..."
pip install pytest

Write-Host "Running tests..."
pytest tests/

Write-Host "Tests completed successfully!"