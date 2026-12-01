<#
.SYNOPSIS
  Create a new chat programmatically through the cursor-customize autochat
  HTTP API: new chat + model + prompt + send, no GUI, no manual clicks.

.DESCRIPTION
  Requires the cursor-customize mod applied to the running install of the
  current agent app (repo: https://github.com/jeffrey0328/cursor-customize,
  scripts/apply.ps1). Resolves the bridge matching -ProjectRoot from
  %USERPROFILE%\.cursor-customize\windows\bridge-*.json (falling back to
  api.json) and calls POST /chat/create.

  POST /chat/create returns as soon as the request is dispatched
  (onDidSendRequest), without waiting for the child chat's turn to finish. If
  an older un-reloaded window times out while waiting for the turn, this script
  queries GET /chat/list before failing so an already-created chat is recovered
  instead of retried.

  API only — there is no deeplink fallback. If the API is unreachable the script
  fails; tell the user to re-run the mod's apply.ps1 and restart the app, then retry.

  Writes $env:TEMP\cursor-new-chat-launch.txt (UTC ISO 8601) and
  $env:TEMP\cursor-new-chat-launch.json (composerId + port + projectRoot, no token)
  for watch-new-chat.ps1.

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
  Project root for both tier resolution and multi-window routing. Defaults to
  the current directory.

.PARAMETER NoSend
  Create and pre-fill only; do not submit.

.PARAMETER AllowAnyWindow
  Dispatch to the most recent active bridge window even if its workspace does
  not match -ProjectRoot.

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
  [switch]$AllowAnyWindow,
  [string]$Mode = 'agent'
)

$ErrorActionPreference = 'Stop'

function Normalize-FsPath([string]$PathText) {
  if (-not $PathText) { return '' }
  try {
    return ([IO.Path]::GetFullPath($PathText)).TrimEnd('\', '/').ToLowerInvariant()
  } catch {
    return $PathText.TrimEnd('\', '/').ToLowerInvariant()
  }
}

function Test-PidAlive([int]$ProcessId) {
  if ($ProcessId -le 0) { return $false }
  return $null -ne (Get-Process -Id $ProcessId -ErrorAction SilentlyContinue)
}

if ($PromptFile) { $Prompt = [IO.File]::ReadAllText($PromptFile, [Text.Encoding]::UTF8) }
if (-not $Prompt) { throw 'Give -Prompt or -PromptFile.' }
$Prompt = $Prompt.Trim()

if (-not $ProjectRoot) { $ProjectRoot = (Get-Location).Path }

if (-not $ModelName -and $Tier) {
  # Default map: the skill's tier-models.json. Project override wins per key.
  $mapFile = Join-Path $PSScriptRoot 'tier-models.json'
  if (-not (Test-Path $mapFile)) { throw "Tier map not found: $mapFile" }
  $map = Get-Content $mapFile -Raw | ConvertFrom-Json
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

$cfgDir = Join-Path $env:USERPROFILE '.cursor-customize'
$winDir = Join-Path $cfgDir 'windows'
$infoFile = Join-Path $cfgDir 'api.json'

$candidates = @()
if (Test-Path $winDir) {
  foreach ($f in Get-ChildItem $winDir -Filter 'bridge-*.json' -File -ErrorAction SilentlyContinue) {
    try {
      $entry = Get-Content $f.FullName -Raw | ConvertFrom-Json
      if ($entry.port -and $entry.token -and (-not $entry.pid -or (Test-PidAlive ([int]$entry.pid)))) {
        $candidates += $entry
      }
    } catch {}
  }
}
if (Test-Path $infoFile) {
  try {
    $fb = Get-Content $infoFile -Raw | ConvertFrom-Json
    if ($fb.port -and $fb.token -and (-not $fb.pid -or (Test-PidAlive ([int]$fb.pid))) -and ($candidates.port -notcontains $fb.port)) {
      $candidates += $fb
    }
  } catch {}
}
if ($candidates.Count -eq 0) {
  throw "autochat API info not found in $cfgDir. Is the app running with the cursor-customize mod applied? Re-run the mod's scripts/apply.ps1 and restart the app, then retry."
}

$wantRoot = Normalize-FsPath $ProjectRoot
$liveBridges = @()
$api = $null
$matchedPing = $null

foreach ($c in ($candidates | Sort-Object { [string]$_.updatedAt } -Descending)) {
  try {
    $ping = Invoke-RestMethod -Uri "http://$($c.host):$($c.port)/ping" -Method Get `
      -Headers @{ Authorization = "Bearer $($c.token)" } -TimeoutSec 5
    if (-not $ping.ok) { continue }
    $folders = @()
    if ($c.workspaceFolders) {
      $folders += @($c.workspaceFolders) | Where-Object { $_ } | ForEach-Object { Normalize-FsPath $_ }
    }
    if ($ping.result.injected.workspace.folders) {
      $folders += @($ping.result.injected.workspace.folders) | Where-Object { $_.path } | ForEach-Object { Normalize-FsPath $_.path }
    }
    $folders = @($folders | Select-Object -Unique)
    $liveBridges += [pscustomobject]@{
      Info    = $c
      Ping    = $ping
      Folders = $folders
    }
    if (-not $api -and $wantRoot -and ($folders -contains $wantRoot)) {
      $api = $c
      $matchedPing = $ping
    }
  } catch {}
}

if ($liveBridges.Count -eq 0) {
  throw "No responsive cursor-customize bridge found among $($candidates.Count) candidate(s) in $cfgDir. Re-run scripts/apply.ps1 and restart the app."
}

if (-not $api) {
  if ($AllowAnyWindow) {
    $api = $liveBridges[0].Info
    $matchedPing = $liveBridges[0].Ping
  } else {
    $openList = ($liveBridges | ForEach-Object {
      $fs = if ($_.Folders.Count -gt 0) { $_.Folders -join ', ' } else { '<empty>' }
      "port=$($_.Info.port) [$fs]"
    }) -join '; '
    throw "No open window matches -ProjectRoot '$ProjectRoot'. Open windows: $openList. Open that project window first via POST /window/open-folder (newWindow=true) or pass -AllowAnyWindow."
  }
}

$headers = @{ Authorization = "Bearer $($api.token)" }
$baseUri = "http://$($api.host):$($api.port)"

# Snapshot existing composerIds before creating so timeout recovery can verify safely.
$beforeIds = @{}
try {
  $beforeList = Invoke-RestMethod -Uri "$baseUri/chat/list" -Method Get -Headers $headers -TimeoutSec 8
  foreach ($comp in @($beforeList.result.composers)) {
    if ($comp.composerId) { $beforeIds[[string]$comp.composerId] = $true }
  }
} catch {}

$body = @{ text = $Prompt; mode = $Mode; autoSubmit = (-not $NoSend); focus = $true }
if ($ModelName) { $body.modelName = $ModelName }
$json = $body | ConvertTo-Json -Depth 8
$bytes = [Text.Encoding]::UTF8.GetBytes($json)

$launchUtc = [DateTime]::UtcNow
$launchEpochMs = [DateTimeOffset]::UtcNow.ToUnixTimeMilliseconds()
$stampTxt = Join-Path $env:TEMP 'cursor-new-chat-launch.txt'
$stampJson = Join-Path $env:TEMP 'cursor-new-chat-launch.json'
[IO.File]::WriteAllText($stampTxt, $launchUtc.ToString('o'))

$r = $null
try {
  $resp = Invoke-RestMethod -Uri "$baseUri/chat/create" -Method Post `
    -Headers $headers -ContentType 'application/json; charset=utf-8' -Body $bytes -TimeoutSec 60
  if (-not $resp.ok) { throw "API returned not-ok: $($resp | ConvertTo-Json -Depth 5 -Compress)" }
  $r = $resp.result
} catch {
  $origErr = $_
  # Before surfacing an error (e.g. client timeout on an un-reloaded v0.1.0 window),
  # check live /chat/list so an already-created chat is recovered instead of duplicated.
  try {
    $afterList = Invoke-RestMethod -Uri "$baseUri/chat/list" -Method Get -Headers $headers -TimeoutSec 8
    $createdComp = @($afterList.result.composers) |
      Where-Object {
        $_.composerId -and (-not $beforeIds.ContainsKey([string]$_.composerId)) -and
        ((-not $_.lastUpdatedAt) -or ([int64]$_.lastUpdatedAt -ge ($launchEpochMs - 5000)))
      } |
      Sort-Object { [int64]($_.lastUpdatedAt) } -Descending |
      Select-Object -First 1
    if ($createdComp) {
      $r = [pscustomobject]@{
        composerId = $createdComp.composerId
        modelName  = if ($createdComp.modelName) { $createdComp.modelName } else { $ModelName }
        submitted  = (-not $NoSend)
        windowId   = $matchedPing.result.injected.windowId
      }
    }
  } catch {}
  if (-not $r) { throw $origErr }
}

$launchMeta = @{
  composerId    = [string]$r.composerId
  launchedAtUtc = $launchUtc.ToString('o')
  host          = [string]$api.host
  port          = [int]$api.port
  projectRoot   = [string]$ProjectRoot
  modelName     = [string]$r.modelName
  sent          = [bool]$r.submitted
  windowId      = $r.windowId
} | ConvertTo-Json -Depth 4
[IO.File]::WriteAllText($stampJson, $launchMeta, [Text.Encoding]::UTF8)

"CREATED composerId=$($r.composerId) model=$($r.modelName) sent=$($r.submitted) window=$($r.windowId)"
