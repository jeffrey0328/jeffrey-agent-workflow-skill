# Cursor spec: opening a new chat

Read this only when the current agent app is Cursor. It is the Cursor part of `references/delegate-new-chat.md` (when to hand work to a new chat, Handoff, Stride task chats). It lives on the `agent/cursor` branch of this skill repo, with its scripts.

Windows only as written. The scripts are in this skill folder: `<skill dir>/scripts/`.

## Two paths

| Path | When | What it does |
| --- | --- | --- |
| **autochat API** (default) | The cursor-customize mod is applied and Cursor is running (info file `%USERPROFILE%\.cursor-customize\api.json` exists) | Creates the chat, sets the model, fills the prompt and sends it — fully programmatic, no manual clicks. |
| **deeplink fallback** | API unreachable (mod not applied after a Cursor update, Cursor not running) | Old behavior: pre-fills the focused window only; Jeffrey creates the chat, picks the model and sends. |

`scripts/open-new-chat.ps1` picks the path automatically and prints `CREATED …` or `FALLBACK …`. The mod repo is `https://github.com/jeffrey0328/cursor-customize`; after a Cursor update re-run its `scripts/apply.ps1` and restart Cursor. If the API fails, tell Jeffrey to re-apply, then continue with the fallback.

## Model selection (Jeffrey 2026-11-18)

The new chat's model follows the task tier, passed as `-ModelName`:

| Tier | Model |
| --- | --- |
| 【纯执行】 | `deepseek-v4.1-flash-1017` |
| 【高级】 | `qwen4-max` |

Ad-hoc delegation with no tier: use the current chat's model (omit `-ModelName` to keep the window default, or query `GET /models` from the API info file). Jeffrey can override per dispatch.

## Steps — autochat path (CREATED)

1. Write the Handoff first when the task needs one (`references/delegate-new-chat.md` § What each piece does).
2. Run `scripts/open-new-chat.ps1 -PromptFile <handoff-prompt file> -ModelName <tier model>` **once**. Long prompts always go through `-PromptFile` (UTF-8). The script creates the chat, sets the model and sends; no confirmation from Jeffrey is needed — he approved full-auto delegation on 2026-11-18.
3. Tell Jeffrey in one sentence what was dispatched (task, model, composerId). Do not stop for confirmation.
4. Start the watcher in the background right away: `scripts/watch-new-chat.ps1 -TranscriptsDir <project agent-transcripts dir> -SelfId <this chat id>`. The launch stamp is written by the open script, so detection works as before.
5. Wait for `TURN_ENDED`, and only that. A quiet transcript is normal (batched writes, approval waits). Then verify the result yourself.

## Steps — fallback path (FALLBACK)

1. Run `scripts/open-new-chat.ps1 -Prompt "<prompt>"` **once** (same script; it fell back). It pre-fills through the `cursor://` prompt deeplink and records the launch time in `%TEMP%\cursor-new-chat-launch.txt`. The link only pre-fills the chat box of the focused window; it never creates the chat, sends, or sets a model.
2. Tell Jeffrey to create the new chat, pick the model, and send. Then **stop**. Do not start the watcher and do not hand anything over until he says the chat is created.
3. After he confirms, start the watcher in the background: `scripts/watch-new-chat.ps1 -TranscriptsDir <project agent-transcripts dir> -SelfId <this chat id>`.
4. Wait for `TURN_ENDED`, and only that.

Watcher events: `WATCHING`, `NEW_CHAT <id>`, `ACTIVE lines=<n> size=<bytes>`, `TURN_ENDED <status> <id>`. `TURN_ENDED` says the chat stopped, not that the task worked; verify the result.

## Rules

- Never launch twice for one chat. On the API path a retry creates a duplicate chat; on the fallback path, if the dialog "Another instance of Cursor is running but not responding" appears, the first launch was handed to the busy main instance: close the dialog and wait. Do not re-send.
- The API creates the chat in the bridge window's workspace. For a different project, first open that project window (the mod's `POST /window/open-folder`), then dispatch.
- If neither path works, write the prompt to a file, give Jeffrey the path, and tell him to paste it into a new chat.
- Do not open pages for him; give the link text only.
