# Cursor spec: opening a new chat

Read this only when the current agent app is Cursor. It is the Cursor part of `references/delegate-new-chat.md` (when to hand work to a new chat, Handoff; Stride task dispatch rules live in the Stride plugin's `/stride-dispatch` command). It lives on the `agent/cursor` branch of this skill repo, with its scripts.

Windows only as written. The scripts are in this skill folder: `<skill dir>/scripts/`.

## One path: the autochat API

`scripts/open-new-chat.ps1` creates the chat, sets the model, fills the prompt and sends it through the cursor-customize mod's local HTTP API — fully programmatic, no manual clicks. `POST /chat/create` returns as soon as the request is dispatched (`onDidSendRequest`), without waiting for the child chat's turn to finish. Each open Cursor window registers its bridge under `%USERPROFILE%\.cursor-customize\windows\bridge-<pid>.json` (with `%USERPROFILE%\.cursor-customize\api.json` kept as single-window fallback), and `-ProjectRoot` routes to the window whose workspace matches. There is no deeplink fallback (removed, Jeffrey 2026-11-18).

The API needs the mod applied and Cursor running. If the script fails, tell Jeffrey to re-run the mod's `scripts/apply.ps1` (repo `https://github.com/jeffrey0328/cursor-customize`) and restart Cursor, then retry once. If it still fails, write the prompt to a file, give Jeffrey the path, and tell him to paste it into a new chat. Never fall back to pre-filling.

## Model selection

The tier→model map is configuration, not prose. Two levels, project wins:

1. **Default**: `scripts/tier-models.json` in this skill folder (`pure`, `advanced`).
2. **Project override**: `<project root>/.cursor-customize/tier-models.json`, same shape. Only the tier keys it defines are overridden; the rest keep the default. The project override takes priority over the skill default (Jeffrey 2026-11-18).

Pass the tier as `-Tier pure|advanced`; the script merges the two files and prints which file the model came from. `-ProjectRoot <dir>` points at the project (defaults to the current directory). `-ModelName <name>` overrides both for one dispatch. Jeffrey changes the defaults by asking the agent to edit the skill's file, and per-project behavior by editing (or asking the agent to create) the project file. Ad-hoc delegation with no tier: omit both to keep the window default, or query `GET /models` from the API info file.

## Steps

1. Write the Handoff first when the task needs one (`references/delegate-new-chat.md` § What each piece does).
2. Run `scripts/open-new-chat.ps1 -PromptFile <handoff-prompt file> -Tier <pure|advanced> -ProjectRoot <project root>` **once**. Long prompts always go through `-PromptFile` (UTF-8). The script creates the chat, sets the model and sends; no confirmation from Jeffrey is needed — he approved full-auto delegation on 2026-11-18.
3. Tell Jeffrey in one sentence what was dispatched (task, model, composerId). Do not stop for confirmation.
4. Watching is opt-in (Jeffrey 2026-11-18): start `scripts/watch-new-chat.ps1` only when the conversation or the governing skill asks for it (e.g. the parent must verify the result before continuing). When started: pass `-TranscriptsDir <project agent-transcripts dir> -ChatId <composerId> -ProjectRoot <project root> -SelfId <this chat id>` via the `Shell` tool in the background (`block_until_ms: 3000` so initial `WATCHING` output is confirmed before Cursor backgrounds the job, with `notify_on_output: { pattern: "^TURN_ENDED ", reason: "child chat finished", debounce_ms: 5000 }`), then **end the current turn** without polling `AwaitShell` and without leaving an open `AskQuestion` card. When the child chat finishes, `watch-new-chat.ps1` prints `TURN_ENDED <status> <id>` and exits `0`; Cursor delivers the notification and automatically wakes this parent chat on a new turn. A quiet transcript while running is normal (batched writes, approval waits). Once woken on `TURN_ENDED`, verify the result yourself.

Watcher events: `WATCHING`, `NEW_CHAT <id>`, `ACTIVE lines=<n> size=<bytes>`, `TURN_ENDED <status> <id>`. `TURN_ENDED` says the chat stopped, not that the task worked; verify the result.

## Rules

- Never launch twice for one chat. A retry creates a duplicate chat.
- `-ProjectRoot` routes to the Cursor window that has that folder open. If no open window matches, first open that project window (`POST /window/open-folder` with `newWindow: true`), wait for its bridge entry under `%USERPROFILE%\.cursor-customize\windows\`, then dispatch.
- Do not open pages for him; give the link text only.
