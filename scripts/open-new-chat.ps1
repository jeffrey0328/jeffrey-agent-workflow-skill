<#
.SYNOPSIS
  Pre-fill a prompt into a new Cursor chat through the prompt deeplink, and record the launch time.

.DESCRIPTION
  Builds cursor://anysphere.cursor-deeplink/prompt?text=<encoded> and launches it.
  The app only pre-fills the chat box in the focused window. The user still has to
  open a NEW chat first, pick the model, and press send. The link cannot set the
  model and cannot send by itself.

  Run this script ONCE per chat. Do not re-send the link if the app shows
  "Another instance of Cursor is running but not responding": the first launch was
  handed to the busy main instance. Close the dialog and wait.

  The launch time is written to $env:TEMP\cursor-new-chat-launch.txt (UTC, ISO 8601).
  watch-new-chat.ps1 reads it and finds chats created after that time, so the watcher
  can start after the user has created the chat.

.PARAMETER Prompt
  Prompt text (any language). Use -PromptFile for long text.

.PARAMETER PromptFile
  UTF-8 file holding the prompt text.

.PARAMETER PrintOnly
  Print the link instead of launching it (no launch time is recorded).
#>
param(
  [string]$Prompt,
  [string]$PromptFile,
  [switch]$PrintOnly
)

$ErrorActionPreference = 'Stop'

if ($PromptFile) { $Prompt = [IO.File]::ReadAllText($PromptFile, [Text.Encoding]::UTF8) }
if (-not $Prompt) { throw 'Give -Prompt or -PromptFile.' }

$link = 'cursor://anysphere.cursor-deeplink/prompt?text=' + [uri]::EscapeDataString($Prompt.Trim())
if ($link.Length -gt 8000) { throw "Link is $($link.Length) chars; keep it under 8000. Put the long text in a file and prompt the chat to read that file." }

if ($PrintOnly) { $link; return }

$stamp = Join-Path $env:TEMP 'cursor-new-chat-launch.txt'
[IO.File]::WriteAllText($stamp, [DateTime]::UtcNow.ToString('o'))
Start-Process $link
"LAUNCHED length=$($link.Length) at=$([DateTime]::UtcNow.ToString('o'))"
