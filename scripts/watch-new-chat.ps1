<#
.SYNOPSIS
  Wait for a delegated chat and report when it ends its turn.

.DESCRIPTION
  Finds the delegated chat, then waits until its turn finishes and stops.

  How the target chat is found (first match wins):
    -ChatId           watch that exact chat id (recommended: pass composerId
                      printed by open-new-chat.ps1).
    launch metadata   $env:TEMP\cursor-new-chat-launch.json written by
                      open-new-chat.ps1 (exact composerId + bridge port), or
                      $env:TEMP\cursor-new-chat-launch.txt timestamp scan.
    baseline          otherwise take a baseline of folders now and wait for a new one.
  The current chat (-SelfId) is always excluded.

  Completion is tracked from two sources:
    1. Primary: the chat's top-level transcript .jsonl ending with "type":"turn_ended".
    2. Live bridge fallback: GET /chat/status?composerId=<id> (or GET /chat/list on
       v0.1.0). When the bridge confirms the turn settled (no longer generating), the
       watcher gives the transcript a brief flush window (~8 s) and still emits
       TURN_ENDED even if disk transcript writing was skipped or aborted early.

  The transcript is written in batches and can stay quiet for many minutes while
  the chat works or waits for approval, so a quiet period alone means nothing.
  TURN_ENDED says the chat stopped, not that the task worked; verify the result.

  Events (one per line, flushed immediately):
    WATCHING mode=<chat|launch|baseline> ...
    NEW_CHAT <id>
    ACTIVE lines=<n> size=<bytes>
    TURN_ENDED <status> <id>

.PARAMETER TranscriptsDir
  The project's agent-transcripts folder, for example
  $env:USERPROFILE\.cursor\projects\<project>\agent-transcripts

.PARAMETER SelfId
  The current chat's id. Excluded from detection.

.PARAMETER ChatId
  Skip detection and watch this exact chat id.

.PARAMETER ProjectRoot
  Optional project root used to resolve the matching window bridge for live status.

.PARAMETER IgnoreStamp
  Ignore the launch stamp files and use baseline mode.
#>
param(
  [Parameter(Mandatory)][string]$TranscriptsDir,
  [string]$SelfId = '',
  [string]$ChatId = '',
  [string]$ProjectRoot = '',
  [switch]$IgnoreStamp
)

$ErrorActionPreference = 'Stop'

function Emit-Line([string]$Text) {
  [Console]::Out.WriteLine($Text)
  [Console]::Out.Flush()
}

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

function Resolve-BridgeClient([int]$PreferredPort, [string]$TargetRoot) {
  $cfgDir = Join-Path $env:USERPROFILE '.cursor-customize'
  $winDir = Join-Path $cfgDir 'windows'
  $infoFile = Join-Path $cfgDir 'api.json'
  $candidates = @()
  if (Test-Path $winDir) {
    foreach ($f in Get-ChildItem $winDir -Filter 'bridge-*.json' -File -ErrorAction SilentlyContinue) {
      try {
        $j = Get-Content $f.FullName -Raw | ConvertFrom-Json
        if ($j.port -and $j.token -and (-not $j.pid -or (Test-PidAlive ([int]$j.pid)))) {
          $candidates += $j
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
  if ($PreferredPort -gt 0) {
    $byPort = $candidates | Where-Object { [int]$_.port -eq $PreferredPort } | Select-Object -First 1
    if ($byPort) { return $byPort }
  }
  if ($TargetRoot) {
    $want = Normalize-FsPath $TargetRoot
    foreach ($c in $candidates) {
      $folders = @($c.workspaceFolders) | Where-Object { $_ } | ForEach-Object { Normalize-FsPath $_ }
      if ($folders -contains $want) { return $c }
    }
  }
  return ($candidates | Select-Object -First 1)
}

function Find-PrimaryTranscript([string]$RootDir, [string]$TargetId) {
  if (-not $TargetId -or -not (Test-Path $RootDir)) { return $null }
  $chatDir = Join-Path $RootDir $TargetId
  if (Test-Path $chatDir) {
    $exact = Join-Path $chatDir "$TargetId.jsonl"
    if (Test-Path $exact) { return Get-Item $exact -ErrorAction SilentlyContinue }
    # Direct files in <chatDir> only — do NOT recurse into <chatDir>\subagents\*.jsonl
    $direct = Get-ChildItem $chatDir -File -Filter '*.jsonl' -ErrorAction SilentlyContinue | Select-Object -First 1
    if ($direct) { return $direct }
  }
  $legacyFlat = Join-Path $RootDir "$TargetId.jsonl"
  if (Test-Path $legacyFlat) { return Get-Item $legacyFlat -ErrorAction SilentlyContinue }
  return $null
}

$stampTxt = Join-Path $env:TEMP 'cursor-new-chat-launch.txt'
$stampJson = Join-Path $env:TEMP 'cursor-new-chat-launch.json'
$since = $null
$base = @()
$preferredPort = 0

if (-not $IgnoreStamp -and (Test-Path $stampJson)) {
  try {
    $meta = Get-Content $stampJson -Raw | ConvertFrom-Json
    if ($meta.port) { $preferredPort = [int]$meta.port }
    if (-not $ProjectRoot -and $meta.projectRoot) { $ProjectRoot = [string]$meta.projectRoot }
    if (-not $ChatId -and $meta.composerId -and $meta.composerId -ne $SelfId) {
      $launchedAt = ([DateTime]::Parse([string]$meta.launchedAtUtc, $null, 'RoundtripKind')).ToUniversalTime()
      if (([DateTime]::UtcNow - $launchedAt).TotalHours -lt 2) {
        $ChatId = [string]$meta.composerId
        $since = $launchedAt.AddSeconds(-10)
        Emit-Line "WATCHING mode=launch id=$ChatId since=$($since.ToString('o'))"
      }
    }
  } catch {}
}

$emittedWatching = ($ChatId -and $null -ne $since)
if (-not $emittedWatching) {
  if ($ChatId) {
    Emit-Line "WATCHING mode=chat id=$ChatId"
  } elseif (-not $IgnoreStamp -and (Test-Path $stampTxt)) {
    $since = ([DateTime]::Parse((Get-Content $stampTxt -Raw).Trim(), $null, 'RoundtripKind')).ToUniversalTime().AddSeconds(-10)
    Emit-Line "WATCHING mode=launch since=$($since.ToString('o'))"
  } else {
    if (Test-Path $TranscriptsDir) {
      $base = @(Get-ChildItem $TranscriptsDir -ErrorAction SilentlyContinue | ForEach-Object { $_.BaseName })
    }
    Emit-Line "WATCHING mode=baseline baseline=$($base.Count)"
  }
}

$bridge = Resolve-BridgeClient -PreferredPort $preferredPort -TargetRoot $ProjectRoot
$id = $ChatId
$announcedNewChat = $false
$lastSize = -1
$sawRunning = $false
$settledGracePolls = 0

while ($true) {
  if (-not $id) {
    if (Test-Path $TranscriptsDir) {
      $new = Get-ChildItem $TranscriptsDir -ErrorAction SilentlyContinue |
        Where-Object {
          $candId = if ($_.PSIsContainer) { $_.Name } else { $_.BaseName }
          $candId -ne $SelfId -and
          ( ($since -and $_.CreationTimeUtc -ge $since) -or (-not $since -and $candId -notin $base) )
        } |
        Sort-Object CreationTimeUtc |
        Select-Object -First 1
      if ($new) {
        $id = if ($new.PSIsContainer) { $new.Name } else { $new.BaseName }
        Emit-Line "NEW_CHAT $id"
        $announcedNewChat = $true
      }
    }
    if (-not $id) { Start-Sleep -Seconds 2; continue }
  } elseif (-not $announcedNewChat) {
    Emit-Line "NEW_CHAT $id"
    $announcedNewChat = $true
  }

  # 1. Check transcript .jsonl on disk (primary source).
  $f = Find-PrimaryTranscript -RootDir $TranscriptsDir -TargetId $id
  if ($f) {
    $f.Refresh()
    if ($f.Length -ne $lastSize -and $f.Length -gt 0) {
      $lastSize = $f.Length
      $lines = @([IO.File]::ReadAllLines($f.FullName, [Text.Encoding]::UTF8) | Where-Object { $_.Trim().Length -gt 0 })
      Emit-Line "ACTIVE lines=$($lines.Count) size=$($f.Length)"
      if ($lines.Count -gt 0) {
        $last = $lines[$lines.Count - 1]
        if ($last -match '"type"\s*:\s*"turn_ended"') {
          $status = if ($last -match '"status"\s*:\s*"(\w+)"') { $Matches[1] } else { 'unknown' }
          Emit-Line "TURN_ENDED $status $id"
          break
        }
      }
    }
  }

  # 2. Cross-check live bridge status so turns that settle without flushing a
  #    disk transcript (or after brief flush delay) still notify reliably.
  if (-not $bridge) {
    $bridge = Resolve-BridgeClient -PreferredPort $preferredPort -TargetRoot $ProjectRoot
  }
  if ($bridge) {
    $headers = @{ Authorization = "Bearer $($bridge.token)" }
    $baseUri = "http://$($bridge.host):$($bridge.port)"
    $liveOutcome = $null
    $isGen = $null
    try {
      $stResp = Invoke-RestMethod -Uri ("$baseUri/chat/status?composerId=" + [Uri]::EscapeDataString($id)) `
        -Method Get -Headers $headers -TimeoutSec 4
      if ($stResp.ok -and $stResp.result.exists) {
        $isGen = [bool]$stResp.result.isGenerating
        $liveOutcome = [string]$stResp.result.turnOutcome
      }
    } catch {
      # Fallback for v0.1.0 bridge without /chat/status: use /chat/list.
      try {
        $listResp = Invoke-RestMethod -Uri "$baseUri/chat/list" -Method Get -Headers $headers -TimeoutSec 4
        $cItem = @($listResp.result.composers) | Where-Object { $_.composerId -eq $id } | Select-Object -First 1
        if ($cItem) {
          $isGen = ($cItem.status -eq 'generating')
          if ($isGen) {
            $liveOutcome = 'running'
          } elseif ($cItem.status -eq 'completed') {
            $liveOutcome = 'success'
          } elseif ($cItem.status -eq 'aborted') {
            $liveOutcome = 'aborted'
          }
        }
      } catch {}
    }

    if ($isGen -eq $true) {
      $sawRunning = $true
      $settledGracePolls = 0
    } elseif ($isGen -eq $false -and $liveOutcome -in @('success', 'error', 'aborted')) {
      # Only count as settled once the chat has either been observed running or
      # already produced completed/aborted state. Give disk transcript ~8 s
      # (4 polls * 2 s) to flush its final turn_ended line first.
      $settledGracePolls++
      if ($settledGracePolls -ge 4) {
        Emit-Line "TURN_ENDED $liveOutcome $id"
        break
      }
    }
  }

  Start-Sleep -Seconds 2
}
