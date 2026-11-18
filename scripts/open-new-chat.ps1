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

  Falls back to the old deeplink pre-fill (open-new-chat.ps1 behavior) when the
  API is unreachable, unless -NoFallback is given. Fallback output starts with
  FALLBACK so the caller knows manual create/send is still required.

  The launch time is written to $env:TEMP\cursor-new-chat-launch.txt (UTC ISO
  8601) exactly like open-new-chat.ps1, so watch-new-chat.ps1 works unchanged.

.PARAMETER Prompt
  Prompt text (any language). Use -PromptFile for long text.

.PARAMETER PromptFile
  UTF-8 file holding the prompt text.

.PARAMETER ModelName
  Explicit model for the new chat (e.g. qwen4-max). Overrides -Tier.
  Omit both to keep the window's current default.

.PARAMETER Tier
  Task tier: pure | advanced. Resolved to a model through
  scripts/tier-models.json (the skill's configurable tier map).
  Ignored when -ModelName is given.

.PARAMETER NoSend
  Create and pre-fill only; do not submit.

.PARAMETER Mode
  Unified mode: agent (default) | chat | edit.

.PARAMETER NoFallback
  Fail instead of falling back to the deeplink when the API is unreachable.

.OUTPUTS
  CREATED composerId=<id> model=<name> sent=<true|false>
  or FALLBACK ... (deeplink pre-fill; user must create/send manually)
#>
param(
  [string]$Prompt,
  [string]$PromptFile,
  [string]$ModelName = '',
  [ValidateSet('', 'pure', 'advanced')][string]$Tier = '',
  [switch]$NoSend,
  [string]$Mode = 'agent',
  [switch]$NoFallback
)

$ErrorActionPreference = 'Stop'

if ($PromptFile) { $Prompt = [IO.File]::ReadAllText($PromptFile, [Text.Encoding]::UTF8) }
if (-not $Prompt) { throw 'Give -Prompt or -PromptFile.' }
$Prompt = $Prompt.Trim()

if (-not $ModelName -and $Tier) {
  $mapFile = Join-Path $PSScriptRoot 'tier-models.json'
  if (-not (Test-Path $mapFile)) { throw "Tier map not found: $mapFile" }
  $map = Get-Content $mapFile -Raw | ConvertFrom-Json
  $ModelName = $map.$Tier
  if (-not $ModelName) { throw "Tier '$Tier' has no model in $mapFile" }
}

$infoFile = Join-Path $env:USERPROFILE '.cursor-customize\api.json'
$api = $null
if (Test-Path $infoFile) {
  try { $api = Get-Content $infoFile -Raw | ConvertFrom-Json } catch { $api = $null }
}

function Invoke-DeeplinkFallback {
  param([string]$Text)
  $link = 'cursor://anysphere.cursor-deeplink/prompt?text=' + [uri]::EscapeDataString($Text)
  if ($link.Length -gt 8000) { throw "Fallback link is $($link.Length) chars; keep it under 8000. Put the long text in a file and prompt the chat to read that file." }
  $stamp = Join-Path $env:TEMP 'cursor-new-chat-launch.txt'
  [IO.File]::WriteAllText($stamp, [DateTime]::UtcNow.ToString('o'))
  Start-Process $link
  "FALLBACK deeplink pre-fill only; user must create the chat, pick the model and send. length=$($link.Length)"
}

if (-not $api -or -not $api.port -or -not $api.token) {
  if ($NoFallback) { throw "autochat API info not found: $infoFile. Is Cursor running with the cursor-customize mod applied?" }
  Invoke-DeeplinkFallback -Text $Prompt
  return
}

$body = @{ text = $Prompt; mode = $Mode; autoSubmit = (-not $NoSend); focus = $true }
if ($ModelName) { $body.modelName = $ModelName }
$json = $body | ConvertTo-Json -Depth 8
$bytes = [Text.Encoding]::UTF8.GetBytes($json)

$stamp = Join-Path $env:TEMP 'cursor-new-chat-launch.txt'
[IO.File]::WriteAllText($stamp, [DateTime]::UtcNow.ToString('o'))

try {
  $resp = Invoke-RestMethod -Uri "http://$($api.host):$($api.port)/chat/create" -Method Post `
    -Headers @{ Authorization = "Bearer $($api.token)" } `
    -ContentType 'application/json; charset=utf-8' -Body $bytes -TimeoutSec 60
  if (-not $resp.ok) { throw "API returned not-ok: $($resp | ConvertTo-Json -Depth 5 -Compress)" }
  $r = $resp.result
  "CREATED composerId=$($r.composerId) model=$($r.modelName) sent=$($r.submitted) window=$($r.windowId)"
} catch {
  if ($NoFallback) { throw }
  Write-Warning "autochat API failed ($($_.Exception.Message)); falling back to deeplink pre-fill."
  Invoke-DeeplinkFallback -Text $Prompt
}
