param([string]$Python = 'python')
. (Join-Path $PSScriptRoot 'local-paths.ps1')

$toolsTarget = Join-Path $runtimeRoot 'bootstrap'
$uv = Join-Path $toolsTarget 'bin\uv.exe'
if (-not (Test-Path -LiteralPath $uv)) {
    & $Python -m pip install uv --target $toolsTarget --cache-dir $env:PIP_CACHE_DIR --disable-pip-version-check --no-warn-script-location
    if ($LASTEXITCODE -ne 0) { throw 'Unable to prepare uv. Check Python and internet access.' }
}
# A managed interpreter is stored under E:, independent of the system Python.
& $uv python install 3.13 --no-bin --no-registry
if ($LASTEXITCODE -ne 0) { throw 'Unable to download the local Python runtime.' }
& $uv sync --locked --no-dev --python 3.13 --managed-python
if ($LASTEXITCODE -ne 0) { throw 'Unable to install dependencies.' }
Write-Host 'Ready. Daily use: double-click start-local.cmd. Internet is no longer required.'
