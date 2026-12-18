# opencode specification

opencode-specific tool bindings and runtime behavior for `jeffrey-agent-workflow-skill`. Every fact below names where it was read (source file in the opencode repository, or an observation on this machine) and the date it was read: source facts 2026-12-11, machine observations re-checked 2026-12-15. A fact with no such mark is not recorded here.

## Asking the user

- The question card is the `question` tool. It takes a `questions` array; each question has `question`, a short `header`, `options` (each a `label` and a `description`) and optional `multiple`. A "Type your own answer" option is added automatically, so no free-form option is listed. Source: the tool's own definition in the session.

## Paths

- Global skills: `~/.blackbean/skills/<id>/SKILL.md` (observed 2026-12-15: this skill's folder lives under that directory on this machine). A skill's frontmatter carries `name` and `description`. Source: `packages/core/src/plugin/skill/extend.md` § Skill.
- Global config: `~/.blackbean/opencode.json` (observed 2026-12-15: the file exists on this machine). Global instructions: `~/.blackbean/AGENTS.md` (source: `extend.md`; present on this machine, observed 2026-12-18: it carries the start-of-conversation bind line below); project instructions: `AGENTS.md` where the guidance applies. Source: `extend.md` § Instructions.
- Plugins are listed in the config's `plugins` entries, as a package name, a directory or an object with `package` and `options`. Source: `extend.md` § Plugin; observed in `opencode.json`.
- The pre-2026-12-15 root `~/.config/opencode` is legacy and unused (the root moved to `~/.blackbean` on 2026-12-15); global paths belong under `~/.blackbean`. Data lives in `~/.blackbean/data` and cache in `~/.blackbean/cache` (observed 2026-12-16); the old data root `~/.local/share/opencode` and cache root `~/.cache/opencode` were migrated and removed on 2026-12-16.

## Start of conversation binding

- `~/.blackbean/AGENTS.md` carries one line that every conversation reads before its first action: "Every conversation: before your first action, load the `jeffrey-agent-workflow-skill` skill; before using any other skill, sync its checkout first." That line is this skill's install bind point for the always-on rule; a host that does not inject this file falls back to the skill description alone. Observed 2026-12-18.
- The sync runs as `python scripts/preflight.py --agent opencode --skill <skill dir> [--project <dir>]`, before acting on the returned skill text (`references/startup-and-layout.md` § Start of conversation).

## Agent shape and model pinning

- opencode is not role-based. A chat holds one model and agent; other work runs as a child session through the `subagent` tool.
- The `subagent` tool takes `agent`, `prompt`, `description`, an optional `sessionID` (continue an existing child) and an optional `model`, written `providerID/modelID` or `providerID/modelID#variant`. Source: `packages/core/src/tool/plugin/subagent.ts`, the input schema.
- The model is checked: it must parse as `providerID/modelID[#variant]`, be an available chat model (image, video and decision models are refused), and the variant, if named, must exist for it; each failure is a tool error. Source: `subagent.ts`, `resolveModelRef`.
- The child's model is the explicit `model`, else the agent's configured model, else the parent's. A child is created with `parentID` set to the calling session. Source: `subagent.ts`, the `override ?? agent.model ?? parent.model` line and the `sessions.create` call.
- The tool's own text says to set `model` only when the user explicitly asks for a model. A tier value in the user's tier file is the user's explicit choice (`references/tier-models.md` § Values); the tool text is recorded here so the reading is the user's to overrule.
- Status: verified by a live run on 2026-12-11. A child started with `model: "openrouter/meta/muse-ember-1.1:free"` from a session running another model was stored with `parent_id` set to the caller, `agent` `explore`, and `model` `{"id":"meta/muse-ember-1.1:free","providerID":"openrouter"}`; its assistant message carries the same model. Read from `~/.blackbean/data/opencode.db` (before 2026-12-16 `~/.local/share/opencode/opencode.db`), tables `session_v2` and `session_message`. Way 2 of `references/tier-models.md` § Switching models is therefore available.
- A child's `directory` equals its parent's in that database (same run), so children share the caller's working tree: a batch runs only on pieces that touch disjoint files.

## Model pool

- The pool is read with the models lookup the `subagent` tool names ("look the model up with the models tool, filtering to your own provider first"). Source: `subagent.ts`, the `model` parameter description. In Code Mode it is the model search under `tools.opencode`, whose namespace description reads "searching the available models".
- `tools.opencode.models` takes `query`, `provider`, `type` (`chat` by default, or `image`, `video`), `all`, `limit` and `offset`, and lists each provider's models with the `id` already carrying the provider prefix (observed: `openrouter/meta/muse-ember-1.1:free` under provider `openrouter`). Read 2026-12-11.
- A tier value for `run: agent` is that `id` as listed, with `#variant` appended when a variant is named (variants are listed per model); the live run above used exactly this form.
- The provider separator for C5 (`references/tier-models.md` § Pre-dispatch checks) is `/`: a pool id splits at the first `/` into provider and model, the `providerID/modelID` form recorded above (source: `subagent.ts` input schema; observed in the pool 2026-12-11). Run `tier_check.py` with `--provider-sep /`. Recorded 2026-12-15.

## Tier configuration files

- The global tier file is `tier-models.json` in this skill's folder, on the branch that carries this spec. It holds only the tier mapping that `references/tier-models.md` defines; its values are the user's picks and are never written from this spec.
- A project override is `.opencode/tier-models.json` in the project, on the project's `opencode/main`. `.opencode/` is the project-level directory opencode reads for its own configuration (`packages/core/src/plugin/skill/extend.md`, § Skill and § Plugin).
- Neither file exists yet; a missing file follows `references/tier-models.md` § Pre-dispatch checks (C1).

## New-chat delegation (`references/delegate-new-chat.md`)

- Opening: the desktop app handles `opencode://new-session?directory=<folder>&prompt=<text>`. It opens the folder as a project in a new session with the prompt typed in and not sent; the app shows the folder and opens it once the user accepts. The link carries no model, so the user picks the model in the app before sending. Source: `packages/app/src/shell/deep-links/machine.ts`, the header comment and `parseDeepLink`.
- The `opencode` protocol is registered on this machine to `OpenCode.exe "%1"` (observed in `HKCU\Software\Classes\opencode`). Launching a link from a shell has not been run here.
- Because opening only pre-fills, the user creates the chat, picks the model and sends; handoff and watching start after the user confirms (`references/delegate-new-chat.md` § Agent-specific procedure).
- Finding the new session: list sessions (`GET /api/session`, `session.list`) with the project `directory` filter and `order=desc`, and take the one whose `time.created` is after the opening time. Source: `packages/protocol/src/groups/session.ts`, `SessionsQuery`; `packages/schema/src/session.ts`, `time.created` and `order`.
- Watching to the end of a turn: the session's `session.execution.succeeded`, `session.execution.failed` and `session.execution.interrupted` events, or `POST /api/experimental/session/:sessionID/wait`, which is experimental and may change. Source: `packages/schema/src/session-event.ts`; `session.ts`, the `session.prompt` description and `session.wait`.
- Server address and credential: `opencode service status` and `opencode service get password`. Source: `AGENTS.md` § Live TUI Testing in the opencode repository. The `opencode` command is not on this machine's PATH in a shell; the CLI is at `%LOCALAPPDATA%\Programs\ai.opencode.desktop\resources\opencode-cli.exe` (observed 2026-12-11). Running it was not tried.
- Handoff plans directory: the project's own rules decide it; with none, `.opencode/plans/` in the project (the user's choice, 2026-12-11; opencode itself defines no plans directory, none found in `packages/core/src`).
- When the app cannot be driven (no desktop app, no link handler), write the prompt to a file and give the user its path, as the shared procedure says.

## Archiving a task chat

- After the pull request is merged, archive the task chat with `PATCH /api/session/:sessionID` and the body `{ "archived": true }`; `false` restores it, and repeating the current state does nothing. Source: `session.ts`, `session.update`.

## Proxy environment

- No code under `packages/core/src` sets `HTTP_PROXY` or `HTTPS_PROXY` for shell runs; the only reader found is a websocket option (`packages/core/src/effect/websocket-constructor/options.ts`). opencode therefore injects nothing: an external-CLI run keeps whatever the session inherited (`references/external-cli-dispatch.md` § Proxy env).
- Observed 2026-12-15: `~/.blackbean/service.json` has an `env` entry with `HTTPS_PROXY`. What reads it was not traced.
