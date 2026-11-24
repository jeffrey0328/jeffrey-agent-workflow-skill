# External CLI dispatch

Run a task through an external tool's command line instead of a chat session. Jeffrey never types CLI commands himself — the agent runs them. Trigger phrases: **「使用 cursor 跑 <模型> 执行 <任务>」** (Cursor CLI), **「用 claude」/「使用 claude 执行 <任务>」** (Claude Code CLI), **「用codex cli…」/「用codex…」**(Codex CLI). Files and images are forwarded as absolute paths inside the prompt. The CLI names here are dispatch targets, not the host agent app — the naming exemption is `jeffrey-agent-check-skill` `references/skill-authoring.md` § Agent-app names. Any agent app with a shell can follow this file; host-specific details (e.g. which proxy env the host session injects) live in that app's spec.

## Model choice — required ask (Jeffrey 2026-11-24)

For **every** external-CLI dispatch: if Jeffrey's request does not name a model, the agent **must ask him which model before launching**, on a question card that **lists all available options**, enumerated live from the CLI: Cursor `agent models`; Codex `codex debug models`; Claude Code the `--help` alias list plus full names. Never silently run the CLI default. A recommended option may be marked with a one-line reason; his pick (or his standing instruction, e.g. the Cursor tier policy) wins. Record the chosen model in the task notes/dispatch log. Resuming an existing session (same model) does not re-trigger the ask — it binds new dispatches.

## Cursor CLI

- Launcher: `%LOCALAPPDATA%\cursor-agent\agent.cmd`. In Git Bash call the full path — bare `agent` does not resolve (the folder is not on the session PATH).
- One-shot run: `"$LOCALAPPDATA/cursor-agent/agent.cmd" -p --trust --yolo "<single-line task>" --model <key>`, executed with cwd set to the target project.
  - `--trust` is required in print mode; without it the workspace-trust prompt blocks silently forever.
  - `--yolo` on **every** dispatch (Jeffrey's standing choice 2026-11-23; alias `--force` = Run Everything). His machine's approval mode is an allowlist that denies shell commands, so without it the agent can write files but not execute. Do not change the global config instead.
- **Single-line prompt only.** The `.cmd` batch wrapper truncates arguments at the **first newline**: everything after it — including a `--model` placed after the prompt — is silently lost and the run falls back to the default model (verified twice 2026-11-23). Put the full instructions in a file and make the one-line prompt point the agent at it. Launch through a `.ps1` wrapper (`Set-Location` to the target directory, `*>` to collect the log).
- Model keys come from `agent models` — enumerate live before first use and pass the exact key; never guess. Pool keys (Grok/Composer) and third-party keys (Claude/GPT/Gemini) bill differently — **Cost policy** below.
- Auth: `agent status` first; when not logged in run `agent login` and ask Jeffrey to approve only the browser page (minimal human step), then continue.
- Verify the real model/session afterwards: `~/.cursor/chats/<hash>/<id>/meta.json` carries cwd and timestamps; grep the model name in `store.db` blobs to count which model ran. `-p` mode writes its log only when the process exits (a 0-byte log ≠ not running), and PowerShell-collected logs are often mixed UTF-16 — judge the outcome from git/PR/任务台, do not force-parse the log.

## Claude Code CLI

- One-shot run: `claude -p "<task>"` (npm global, on PATH). Model via `--model <alias|full name>`; aliases listed by `claude --help` (e.g. `sonnet`, `opus`, `haiku`, `fable`).
- The connection can be persisted in `~/.claude/settings.json` (`env` block: base URL, token, model); when present, no environment export is needed. Channel rules (what the configured provider forbids) are machine/channel facts kept in memory, not here.
- Images: write the local absolute path into the prompt so its Read tool reads the file. If the answer ignores an image, verify it actually read the file.

## Codex CLI

- Launcher: `codex` on PATH (npm global `@openai/codex`, `~/.codex/auth.json` holds the login). One-shot run: `codex exec -s workspace-write -C <project dir> "<prompt>"`; the sandbox confines shell writes to the workspace. `-m <slug>` picks the model, `-c key=value` gives TOML overrides; subcommands: resume / fork / review / queue. Image generation is a built-in model tool (one call per asset), unaffected by the shell sandbox.
- Model catalog: `codex debug models` (raw JSON slugs); pass the exact slug via `-m`.
- **Resume** (verified 2026-11-24): `codex exec resume --last -i <img>… -c sandbox_mode="workspace-write" -c model="<slug>" "<prompt>"` continues the newest session in cwd — run with cwd = target project (resume filters by cwd). Resume does **not** accept `-s`, `-C` or `-m` (exit 2); use `-c` overrides. `-i` attaches reference images to the resumed prompt — the mechanism for fidelity reworks. Same session/model, so the model-ask rule is not re-triggered.
- **Sandbox vs Gradle** (verified 2026-11-24): `-s workspace-write` denies writes outside the project tree, so a Gradle build dies during startup — before compiling or testing — failing to load its native library. That is the harness, not the code. `--add-dir` does **not** fix it (tested in both MSYS and Windows path forms). Any isolated Codex **build/test checker** must launch with `codex exec -s danger-full-access`, keeping the proxy env, or it reports a false FAIL. Add `--rerun-tasks` to the test invocation: without it Gradle answers `UP-TO-DATE` and silently reuses the implementation session's results, so the "independent" check is not independent.

## Proxy env (all three CLIs)

- **Keep the `HTTP_PROXY`/`HTTPS_PROXY` env the host session injects** for every external-CLI run on a proxied machine; clearing them (as npm/gradle/node-test runs require) makes the CLI loop `ERROR: Reconnecting... n/5` then time out. Rule of thumb: npm/gradle/node-test runs clear the proxy vars; CLI dispatch keeps them. Which env the host injects is app-specific — read the current agent app's spec.
- **Right env vars are not enough — the proxy app itself must be running.** The same reconnect loop appears when the vars are set but the proxy service is down. On a stalled run, check the log mtime first (is it advancing?); past 30 minutes, ask Jeffrey whether the proxy app is up before concluding the model or the task is stuck. A stalled session is not dead: it resumes on its own the moment the proxy returns — no re-dispatch needed (verified 2026-11-24: a batch retried ~1h45m and finished normally after he reopened the proxy).

## Cost policy (Cursor Premium, Jeffrey 2026-11-22)

- The weekly pool covers Grok/Composer keys — burn it every week; it resets weekly and does not carry.
- Third-party keys (Claude/GPT/Gemini) bill from the one-time $12 prepaid credit, which dies at cancellation (~Dec 2026): spend credit only on targeted hard third-party sessions, never on volume.