$ErrorActionPreference = "Stop"
$ProjectRoot = Split-Path -Parent $PSScriptRoot
Set-Location -LiteralPath $ProjectRoot
& .\.venv\Scripts\python.exe main.py --headless --experiment gr_collapse
& .\.venv\Scripts\python.exe main.py --headless --experiment ec_bounce
& .\.venv\Scripts\python.exe main.py --headless --experiment anisotropy
& .\.venv\Scripts\python.exe main.py --headless --experiment observational
