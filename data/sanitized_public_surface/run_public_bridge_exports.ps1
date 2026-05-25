param()

$ErrorActionPreference = "Stop"

$bundleDir = $PSScriptRoot
$reconDir = Join-Path $bundleDir "reconstructed"
$verificationNote = Join-Path $bundleDir "verification_note.md"
$env:PYTHONDONTWRITEBYTECODE = "1"
New-Item -ItemType Directory -Force -Path $reconDir | Out-Null
if (Test-Path $verificationNote) {
  Remove-Item -LiteralPath $verificationNote -Force
}

& python (Join-Path $bundleDir "export_offline_tables.py") `
  --artifacts-dir (Join-Path $bundleDir "artifacts") `
  --output-json (Join-Path $reconDir "offline_tables.reconstructed.json") `
  --output-table1-md (Join-Path $reconDir "table1_offline_main.reconstructed.md") `
  --output-table2-md (Join-Path $reconDir "table2_subgroup.reconstructed.md")
if ($LASTEXITCODE -ne 0) { throw "export_offline_tables.py failed with exit code $LASTEXITCODE." }

& python (Join-Path $bundleDir "reconstruct_online_tables.py") `
  --artifact-dir (Join-Path $bundleDir "artifacts") `
  --output-dir $reconDir
if ($LASTEXITCODE -ne 0) { throw "reconstruct_online_tables.py failed with exit code $LASTEXITCODE." }

& python (Join-Path $bundleDir "verify_public_bridge_bundle.py")
if ($LASTEXITCODE -ne 0) { throw "verify_public_bridge_bundle.py failed with exit code $LASTEXITCODE." }

& python (Join-Path $bundleDir "table5_boundary_verify_20260509.py")
if ($LASTEXITCODE -ne 0) { throw "table5_boundary_verify_20260509.py failed with exit code $LASTEXITCODE." }

if (-not (Test-Path $verificationNote)) {
  throw "verification_note.md was not generated."
}

Write-Output "Public bridge bundle reconstruction completed."
