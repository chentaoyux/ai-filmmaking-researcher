$ErrorActionPreference = 'Stop'
$RepoRoot = Split-Path -Parent $PSScriptRoot
$prevUtf8 = $env:PYTHONUTF8
try {
  $env:PYTHONUTF8 = '1'
  & uv run --project $RepoRoot ai-research @args
  if ($LASTEXITCODE) { exit $LASTEXITCODE }
} finally {
  $env:PYTHONUTF8 = $prevUtf8
}
