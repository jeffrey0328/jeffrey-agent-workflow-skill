<#
.SYNOPSIS
  Pre-fill a prompt into the agent app chat through the prompt deeplink.

.DESCRIPTION
  Builds cursor://anysphere.cursor-deeplink/prompt?text=<encoded> and launches it.
  The app only pre-fills the chat box in the focused window. The user still has to
  open a NEW chat first, pick the model, and press send. The link cannot set the
  model and cannot send by itself.

.PARAMETER Prompt
  Prompt text (any language). Use -PromptFile for long text.

.PARAMETER PromptFile
  UTF-8 file holding the prompt text.

.PARAMETER PrintOnly
  Print the link instead of launching it.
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
Start-Process $link
"LAUNCHED length=$($link.Length)"
