# PowerShell script to create a venv, install pytest, and run tests
set -e

if (-Not (Test-Path -Path .venv)) {
    python -m venv .venv
}

# Activate the venv
$activate = Join-Path -Path (Get-Item .venv).FullName -ChildPath "Scripts\Activate.ps1"
& $activate

python -m pip install -U pip pytest
python -m pytest -q
