# Cursor spec: opening a new chat

Read this only when the current agent app is Cursor. It is the Cursor part of `references/delegate-new-chat.md` (when to hand work to a new chat, Handoff, Stride task chats). It lives on the `agent/cursor` branch of this skill repo, with its scripts.

Windows only as written. The scripts are in this skill folder: `<skill dir>/scripts/`.

## Steps

1. Run `scripts/open-new-chat.ps1 -Prompt "<prompt>"` **once**. It pre-fills the prompt through the `cursor://` prompt deeplink and records the launch time in `%TEMP%\cursor-new-chat-launch.txt`. The link only pre-fills the chat box of the focused window; it never creates the chat, sends, or sets a model. Long prompts: write them to a file and use `-PromptFile`.
2. Tell Jeffrey to create the new chat, pick the model, and send. Then **stop**. Do not start the watcher and do not hand anything over until he says the chat is created.
3. After he confirms, start the watcher in the background: `scripts/watch-new-chat.ps1 -TranscriptsDir <project agent-transcripts dir> -SelfId <this chat id>`. The transcripts dir is `%USERPROFILE%\.cursor\projects\<project>\agent-transcripts`. The watcher finds the chat created after the recorded launch time, so it works although the chat already exists. Notify on `TURN_ENDED` only.
4. Wait for `TURN_ENDED`, and only that. Cursor writes the transcript in batches, so a quiet watcher is normal while the chat works or waits for an approval click.

Watcher events: `WATCHING`, `NEW_CHAT <id>`, `ACTIVE lines=<n> size=<bytes>`, `TURN_ENDED <status> <id>`. `TURN_ENDED` says the chat stopped, not that the task worked; verify the result.

## Rules

- Never launch the link twice for one chat. If the dialog "Another instance of Cursor is running but not responding" appears, the first launch was handed to the busy main instance: close the dialog and wait. Do not re-send.
- If the deeplink cannot be used, write the prompt to a file, give Jeffrey the path, and tell him to paste it into a new chat.
- Do not open pages for him; give the link text only.
