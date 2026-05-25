param()

$ErrorActionPreference = "Stop"
$env:PYTHONDONTWRITEBYTECODE = "1"

$scriptPath = Join-Path $PSScriptRoot "run_public_bridge_exports.ps1"
powershell -ExecutionPolicy Bypass -File $scriptPath
if ($LASTEXITCODE -ne 0) { throw "run_public_bridge_exports.ps1 failed with exit code $LASTEXITCODE." }

Write-Output "Public bridge reconstruction completed."
