<#
.SYNOPSIS
  Create a new Cursor chat programmatically through the cursor-customize autochat
  HTTP API: new chat + model + prompt + send, no GUI, no manual clicks.

.DESCRIPTION
  Requires the cursor-customize mod applied to the running Cursor install
  (repo: https://github.com/jeffrey0328/cursor-customize, scripts/apply.ps1).
  Reads host/port/token from %USERPROFILE%\.cursor-customize\api.json and calls
  POST /chat/create. The chat is created in the window the bridge extension
  runs in, on that window's workspace.

  API only — there is no deeplink fallback. If the API is unreachable the script
  fails; tell Jeffrey to re-run the mod's apply.ps1 and restart Cursor, then retry.

  The launch time is written to $env:TEMP\cursor-new-chat-launch.txt (UTC ISO
  8601), so watch-new-chat.ps1 works unchanged.

.PARAMETER Prompt
  Prompt text (any language). Use -PromptFile for long text.

.PARAMETER PromptFile
  UTF-8 file holding the prompt text.

.PARAMETER ModelName
  Explicit model for the new chat (e.g. qwen4-max). Overrides -Tier.
  Omit both to keep the window's current default.

.PARAMETER Tier
  Task tier: pure | advanced. Resolved through the tier map: a project-level
  .cursor-customize/tier-models.json overrides the skill default
  scripts/tier-models.json, per tier key. Ignored when -ModelName is given.

.PARAMETER ProjectRoot
  Project root holding .cursor-customize/tier-models.json. Defaults to the
  current directory. Only affects tier resolution.

.PARAMETER NoSend
  Create and pre-fill only; do not submit.

.PARAMETER Mode
  Unified mode: agent (default) | chat | edit.

.OUTPUTS
  CREATED composerId=<id> model=<name> sent=<true|false> window=<id>
#>
param(
  [string]$Prompt,
  [string]$PromptFile,
  [string]$ModelName = '',
  [ValidateSet('', 'pure', 'advanced')][string]$Tier = '',
  [string]$ProjectRoot = '',
  [switch]$NoSend,
  [string]$Mode = 'agent'
)

$ErrorActionPreference = 'Stop'

if ($PromptFile) { $Prompt = [IO.File]::ReadAllText($PromptFile, [Text.Encoding]::UTF8) }
if (-not $Prompt) { throw 'Give -Prompt or -PromptFile.' }
$Prompt = $Prompt.Trim()

if (-not $ModelName -and $Tier) {
  # Default map: the skill's tier-models.json. Project override wins per key.
  $mapFile = Join-Path $PSScriptRoot 'tier-models.json'
  if (-not (Test-Path $mapFile)) { throw "Tier map not found: $mapFile" }
  $map = Get-Content $mapFile -Raw | ConvertFrom-Json
  if (-not $ProjectRoot) { $ProjectRoot = (Get-Location).Path }
  $projFile = Join-Path $ProjectRoot '.cursor-customize\tier-models.json'
  $source = $mapFile
  if (Test-Path $projFile) {
    $proj = Get-Content $projFile -Raw | ConvertFrom-Json
    if ($proj.$Tier) { $map.$Tier = $proj.$Tier; $source = $projFile }
  }
  $ModelName = $map.$Tier
  if (-not $ModelName) { throw "Tier '$Tier' has no model in $mapFile (or project override $projFile)" }
  Write-Host "Tier '$Tier' -> $ModelName (from $source)"
}

$infoFile = Join-Path $env:USERPROFILE '.cursor-customize\api.json'
$api = $null
if (Test-Path $infoFile) {
  try { $api = Get-Content $infoFile -Raw | ConvertFrom-Json } catch { $api = $null }
}
if (-not $api -or -not $api.port -or -not $api.token) {
  throw "autochat API info not found: $infoFile. Is Cursor running with the cursor-customize mod applied? Re-run the mod's scripts/apply.ps1 and restart Cursor, then retry."
}

$body = @{ text = $Prompt; mode = $Mode; autoSubmit = (-not $NoSend); focus = $true }
if ($ModelName) { $body.modelName = $ModelName }
$json = $body | ConvertTo-Json -Depth 8
$bytes = [Text.Encoding]::UTF8.GetBytes($json)

$stamp = Join-Path $env:TEMP 'cursor-new-chat-launch.txt'
[IO.File]::WriteAllText($stamp, [DateTime]::UtcNow.ToString('o'))

$resp = Invoke-RestMethod -Uri "http://$($api.host):$($api.port)/chat/create" -Method Post `
  -Headers @{ Authorization = "Bearer $($api.token)" } `
  -ContentType 'application/json; charset=utf-8' -Body $bytes -TimeoutSec 60
if (-not $resp.ok) { throw "API returned not-ok: $($resp | ConvertTo-Json -Depth 5 -Compress)" }
$r = $resp.result
"CREATED composerId=$($r.composerId) model=$($r.modelName) sent=$($r.submitted) window=$($r.windowId)"
