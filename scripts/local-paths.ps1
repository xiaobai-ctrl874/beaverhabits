$ErrorActionPreference = 'Stop'
$projectRoot = Split-Path -Parent $PSScriptRoot
if ([IO.Path]::GetPathRoot($projectRoot) -ne 'E:\') {
    throw 'Place this project on E: before running the local scripts.'
}
Set-Location -LiteralPath $projectRoot
$runtimeRoot = Join-Path $projectRoot '.runtime'
$env:TEMP = Join-Path $runtimeRoot 'tmp'
$env:TMP = $env:TEMP
$env:UV_CACHE_DIR = Join-Path $runtimeRoot 'cache\uv'
$env:UV_PYTHON_INSTALL_DIR = Join-Path $runtimeRoot 'python'
$env:UV_TOOL_DIR = Join-Path $runtimeRoot 'tools'
$env:UV_TOOL_BIN_DIR = Join-Path $runtimeRoot 'bin'
$env:UV_PYTHON_BIN_DIR = Join-Path $runtimeRoot 'bin'
$env:UV_PROJECT_ENVIRONMENT = Join-Path $projectRoot '.venv'
$env:PIP_CACHE_DIR = Join-Path $runtimeRoot 'cache\pip'
$env:XDG_CACHE_HOME = Join-Path $runtimeRoot 'cache'
$env:NICEGUI_STORAGE_PATH = Join-Path $projectRoot '.user\.nicegui'
New-Item -ItemType Directory -Force -Path $env:TEMP,$env:UV_CACHE_DIR,$env:PIP_CACHE_DIR | Out-Null
