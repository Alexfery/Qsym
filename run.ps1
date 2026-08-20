<#
.SYNOPSIS
    Launch the QSym desktop application.

.DESCRIPTION
    Runs QSym from the local virtual environment. If the environment is
    missing, it runs setup.ps1 first.
#>
[CmdletBinding()]
param()

$ErrorActionPreference = "Stop"
Set-Location -Path $PSScriptRoot

$VenvPython = Join-Path $PSScriptRoot ".venv\Scripts\python.exe"

if (-not (Test-Path $VenvPython)) {
    Write-Host "Virtual environment not found. Running setup first..." -ForegroundColor Yellow
    & (Join-Path $PSScriptRoot "setup.ps1")
}

& $VenvPython -m qsym
