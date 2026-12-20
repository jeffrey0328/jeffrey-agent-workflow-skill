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
- **All tasks that need splitting use `swarm` directly (no `/swarm` required).** For any work split into separate units (parallel subtasks, author + verifier splits, or delegated execution), this spec explicitly instructs the main chat (coordinator) to invoke the `swarm` tool directly rather than waiting for the user to type `/swarm`.
- **Must pin `model` on every `swarm` worker.** Before spawning workers, call `swarm{action: "models"}` to inspect available models and live quota, then confirm the worker model per `references/tier-models.md`. Every `swarm{action: "add"}` call must pass `model` explicitly (an exact model name or display name from `models`) — never omit `model` or rely on inheriting the coordinator's model, even when the confirmed model matches the coordinator's.
- **Swarm dispatch procedure:**
  1. Name the swarm with `swarm{action: "title", title: "..."}`.
  2. Spawn each split unit via `swarm{action: "add", name, brief, model, workspace}`: use `workspace: "share"` (or `"branch"`) for concurrent writers/builders and `workspace: "inherit"` for read-only workers or verifiers. Keep each brief self-contained (scope, forbidden paths, completion criteria).
  3. Wait via `swarm_wait` and read results via `read_board`; the main chat (`advanced`) verifies artifacts and runs checks before accepting.
  4. On quota exhaustion, switch the waiting worker's model via `swarm{action: "model", name, model}` rather than killing and re-adding. Land work from `share`/`branch` workspaces before calling `swarm{action: "kill", name}`.
- **Why `invoke_subagent` is not used for split tasks:** `invoke_subagent` only accepts four tier aliases (`inherit`, `flash_lite`, `flash`, `pro`) without arbitrary model pinning, and `Model: "flash"` has been observed falling back to the parent model (`inherit`). Reserve `invoke_subagent` only for built-in specialist subagents that require it (such as `browser` or `image-generator`).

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
