Param()
$ErrorActionPreference = 'Stop'
$root = Split-Path -Path $MyInvocation.MyCommand.Path -Parent
$venv = Join-Path $root '.venv'

Write-Host "Creating virtualenv at $venv (if needed)..."
python -m venv $venv | Out-Null

Write-Host "Activating virtualenv..."
$activate = Join-Path $venv 'Scripts\Activate.ps1'
. $activate

Write-Host "Installing pytest..."
python -m pip install --upgrade pip | Out-Null
python -m pip install pytest | Out-Null

Write-Host "Running pytest..."
pytest -q
