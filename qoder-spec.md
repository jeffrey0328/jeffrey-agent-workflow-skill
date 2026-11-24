# Qoder spec: dispatch and model selection

Read this only when the current agent app is Qoder. It is the Qoder part of the shared workflow: when 「任务台」 tasks may be claimed and dispatched, the dispatch chain, and how tier marks pick models.

## Dispatch window

Jeffrey 2026-11-20, extended 2026-11-21. Check the local clock (Asia/Shanghai) before every claim.

- **Agent-only tasks dispatch overnight.** A task the agent can execute and pass without Jeffrey (`agent_auto`, no human step) is claimed and dispatched only between **22:00 and 08:00 the next morning**.
- **Daytime dispatch defaults to tasks the agent cannot finish alone.** During the day, claim and dispatch only tasks that need Jeffrey to complete or assist (`human_agent`, or a step only he can do), or that need his review (`agent_human`, subjective visual/UX criteria) — he is available to act on them.
- **Human steps stay minimal.** When a task needs Jeffrey to log in to an account or grant an authorization, ask him to do only that login/authorization step; the agent executes the rest of the task itself, before and after that step. Do not hand the whole post-login/post-authorization remainder of the task to him.
- A task already in flight when the overnight window closes may be finished (verify, commit, merge, submit). Callbacks arriving outside the window only do the merge or review the event needs, then stop.
- Creating tasks and recording decisions is allowed at any time.

A project's own `AGENTS.md` may carry the same window as a project rule; that binds every agent on the project, this spec binds Qoder everywhere.

## Stride tasks: one chat per task

One **main chat** drives the progress and is the only chat that starts task chats; it does not do a task itself. The board flow — pick a ready task, claim, callbacks, wrap-up — is `stride-workbench` `references/dispatch.md`.

1. **Pick the next task** (its dependencies are met; the claim time follows **Dispatch window** above) and read the mark from the task: the description's last line `执行档位：纯执行` gives `【纯执行】`, `执行档位：高级` gives `【高级】` (written below the plain-language job; task-shape rules in `stride-workbench` § Handoff and checks). Do not re-decide it at dispatch; to change a tier, edit that line and tell Jeffrey why. The mark picks the model tier (**Model selection** below). A `【纯执行】` task needs its `plan.md` and `checks.json` first (`references/delegate-new-chat.md` § When to delegate, case 3); if missing, the main chat writes them before dispatching.
2. **Open the task chat** programmatically, once (**Opening and watching** below). The prompt starts with the mark, then the task: `【纯执行】Stride 任务 <task_id>（项目 <project_id>）：用 show_task 读任务，按 jeffrey-agent-workflow-skill 的 Workflow 第 4 到 6 步做完并提交验收。`
3. **The task chat owns the task** from execute through check and submit, and takes feedback on the same task in that same chat until the task is accepted. A new message on the same task is never a reason for another chat. A `【纯执行】` chat follows the executor protocol in `stride-workbench` § Handoff and checks: it follows the Handoff, runs the checks, ticks only what the script reports as passed, and submits only when every check passed and no criterion is left uncovered. When it meets an open decision, a failing check after two rounds, or an uncovered criterion, it stops and reports; the main chat (advanced) takes the task over from there. Board ticking, outputs and conclusions stay with the main chat; the task chat may submit itself when every check passed and no criterion needs judgment.
4. **The main chat watches to the turn end, verifies, then waits** for the `task.accepted` webhook. Merging the PR and moving on follow **Pull requests** in `SKILL.md`. Only after that, repeat from step 1 for the next task.

## Model selection

The tier→model map is configuration, not prose: `<project root>/.qoder-customize/tier-models.json`, keys `pure` / `advanced`. The file lives on the project's `qoder/main` base branch (agent-specific content never on the trunk); the Qoder checkout rests on `qoder/main`, so read it at the project root. While a work branch cut from the trunk is checked out the file is absent — read it with `git show origin/qoder/main:.qoder-customize/tier-models.json` instead of treating it as first use. Values are Qoder **display names** only — never commit `modelKey` values: BYOK keys are `byok:<machine-local UUID>`, machine-local values forbidden in Git. Display names are stable and portable.

Resolve a display name to an exact `modelKey` with `manage_app_setting` → `invoke chat.sessions/getModels` for the target workspace, and pass that key as `model` to `create_chat_session`. Never infer a key from a display name. The `workspaceId` is the workspace **UUID from `list_workspaces`** — passing the root path fails with `WORKSPACE_NOT_FOUND`; re-list if unsure.

If the project file is missing (first dispatch in that project), ask Jeffrey on a question card which model each tier uses (list Qoder's currently available models), write the answers into the file and commit it to Git, then dispatch — never guess. Once he has settled the pair, do not re-ask; later dispatches read the file directly.

## Opening and watching the task chat

Qoder opens task chats programmatically with the built-in session tools; the deeplink pre-fill is only a fallback.

- `list_workspaces` → pick the workspace matching the project; pass its `workspaceId` exactly as returned.
- `create_chat_session` with the prompt, the resolved `model` key, and `callbackMode: supervise`. Supervise delivers callbacks when the task chat needs a permission decision or asks a question (`respond_chat_session_interaction`) and when its turn completes — prefer it over polling `wait_chat_sessions`.
- The returned `sessionId` confirms creation and dispatch, not completion. Tell Jeffrey in one sentence what was dispatched (task, model, sessionId). On the turn-end callback, verify the result yourself (`read_chat_session`, then run the checks); a stopped chat is not a passed task.
- Follow-ups on the same task go to the same session with `send_message_to_chat_session`; never open a second chat for one task. **Re-arm `callbackMode: "supervise"` on every follow-up send** — the parameter defaults to `none` and the create-time setting does not carry over, so omitting it silently drops that turn's completion callback (validated 2026-11-19; repeated 2026-11-21).

The contract in `references/delegate-new-chat.md` § Agent-specific procedure still applies: open once per chat, a quiet transcript while running is normal, and the watcher finds the chat by its opening time.

## External CLI dispatch (Cursor, Claude Code, Codex)

Jeffrey 2026-11-22. Trigger phrases: **「使用 cursor 跑 <模型> 执行 <任务>」** dispatches through the Cursor CLI; **「用 claude」/「使用 claude 执行 <任务>」** through the Claude Code CLI. Jeffrey never types CLI commands himself — the agent runs them. Files and images are forwarded as absolute paths inside the prompt. Both flows verified end-to-end on 2026-11-22.

**Cursor CLI**

- Launcher: `%LOCALAPPDATA%\cursor-agent\agent.cmd`. In Git Bash call the full path — bare `agent` does not resolve (the folder is not on the session PATH).
- One-shot run: `"$LOCALAPPDATA/cursor-agent/agent.cmd" -p --trust "<task>" --model <key>`, executed with cwd set to the target project. `--trust` is required in print mode; without it the workspace-trust prompt blocks silently forever.
- Model keys come from `agent models` — check it before first use and pass the exact key; never guess. Pool keys: `composer-2.5`, `grok-4.7-*`, `cursor-grok-4.5-high`. Third-party keys look like `claude-opus-5-thinking-high`, `gpt-5.6-sol-high`.
- Auth: `agent status` first; when not logged in run `agent login` and ask Jeffrey to approve only the browser page (minimal human step), then continue.

**Claude Code CLI**

- One-shot run: `claude -p "<task>"` (npm global, on PATH; verified v2.1.330). Model via `--model <alias|full name>`; aliases listed by `claude --help` (e.g. `sonnet`, `opus`, `haiku`, `fable`).

**Codex CLI**

- Launcher: `codex` on PATH (npm global `@openai/codex`, verified 0.170.0, `~/.codex/auth.json` logged in). One-shot run: `codex exec -s workspace-write -C <project dir> "<prompt>"`; the sandbox confines shell writes to the workspace. Image generation is a built-in model tool (one call per asset), unaffected by the shell sandbox.
- **Keep the Qoder-injected `HTTP_PROXY`/`HTTPS_PROXY` env for Codex** (this PC cannot reach OpenAI directly; clearing them — as npm/gradle runs require — makes Codex loop `ERROR: Reconnecting... n/5`). Verified 2026-11-23 on task 339. The same loop appears when the vars are set but the proxy **service itself** is down — Jeffrey controls that app, so on a stalled run past 30 minutes, ask him about it before assuming the model or the task is stuck (2026-11-24: a task-339 Android batch retried for ~1h45m and resumed the moment he reopened the proxy).
- Model catalog: `codex debug models` (raw JSON); pass the exact slug via `-m <slug>`.

**Model choice — required ask (Jeffrey 2026-11-24)**

For **every** external-CLI dispatch (Cursor, Claude Code, Codex): if Jeffrey's request does not name a model, the agent **must ask him which model before launching**, on a question card that **lists all available options**, enumerated live from the CLI: Cursor `agent models`; Codex `codex debug models`; Claude the `--help` alias list plus full names. Never silently run the CLI default. A recommended option may be marked with a one-line reason; his pick (or his standing instruction, e.g. the Cursor tier policy) wins. Record the chosen model in the task notes/dispatch log.

**Cost policy (Cursor Premium, Jeffrey 2026-11-22)**

- The weekly pool covers Grok/Composer keys — burn it every week; it resets weekly and does not carry.
- Third-party keys (Claude/GPT/Gemini) bill from the one-time $12 prepaid credit, which dies at cancellation (~Dec 2026): spend credit only on targeted hard third-party sessions, never on volume.