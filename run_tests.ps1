#
# Test runner script for Snowflake DDL Parser with GEOGRAPHY support
# Runs the test suite using pytest on Windows
#
# Usage: .\run_tests.ps1
#
# Note: If you encounter "cannot be loaded because running scripts is disabled",
#       run: Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser

param(
    [switch]$CreateVenv = $false
)

# Set error action preference
$ErrorActionPreference = "Stop"

# Color output function
function Write-Color {
    param($Color, $Message)
    Write-Host $Message -ForegroundColor $Color
}

# Main script
Write-Color Yellow "========================================"
Write-Color Yellow "Snowflake DDL Parser - Test Runner"
Write-Color Yellow "========================================"
Write-Host ""

# Get the directory where this script is located
$scriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
Set-Location $scriptDir

# Check if Python is installed
try {
    $pythonVersion = & python --version 2>&1
    Write-Host "Python version:"
    Write-Host $pythonVersion
} catch {
    Write-Color Red "Error: Python is not installed or not in PATH"
    exit 1
}

Write-Host ""

# Optional: Create and activate virtual environment
if ($CreateVenv) {
    Write-Color Yellow "Creating virtual environment..."
    if (-not (Test-Path "venv")) {
        & python -m venv venv
        Write-Color Green "✓ Virtual environment created"
    } else {
        Write-Color Green "✓ Virtual environment already exists"
    }
    
    Write-Host "Activating virtual environment..."
    & .\venv\Scripts\Activate.ps1
    Write-Color Green "✓ Virtual environment activated"
    Write-Host ""
}

# Check if pytest is installed, install if needed
Write-Color Yellow "Checking dependencies..."
try {
    & python -m pip show pytest > $null 2>&1
    Write-Color Green "✓ pytest is already installed"
} catch {
    Write-Host "pytest not found. Installing..."
    & python -m pip install pytest --quiet
    if ($LASTEXITCODE -eq 0) {
        Write-Color Green "✓ pytest installed successfully"
    } else {
        Write-Color Red "✗ Failed to install pytest"
        exit 1
    }
}

Write-Host ""

# Run the tests
Write-Color Yellow "Running tests..."
Write-Host ""

& python -m pytest tests/test_geography_type.py -v --tb=short

if ($LASTEXITCODE -eq 0) {
    Write-Host ""
    Write-Color Green "========================================"
    Write-Color Green "All tests passed! ✓"
    Write-Color Green "========================================"
    exit 0
} else {
    Write-Host ""
    Write-Color Red "========================================"
    Write-Color Red "Some tests failed! ✗"
    Write-Color Red "========================================"
    exit 1
}
