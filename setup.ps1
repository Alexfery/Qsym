<#
.SYNOPSIS
    One-command setup for QSym on Windows.

.DESCRIPTION
    Creates a local virtual environment (.venv), upgrades pip, and installs
    QSym with its development dependencies in editable mode. Safe to re-run:
    an existing .venv is reused unless -Recreate is passed.

.EXAMPLE
    .\setup.ps1
    Set up the environment using the newest installed Python.

.EXAMPLE
    .\setup.ps1 -Recreate
    Delete and rebuild the virtual environment from scratch.
#>
[CmdletBinding()]
param(
    [switch]$Recreate
)

$ErrorActionPreference = "Stop"
Set-Location -Path $PSScriptRoot

$VenvPath = Join-Path $PSScriptRoot ".venv"
$VenvPython = Join-Path $VenvPath "Scripts\python.exe"

function Resolve-Python {
    # Prefer the py launcher (Python 3.11+), fall back to python on PATH.
    if (Get-Command py -ErrorAction SilentlyContinue) {
        return @("py", "-3")
    }
    if (Get-Command python -ErrorAction SilentlyContinue) {
        return @("python")
    }
    throw "No Python interpreter found. Install Python 3.11+ from https://www.python.org/downloads/ and re-run."
}

if ($Recreate -and (Test-Path $VenvPath)) {
    Write-Host "Removing existing virtual environment..." -ForegroundColor Yellow
    Remove-Item -Recurse -Force $VenvPath
}

if (-not (Test-Path $VenvPython)) {
    $py = Resolve-Python
    Write-Host "Creating virtual environment with $($py -join ' ') ..." -ForegroundColor Cyan
    & $py[0] $py[1..($py.Count - 1)] -m venv $VenvPath
} else {
    Write-Host "Reusing existing virtual environment at .venv" -ForegroundColor Green
}

Write-Host "Upgrading pip..." -ForegroundColor Cyan
& $VenvPython -m pip install --upgrade pip --quiet

Write-Host "Installing QSym with dev dependencies (this can take a minute)..." -ForegroundColor Cyan
& $VenvPython -m pip install -e ".[dev]"

Write-Host ""
Write-Host "Setup complete." -ForegroundColor Green
Write-Host "Launch the app with:  .\run.ps1" -ForegroundColor Green
Write-Host "Run all checks with:  .\validate.ps1" -ForegroundColor Green
