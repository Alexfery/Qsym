<#
.SYNOPSIS
    Run the full QSym quality gate: tests, lint, format check, and type check.

.DESCRIPTION
    Executes pytest, ruff check, ruff format --check, and mypy against the
    local virtual environment. Exits non-zero if any step fails.
#>
[CmdletBinding()]
param()

$ErrorActionPreference = "Stop"
Set-Location -Path $PSScriptRoot

$VenvPython = Join-Path $PSScriptRoot ".venv\Scripts\python.exe"

if (-not (Test-Path $VenvPython)) {
    Write-Host "Virtual environment not found. Run .\setup.ps1 first." -ForegroundColor Red
    exit 1
}

$failed = $false

function Invoke-Step {
    param([string]$Name, [scriptblock]$Action)
    Write-Host "=== $Name ===" -ForegroundColor Cyan
    & $Action
    if ($LASTEXITCODE -ne 0) {
        Write-Host "$Name FAILED" -ForegroundColor Red
        $script:failed = $true
    }
}

Invoke-Step "pytest"              { & $VenvPython -m pytest }
Invoke-Step "ruff check"          { & $VenvPython -m ruff check . }
Invoke-Step "ruff format --check" { & $VenvPython -m ruff format --check . }
Invoke-Step "mypy"                { & $VenvPython -m mypy src tests }

Write-Host ""
if ($failed) {
    Write-Host "One or more checks failed." -ForegroundColor Red
    exit 1
}
Write-Host "All checks passed." -ForegroundColor Green
