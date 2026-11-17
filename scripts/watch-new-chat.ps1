<#
.SYNOPSIS
  Wait for a new Cursor chat and report when it ends its turn.

.DESCRIPTION
  Finds the new chat, then waits for the last transcript line to be of type
  turn_ended and stops.

  How the new chat is found (first match wins):
    -ChatId           watch that existing chat folder.
    launch stamp      $env:TEMP\cursor-new-chat-launch.txt written by open-new-chat.ps1:
                      the new chat is a folder created after that time (minus 10 s).
                      Use this when the user has already created the chat, or will.
    baseline          otherwise take a baseline of the folders now and wait for a new one.
  The current chat (-SelfId) is always excluded.

  The transcript is written in batches and can stay quiet for many minutes while
  the chat works, so a quiet period means nothing. The only end signal is
  turn_ended. There is no stall timeout; stop the script yourself if you give up.
  TURN_ENDED says the chat stopped, not that the task worked; verify the result.

  Events (one per line):
    WATCHING mode=<launch|baseline> ...
    NEW_CHAT <id>
    ACTIVE lines=<n> size=<bytes>
    TURN_ENDED <status> <id>

.PARAMETER TranscriptsDir
  The project's agent-transcripts folder, for example
  $env:USERPROFILE\.cursor\projects\<project>\agent-transcripts

.PARAMETER SelfId
  The current chat's id (its folder name). Excluded from detection.

.PARAMETER ChatId
  Skip detection and watch this existing chat folder.

.PARAMETER IgnoreStamp
  Ignore the launch stamp and use the baseline mode.
#>
param(
  [Parameter(Mandatory)][string]$TranscriptsDir,
  [string]$SelfId = '',
  [string]$ChatId = '',
  [switch]$IgnoreStamp
)

$ErrorActionPreference = 'Stop'
$stampFile = Join-Path $env:TEMP 'cursor-new-chat-launch.txt'
$since = $null
$base = @()

if (-not $ChatId) {
  if (-not $IgnoreStamp -and (Test-Path $stampFile)) {
    $since = ([DateTime]::Parse((Get-Content $stampFile -Raw).Trim(), $null, 'RoundtripKind')).ToUniversalTime().AddSeconds(-10)
    "WATCHING mode=launch since=$($since.ToString('o'))"
  } else {
    $base = @(Get-ChildItem $TranscriptsDir -Directory | ForEach-Object Name)
    "WATCHING mode=baseline baseline=$($base.Count)"
  }
} else {
  "WATCHING mode=chat id=$ChatId"
}

$id = $ChatId
$lastSize = -1
while ($true) {
  if (-not $id) {
    $new = Get-ChildItem $TranscriptsDir -Directory |
      Where-Object {
        $_.Name -ne $SelfId -and
        ( ($since -and $_.CreationTimeUtc -ge $since) -or (-not $since -and $_.Name -notin $base) )
      } |
      Sort-Object CreationTimeUtc |
      Select-Object -First 1
    if ($new) { $id = $new.Name; "NEW_CHAT $id" } else { Start-Sleep -Seconds 5; continue }
  }
  $f = Get-ChildItem (Join-Path $TranscriptsDir $id) -Recurse -File -Filter *.jsonl | Select-Object -First 1
  if (-not $f) { Start-Sleep -Seconds 5; continue }
  if ($f.Length -ne $lastSize) {
    $lastSize = $f.Length
    $all = Get-Content $f.FullName
    "ACTIVE lines=$($all.Count) size=$($f.Length)"
    $last = $all | Select-Object -Last 1
    if ($last -match '"type":"turn_ended"') {
      $status = if ($last -match '"status":"(\w+)"') { $Matches[1] } else { 'unknown' }
      "TURN_ENDED $status $id"
      break
    }
  }
  Start-Sleep -Seconds 5
}
