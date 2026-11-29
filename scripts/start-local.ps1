param([int]$Port = 8081)
. (Join-Path $PSScriptRoot 'local-paths.ps1')

$python = Join-Path $projectRoot '.venv\Scripts\python.exe'
if (-not (Test-Path -LiteralPath $python)) {
    throw 'Run prepare-local.cmd once with internet access first.'
}
Write-Host "Open http://127.0.0.1:$Port in your browser. Keep this window open while using the app."
Write-Host "Local data: $projectRoot\.user"
# Deliberately invoke the installed interpreter directly; no uv, pip or downloads.
& $python -m beaverhabits.local --port $Port
if ($LASTEXITCODE -ne 0) { throw 'The local server stopped. See the error above.' }
