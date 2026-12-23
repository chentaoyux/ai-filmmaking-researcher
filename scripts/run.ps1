$ErrorActionPreference = 'Stop'
$RepoRoot = Split-Path -Parent $PSScriptRoot
$prevUtf8 = $env:PYTHONUTF8
$prevCache = $env:UV_CACHE_DIR
$prevBrowsers = $env:PLAYWRIGHT_BROWSERS_PATH
try {
  $env:PYTHONUTF8 = '1'
  if (-not $env:UV_CACHE_DIR) { $env:UV_CACHE_DIR = Join-Path $RepoRoot '.uv-cache' }
  if (-not $env:PLAYWRIGHT_BROWSERS_PATH) { $env:PLAYWRIGHT_BROWSERS_PATH = Join-Path $RepoRoot '.deps/playwright' }
  & uv run --locked --project $RepoRoot ai-research @args
  if ($LASTEXITCODE) { exit $LASTEXITCODE }
} finally {
  $env:PYTHONUTF8 = $prevUtf8
  $env:UV_CACHE_DIR = $prevCache
  $env:PLAYWRIGHT_BROWSERS_PATH = $prevBrowsers
}
