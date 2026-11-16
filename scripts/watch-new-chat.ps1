<#
.SYNOPSIS
  Wait for a new agent app chat and report when it ends its turn.

.DESCRIPTION
  Takes a baseline of the folders in the transcripts directory, then waits for a
  folder that is not in the baseline and is not the current chat. Then waits for
  the last transcript line to be of type turn_ended and stops.

  The transcript is written in batches and can stay quiet for many minutes while
  the chat works, so a quiet period means nothing. The only end signal is
  turn_ended. There is no stall timeout; stop the script yourself if you give up.
  TURN_ENDED says the chat stopped, not that the task worked; verify the result.

  Events (one per line):
    WATCHING baseline=<n>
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
#>
param(
  [Parameter(Mandatory)][string]$TranscriptsDir,
  [string]$SelfId = '',
  [string]$ChatId = ''
)

$ErrorActionPreference = 'Stop'
$base = @(Get-ChildItem $TranscriptsDir -Directory | ForEach-Object Name)
"WATCHING baseline=$($base.Count)"

$id = $ChatId
$lastSize = -1
while ($true) {
  Start-Sleep -Seconds 5
  if (-not $id) {
    $new = Get-ChildItem $TranscriptsDir -Directory |
      Where-Object { $_.Name -notin $base -and $_.Name -ne $SelfId } |
      Select-Object -First 1
    if ($new) { $id = $new.Name; "NEW_CHAT $id" }
    continue
  }
  $f = Get-ChildItem (Join-Path $TranscriptsDir $id) -Recurse -File -Filter *.jsonl | Select-Object -First 1
  if (-not $f) { continue }
  if ($f.Length -eq $lastSize) { continue }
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
