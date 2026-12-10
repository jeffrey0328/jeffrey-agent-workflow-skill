# Antigravity specification

Antigravity-specific tool bindings and runtime behavior for `jeffrey-agent-workflow-skill`.

## Loading skills

- Antigravity has no separate skill-invocation tool. Reading `SKILL.md` via `read_file` (or attaching it via user `/` or `@` mention) counts as loading the skill.

## Asking the user

- Generic `question-card tool` maps to `ask_question` (`questions` array with `question`, `options`, `is_multi_select`). Batch all open questions for the turn into one `ask_question` call.

## File reading & exploration

- Generic `file-finding / search / file-read tools` map to `read_file` (with `StartLine`/`EndLine` for partial reads) and `run_command` (PowerShell `Get-ChildItem` / `Select-String`).

## Model selection & switching models

- A running chat cannot switch its own model mid-conversation; model selection is set by the user through Antigravity's Model Selection menu when opening a chat.
- `invoke_subagent` supports `Model` pinning with the four enum values `inherit`, `flash_lite`, `flash`, and `pro` (no arbitrary model slug parameter).
- Only when the user explicitly invokes `/swarm`, the `swarm` tool supports pinning workers to specific models listed by `swarm` (`action: "models"`).

## New-chat delegation (`references/delegate-new-chat.md`)

- Antigravity provides no tool or CLI API to programmatically pre-fill/open a new GUI chat or watch another conversation for a turn-end event.
- When work requires a new chat (or a model choice outside `invoke_subagent`), write the Handoff plan to `<appDataDir>/brain/<conversation-id>/scratch/<task>.md` (or a workspace path), tell the user the exact path and target model/tier, and wait for the user to run it or report back.

## Paths & transcripts

- **Global skills directory:** `~/.agents/skills/<skill-name>/`.
- **Global config root:** `~/.gemini/config/` (plugins under `plugins/`, MCP in `mcp_config.json`).
- **Workspace customizations:** `.agents/skills/*/SKILL.md`, `.agents/rules/*.md`, `AGENTS.md`, `GEMINI.md`.
- **Artifacts & transcripts:** `<appDataDir>/brain/<conversation-id>/` and `.system_generated/logs/transcript.jsonl`.

## Terminal sandbox (Windows)

- `run_command` runs in Standard Sandbox Mode (`BypassSandbox: false`) on Windows PowerShell 5.1 (use `;` instead of `&&`/`||`). Try sandboxed first; use `BypassSandbox: true` only when accessing paths outside the active workspace, network, or persistent local servers.
