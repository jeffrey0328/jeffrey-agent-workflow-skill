# External CLI dispatch

Run a task through an external tool's command line instead of a chat session. The user never types CLI commands — the agent runs them. Trigger phrases: **「使用 cursor 跑 <模型> 执行 <任务>」** (Cursor CLI), **「用 claude」/「使用 claude 执行 <任务>」** (Claude Code CLI), **「用codex cli…」/「用codex…」**(Codex CLI). Files and images are forwarded as absolute paths inside the prompt. The CLI names here are dispatch targets, not the host agent app — the naming exemption is `jeffrey-agent-check-skill` `references/skill-authoring.md` § Agent-app names. Any agent app with a shell can follow this file; host-specific details (e.g. which proxy env the host session injects) live in that app's spec.

## Dispatch choices — required ask (the user 2026-11-24/25)

Whenever the user asks the agent to run one of these CLIs (the trigger phrases above), settle **three choices before launching**. Whatever the user's request already states is settled — never re-ask it. For a tier whose model the tier configuration (`references/tier-models.md`) already fixes, the model item counts as settled; thinking level and forwarding mode are still asked. Each unsettled item is its own card (`SKILL.md` § Asking the user — one card, one question):

1. **Model** — if not named, ask on a card that **lists all available options**, enumerated live from the CLI: Cursor `agent models`; Codex `codex debug models`; Claude Code the `--help` alias list plus full names. Never silently run the CLI default.
2. **Thinking level** — ask which effort/reasoning level, listing what the chosen model/CLI offers: Cursor encodes it in the model key (the `-thinking-high` / `-high` variants in `agent models`); Codex `-c model_reasoning_effort="<level>"` (the config default sits in `~/.codex/config.toml`); Claude Code `--effort <low|medium|high|xhigh|max>`.
3. **Forwarding mode** — ask verbatim or rewritten:
   - **Verbatim (原文转发):** send only the question/content the user wants forwarded, exactly as the user wrote it — nothing added around it.
   - **Rewritten (优化后转发):** first understand the user's message, then rewrite what the user wants done into concise wording a model parses easily — no verbosity — to cut interpretation loss and input cost. Keep every requirement and constraint, add no scope. (Cursor's single-line prompt + instruction-file pattern still carries the rewritten brief.)

A recommended option may be marked with a one-line reason; the user's pick (or the user's standing instruction, e.g. the Cursor tier policy) wins. Record the three choices in the task notes/dispatch log. A follow-up on the same topic resumes the existing session (§ Worker context › Same topic, same session) and keeps its three choices — no new ask. Only a new session, for a new topic, asks again.

## Branch discipline

- **Host cuts the branch first.** Before dispatching a task run, the host chat creates/checks out the task branch in the target project, cut from the fresh `<agent>/main` base after confirming that base contains `origin/main` (naming: `SKILL.md` § Git workflow).
- **The prompt names the branch and the limits.** The dispatched prompt states the exact branch name and: commit only on this branch; do not merge; do not push the trunk or `<agent>/main`.
- **Host merges.** After acceptance the host chat performs the merge itself (`SKILL.md` § Pull requests).
- **Mechanical steps prefer fixed scripts.** Opening the task chat, switching branches, opening the PR and a conflict-free merge preferably run as fixed scripts, not on a model. Only a failing script or a conflict goes to the main chat to judge; no model hand-retries a failed script. A preference, not a check.

## Worker context

A new session sees only its brief and the files; a resumed session also keeps everything said earlier in it.

- **Same topic, same session (the user 2026-11-25).** Every later call on a topic resumes the session that topic started in: Claude Code `claude -p --resume <session id>` (`--continue` resumes the newest session in the cwd — use it only when no other run shares that cwd), Codex `codex exec resume --last` (§ Codex CLI), Cursor `--resume` / `--continue` (confirm the flag against `agent --help` before first use). A new session starts only when the topic is closed or the topic changes — or when a model switch requires one (`references/tier-models.md` § Fallback). One topic's conclusions are worked out and written up in that one session — never spread a topic over several sessions and stitch their outputs together. Record the session id in the dispatch log. Opening a new session is itself recorded in the dispatch log and told to the user (`SKILL.md` § Unrelated input › Every new chat is announced).
- **First line of the brief** points the worker at `references/external-worker.md` by the absolute path of this skill checkout, read only after the checkout is confirmed synced (`SKILL.md` § Start of conversation). The dispatch log records this skill's commit id at dispatch time. Grant read access where the CLI needs it: Claude Code `--add-dir <skill dir>`; the Codex `workspace-write` sandbox limits writes, not reads; Cursor with `--yolo` reads absolute paths.
- **Required reading by work type** — the brief names these files, nothing more. Never point the worker at `SKILL.md` as a whole, at an `<agent>-spec.md`, or at this file: they are host rules, and a worker that reads dispatch steps may start dispatching.

  | Work type | The brief gives |
  | --- | --- |
  | Pure execution | The Handoff plan and the check script only |
  | Advanced / UI | Paths of the final design artifacts, plus the skills the brief names |
  | Acceptance evidence | `stride-workbench` § Handoff and checks |
  | Drafting a proposal | The original text of the files under discussion |
  | Editing a skill | The skill-authoring spec and its check gate (`jeffrey-agent-check-skill`) |

- **Memory travels only as excerpts.** The host picks 2–5 relevant entries and writes their key points into the brief: neutral wording, dated, no machine values, accounts, costs, device identifiers, host mechanisms or emotional verbatim quotes. State that a repository file wins over an excerpt that conflicts with it. Excerpts from the user's profile may be forwarded. Excerpts carry facts only: a working rule the worker needs belongs in a skill — when one lives only in memory, flag it for moving into the fitting skill instead of pasting it run after run.
- **Brief only what the session lacks.** A resumed session already holds the topic's earlier briefs and rulings: send only the new message and any ruling the user made since the last call — do not re-send the contract, the reading list or earlier rulings. A new session gets the full brief: contract pointer, reading list, excerpts, and the numbered list of rulings already made that bear on it, newest winning. The user's own words win over the host's retelling; when a ruling is disputed, point the worker at the original record instead of a summary.
- **Replies go to the host.** The host reads the worker's reply; board writes, memory writes and every message to the user stay with the host.

## Cursor CLI

- Launcher: `%LOCALAPPDATA%\cursor-agent\agent.cmd`. In Git Bash call the full path — bare `agent` does not resolve (the folder is not on the session PATH).
- One-shot run: `"$LOCALAPPDATA/cursor-agent/agent.cmd" -p --trust --yolo "<single-line task>" --model <key>`, executed with cwd set to the target project.
  - `--trust` is required in print mode; without it the workspace-trust prompt blocks silently forever.
  - `--yolo` on **every** dispatch (the user's standing choice 2026-11-23; alias `--force` = Run Everything). The user's machine's approval mode is an allowlist that denies shell commands, so without it the agent can write files but not execute. Do not change the global config instead.
- **Single-line prompt only.** The `.cmd` batch wrapper truncates arguments at the **first newline**: everything after it — including a `--model` placed after the prompt — is silently lost and the run falls back to the default model (verified twice 2026-11-23). Put the full instructions in a file and make the one-line prompt point the agent at it. Launch through a `.ps1` wrapper (`Set-Location` to the target directory, `*>` to collect the log).
- Model keys come from `agent models` — enumerate live before first use and pass the exact key; never guess. Pool keys (Grok/Composer) and third-party keys (Claude/GPT/Gemini) bill differently — **Cost policy** below.
- Auth: `agent status` first; when not logged in run `agent login` and ask the user to approve only the browser page (minimal human step), then continue.
- Verify the real model/session afterwards: `~/.cursor/chats/<hash>/<id>/meta.json` carries cwd and timestamps; grep the model name in `store.db` blobs to count which model ran. `-p` mode writes its log only when the process exits (a 0-byte log ≠ not running), and PowerShell-collected logs are often mixed UTF-16 — judge the outcome from git/PR/任务台, do not force-parse the log.

## Claude Code CLI

- One-shot run: `claude -p "<task>"` (npm global, on PATH). Model via `--model <alias|full name>`; aliases listed by `claude --help` (e.g. `sonnet`, `opus`, `haiku`, `fable`).
- Session id for resuming: add `--output-format json` to the first call of a topic and keep its `session_id`; later calls on the topic pass it to `--resume` (§ Worker context › Same topic, same session).
- **Auto memory off (the user 2026-11-25).** Claude Code's own auto memory stays disabled in its user settings, so a dispatched run cannot grow a parallel memory; the no-memory rule in `references/external-worker.md` is the backup, not the guarantee. Before the first dispatch on a machine, confirm the setting is off; if it is on, report and ask before changing it.
- **Connection: check first, never store.** Before the first Claude Code dispatch on a machine, check whether the CLI is already configured: the `env` block of `~/.claude/settings.json` (base URL, token, model) or the environment variables it reads. Check presence only and never print the token. When it is configured, use it as is. When it is not, use the private-input script of `jeffrey-agent-toolbox-skill` (`references/private-input.md`) with fields `ANTHROPIC_BASE_URL` (address) and `ANTHROPIC_AUTH_TOKEN*` (key, hidden), `-OutPath` set to the CLI's own settings file, `-Format json -JsonKey env`. The user only pastes the one command it gives and types the values into the user's own terminal; nothing needs editing first. The key is never asked for, pasted or echoed in the chat, never passed as a command-line argument, and never put into a command the agent runs. Afterwards the agent checks presence only (a command that prints configured or missing) and deletes the done file. This skill holds no provider name, address or key.
- **Channel rule — never probe.** The user's configured third-party channel forbids probe / pressure-test / model-identity requests (provider announcement; probing risks token throttling or a ban). Never send `/v1/models` or a minimal test completion — run the real business request directly. On a 403 from a real request, report and let the user choose (wait / contact the provider); no probing loops, no reworded prompts to test the block.
- Images: write the local absolute path into the prompt so its Read tool reads the file. If the answer ignores an image, verify it actually read the file.

## Codex CLI

- Launcher: `codex` on PATH (npm global `@openai/codex`, `~/.codex/auth.json` holds the login). Billing channel: the user's OpenAI/ChatGPT auth — not the Cursor pool, not the Qianwen plan. One-shot run: `codex exec -s workspace-write -C <project dir> "<prompt>"`; the sandbox confines shell writes to the workspace. `-m <slug>` picks the model, `-c key=value` gives TOML overrides; subcommands: resume / fork / review / queue. Image generation is a built-in model tool (one call per asset), unaffected by the shell sandbox.
- Model catalog: `codex debug models` (raw JSON slugs); pass the exact slug via `-m`.
- **Resume** (verified 2026-11-24): `codex exec resume --last -i <img>… -c sandbox_mode="workspace-write" -c model="<slug>" "<prompt>"` continues the newest session in cwd — run with cwd = target project (resume filters by cwd). Resume does **not** accept `-s`, `-C` or `-m` (exit 2); use `-c` overrides. `-i` attaches reference images to the resumed prompt — the mechanism for fidelity reworks. Same session/model, so the required-ask rule is not re-triggered.
- **Quota exhausted (the user 2026-11-24/25).** When a run stops on a usage/quota limit, first ask whether the channel can be topped up directly:
  - **Top-up channel** (the Claude Code channel — prepaid per request; Cursor's prepaid credit): tell the user the channel is out and that the user tops it up; once the user has, continue the same session. No waiting rule, no card.
  - **Reset-only channel** (one that can only wait for its quota to reset, such as the Codex auth): the CLI prints when the quota resets. Read that reset time first, then follow the two rules below.
  - **Within 5 hours:** note the time, tell the user, wait until then, and continue the same session with `codex exec resume --last …`. Do not abandon the task or open a fresh session. This wait is a scheduled pause, not a stalled run — the progress watchdog does not probe it as a stall.
  - **More than 5 hours away:** do not just wait — ask the user on a question card with three options: dispatch through the Cursor CLI, dispatch through the Claude Code CLI, or the current agent chat completes the task itself. The user's pick wins; a switch to another CLI is a new run (the required-ask rule applies). This card does not apply to a `design` (image generation) run: it waits for the reset; another generation model or channel is used only when the user proposes it (`references/tier-models.md` § Fallback).
- **Sandbox vs Gradle** (verified 2026-11-24): `-s workspace-write` denies writes outside the project tree, so a Gradle build dies during startup — before compiling or testing — failing to load its native library. That is the harness, not the code. `--add-dir` does **not** fix it (tested in both MSYS and Windows path forms). Any isolated Codex **build/test checker** must launch with `codex exec -s danger-full-access`, keeping the proxy env, or it reports a false FAIL. Add `--rerun-tasks` to the test invocation: without it Gradle answers `UP-TO-DATE` and silently reuses the implementation session's results, so the "independent" check is not independent.

## Progress watchdog (the user 2026-11-24)

Every external-CLI dispatch runs on another provider's API, and the process can be killed silently mid-run. **While a run is in flight, check its progress every 30 minutes.** When a run has gone 30 minutes without finishing and without any callback or notification, actively probe once instead of waiting: is the log's mtime advancing, does the CLI process still exist, are the expected side effects (files, git, PR, 任务台) appearing? A quiet log is not proof of death — print-mode logs may flush only at exit. If the probes say stalled, follow the proxy diagnosis below.

## Proxy env (all three CLIs)

**System proxy by default (the user 2026-11-25):** every external-CLI run uses the machine's system proxy by default — never run these CLIs direct unless the user explicitly says so.

- **Keep the `HTTP_PROXY`/`HTTPS_PROXY` env the host session injects** for every external-CLI run on a proxied machine; clearing them (as npm/gradle/node-test runs require) makes the CLI loop `ERROR: Reconnecting... n/5` then time out. Rule of thumb: npm/gradle/node-test runs clear the proxy vars; CLI dispatch keeps them. Which env the host injects is app-specific — read the current agent app's spec.
- **Right env vars are not enough — the proxy app itself must be running.** The same reconnect loop appears when the vars are set but the proxy service is down. On a stalled run, check the log mtime first (is it advancing?); past 30 minutes, ask the user whether the proxy app is up before concluding the model or the task is stuck. A stalled session is not dead: it resumes on its own the moment the proxy returns — no re-dispatch needed (verified 2026-11-24: a batch retried ~1h45m and finished normally after the user reopened the proxy).

## Cost policy (Cursor Premium, the user 2026-11-22)

- Subscription: **Premium** ($30/month, X subscription system), **cancelling around Dec 2026** — try the bundled features (Bugbot, Cloud Agents, Automations, Origin) before then; whether Cloud Agents/Automations can carry the user's overnight volume decides renewal.
- The weekly pool (4× Plus) covers native Grok/Composer keys only — burn it to near zero every week; it resets weekly and does not carry. Pool size and reset day: editor settings or grok.com/dashboard.
- Third-party keys (Claude/GPT/Gemini) bill from the one-time **~$12 prepaid credit** (additional usage, API list prices, no Max Mode gate), which dies at cancellation: spend credit only on targeted hard third-party sessions, never on volume (Qianwen flash night price is ~1/7 of it). No standing per-model budget split (the user 2026-11-25: the 2026-11-22 split is void). Verify the first real billing with one small session.