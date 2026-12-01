# Qoder spec: dispatch and model selection

Read this only when the current agent app is Qoder. It is the Qoder part of the shared workflow: when 「任务台」 tasks may be claimed and dispatched, the dispatch chain, and how tier marks pick models.

## Dispatch window

**NOT IN EFFECT (不生效) — marked by the user 2026-11-28.** Do not follow anything in this section, and do not check the clock before a claim, until the user says to restore it; then delete this line (`SKILL.md` § Suspended content).

Set 2026-11-20, extended 2026-11-21. Check the local clock (Asia/Shanghai) before every claim.

- **Agent-only tasks dispatch overnight.** A task the agent can execute and pass without the user (`agent_auto`, no human step) is claimed and dispatched only between **22:00 and 08:00 the next morning**.
- **Daytime dispatch defaults to tasks the agent cannot finish alone.** During the day, claim and dispatch only tasks that need the user to complete or assist (`human_agent`, or a step only the user can do), or that need the user's review (`agent_human`, subjective visual/UX criteria) — the user is available to act on them.
- **Human steps stay minimal.** When a task needs the user to log in to an account or grant an authorization, ask the user to do only that login/authorization step; the agent executes the rest of the task itself, before and after that step. Do not hand the whole post-login/post-authorization remainder of the task to the user.
- A task already in flight when the overnight window closes may be finished (verify, commit, merge, submit). Callbacks arriving outside the window only do the merge or review the event needs, then stop.
- Creating tasks and recording decisions is allowed at any time.

A project's own `AGENTS.md` may carry the same window as a project rule; that binds every agent on the project, this spec binds Qoder everywhere.

## Stride tasks: one chat per task

One **main chat** drives the progress and is the only chat that starts task chats; it does not do a task itself. The board flow — pick a ready task, claim, callbacks, wrap-up — is `stride-workbench` `references/dispatch.md`.

1. **Pick the next task** (its dependencies are met; the claim time follows **Dispatch window** above) and read the mark from the task: the description's last line `执行档位：纯执行` gives `【纯执行】`, `执行档位：高级` gives `【高级】` (written below the plain-language job; task-shape rules in `stride-workbench` § Handoff and checks). Do not re-decide it at dispatch; to change a tier, edit that line and tell the user why. The mark picks the model tier (**Model selection** below). A `【纯执行】` task needs its `plan.md` and `checks.json` first (`references/delegate-new-chat.md` § When to delegate, case 3); if missing, the main chat writes them before dispatching.
2. **Open the task chat** programmatically, once (**Opening and watching** below). The prompt starts with the mark, then the task: `【纯执行】Stride 任务 <task_id>（项目 <project_id>）：用 show_task 读任务，按 jeffrey-agent-workflow-skill 的 Workflow 第 4 到 6 步做完并提交验收。`
3. **One chat per task.** Every later message on the same task goes to that same session with the follow-up send (**Opening and watching** below); a new message on the same task is never a reason for another chat. What the task chat does and where it stops is the executor protocol in `stride-workbench` § Handoff and checks and `SKILL.md` § Workflow › When a judgment comes up. A fallback re-dispatch (`references/tier-models.md` § Fallback) opens its new chat as in step 2, on the `fallback` model.
4. **The main chat watches to the turn end and verifies** through the supervise callbacks (**Opening and watching** below); callbacks, review and the next pick follow the board reference. Merging the PR follows **Pull requests** in `SKILL.md`.
   - **Archive the task chat after the merge.** Once the task's merge request is merged, the main chat archives that task chat with `manage_app_setting` → `invoke chat.sessions/archive`, passing the `sessionId` that `create_chat_session` returned for it. Only local catalog session ids (the ids `list_chat_sessions` reports) are accepted; archiving is not a permanent delete.

## Model selection

Tiers, value fields (`model`, `run`, `cli`), layering, the new-project ask and the pre-dispatch checks are shared: `references/tier-models.md`. The Qoder instance:

- **Global file:** `~/.qoder-cn/tier-models.json`, tracked in the user config repo.
- **Project override:** `<project root>/.qoder-customize/tier-models.json`, differences from the global file only. It lives on the project's `qoder/main` (agent-specific content never on the trunk); the Qoder checkout rests on `qoder/main`, so read it at the project root. Task branches are cut from `qoder/main` and carry the file; only the cherry-pick-to-trunk branch (cut from `main`) lacks it; while that branch is checked out, read it with `git show origin/qoder/main:.qoder-customize/tier-models.json` — a missing override there is not a reason to treat the project as new.
- **Host:** the main chat runs on the effective `host` `model` (a pool display name, `run: agent`). A main chat opened with `create_chat_session` gets it resolved per the next two bullets; the user picks it for a main chat the user opens.
- **Pool:** `manage_app_setting` → `invoke chat.sessions/getModels` for the target workspace — the built-in models plus custom models, by display name only. Never commit `modelKey` values: custom keys are `byok:<machine-local UUID>`, machine-local values forbidden in Git. Display names are stable and portable.
- **Pool display name → chat:** resolve the name to its exact `modelKey` from that `getModels` result and pass it as `model` to `create_chat_session`. Never infer a key from a display name. The `workspaceId` is the workspace **UUID from `list_workspaces`** — passing the root path fails with `WORKSPACE_NOT_FOUND`; re-list if unsure.
- **`run: agent` → chat in the app:** the tier's `model` is a pool display name, run by the app itself (the default way, Claude models included).
- **`run: cli` → external-CLI run:** a tier whose value has `run: cli` (the `design` tier on `codex` image generation; any tier the user sets to the command line as the alternative path) is dispatched through its `cli` field's CLI per `references/external-cli-dispatch.md`, briefed per its § Worker context. The model choice counts as settled by the configuration; thinking level and forwarding mode are still asked (§ Dispatch choices).
- **Subagent pinned to a model — verified (2026-11-26).** The mechanism is a user-level agent file in the `agents/` folder of the Qoder home whose frontmatter carries `name`, `description` and `model: <pool display name>`; a new file registers after an app restart. Evidence: the probe `tier-judge-probe.md` (`model: Qwen-4.0-Max`) registered after a restart, spawned and answered; its subagent task record (in that session's `subagents/` folder under `~/.qoder-cn/projects/<encoded workspace path>/`) shows `resolvedModel` resolving, through `getModels`, to the display name Qwen-4.0-Max while the spawning chat ran Qwen-3.8-Flash — the pin is honored and the host's model is not inherited. Omit the `tools` line so the agent inherits the default tool set; on Desktop both `tools: []` and the CLI-documented flow array (`tools: [Read]`) resolve to an empty tool set and the spawn is refused, so the CLI docs' flow-array form stays out of user-level agent files here. `references/tier-models.md` § Switching models way 2 is therefore available on Qoder for both uses — short judgment and parallel small-piece batches — and dispatch steps may use it; a whole task still goes to a new chat. Keep the probe file in `agents/` as a regression probe until the user says to delete it.

## Opening and watching the task chat

Qoder opens task chats programmatically with the built-in session tools; the deeplink pre-fill is only a fallback.

- `list_workspaces` → pick the workspace matching the project; pass its `workspaceId` exactly as returned.
- `create_chat_session` with the prompt, the resolved `model` key, and `callbackMode: supervise`. Supervise delivers callbacks when the task chat needs a permission decision or asks a question (`respond_chat_session_interaction`) and when its turn completes — prefer it over polling `wait_chat_sessions`.
- The returned `sessionId` confirms creation and dispatch, not completion. Tell the user in one sentence what was dispatched (task, model, sessionId). On the turn-end callback, verify the result yourself (`read_chat_session`, then run the checks); a stopped chat is not a passed task.
- Follow-ups on the same task go to the same session with `send_message_to_chat_session`; never open a second chat for one task. **Re-arm `callbackMode: "supervise"` on every follow-up send** — the parameter defaults to `none` and the create-time setting does not carry over, so omitting it silently drops that turn's completion callback (validated 2026-11-19; repeated 2026-11-21).

The contract in `references/delegate-new-chat.md` § Agent-specific procedure still applies: open once per chat, a quiet transcript while running is normal, and the watcher finds the chat by its opening time.

## External CLI dispatch

The shared flows (Cursor, Claude Code, Codex) live in `references/external-cli-dispatch.md` — read it for every external-CLI dispatch (trigger phrases, the required ask, branch discipline, worker context, per-CLI commands, proxy handling, cost policy).

Qoder-specific part: Qoder injects `HTTP_PROXY`/`HTTPS_PROXY` (a loopback authenticated proxy) into the shell session. **Keep them for every external-CLI run**; npm/gradle/node-test runs clear them. This PC cannot reach OpenAI directly, so clearing the vars makes the CLIs loop `ERROR: Reconnecting... n/5` (verified 2026-11-23). The proxy app itself must also be running — the shared file's stalled-run diagnosis applies.

## Question cards

The question-card tool in this app is `AskUserQuestion`: 1 to 4 questions per call, 2 to 4 preset options each, and the user can always type a different answer. Every question that can carry preset answers goes through it, including a closing "do you want me to ...?" at the end of a reply; never write such a question as plain text. Batch every open decision of the turn into one call.
