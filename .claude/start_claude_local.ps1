$ErrorActionPreference = 'Stop'
. "$PSScriptRoot\lmstudio.env.ps1"

if (-not $env:LMSTUDIO_BASE_URL) {
    $env:LMSTUDIO_BASE_URL = 'http://localhost:1234'
}
if (-not $env:LMSTUDIO_MODEL -or $env:LMSTUDIO_MODEL -eq 'replace-with-loaded-model-id') {
    throw "Set LMSTUDIO_MODEL in .claude\lmstudio.env.ps1 to the model ID loaded in LM Studio."
}

$env:ANTHROPIC_BASE_URL = $env:LMSTUDIO_BASE_URL
$env:ANTHROPIC_AUTH_TOKEN = 'lmstudio'
$env:CLAUDE_CODE_ATTRIBUTION_HEADER = '0'
$env:ANTHROPIC_MODEL = $env:LMSTUDIO_MODEL

Set-Location (Split-Path -Parent $PSScriptRoot)
claude --model $env:LMSTUDIO_MODEL
