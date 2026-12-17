param(
    [switch]$SkipInstall
)

$ErrorActionPreference = "Stop"
$ProjectRoot = Split-Path -Parent $PSScriptRoot
Set-Location -LiteralPath $ProjectRoot

& py -3.12 -m venv .venv
if (-not $SkipInstall) {
    & .\.venv\Scripts\python.exe -m pip install --upgrade pip
    & .\.venv\Scripts\python.exe -m pip install -r requirements.txt
}
& .\.venv\Scripts\python.exe -m compileall -q app core database visualisation main.py
Write-Host "BLACKHOLE COSMOLOGY LAB environment is ready at $ProjectRoot\.venv"
