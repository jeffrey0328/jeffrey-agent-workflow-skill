# Tier models: tier → model configuration

Which model fills each workflow tier, how the configuration is layered, how a new project picks its values, and the checks run before every dispatch (the user's workflow review, 2026-11-25). Paths, the model-pool enumeration and the call that starts a run on a model are app-specific: read the current agent app's spec (`SKILL.md` § Agent-specific spec index).

| When | Read |
| --- | --- |
| Picking the model for any tier | § Tier set, § Values |
| Opening a main chat | § Tier set (`host`), § Host |
| First creation of `<agent>/main` in a project | § New-project ask |
| Before every dispatch | § Pre-dispatch checks |
| Two failed rounds (acceptance, or failures the user declares) | § Fallback |
| Work needs another model or tier | § Switching models |

## Tier set

This table is the authoritative key set. Every global file carries exactly these six keys (the host judges the tier and confirms it with the user itself, 2026-11-28).

| Key | Tier | Duty | Starting suggestion |
| --- | --- | --- | --- |
| `host` | 调度 | The main chat itself: dispatches tasks, judges which tier work belongs to and confirms it with the user, attributes failures, judges whether a question goes to the user, matches past memory, triggers a re-split. Also writes memory, rules and skills (see Not configured here) | `claude-sonnet-5-5`, run by the app |
| `decompose` | 拆解 | First split of the work into tasks, including the design of the acceptance scripts | `claude-opus-5-5`, run by the app |
| `advanced` | 高级 | Tasks marked `执行档位：高级`, or work the host judges `advanced` because it still needs judgment — deciding scope, approach, interface or visual direction. The tier follows the need for judgment, not the kind of work (the user, 2026-12-03): design restoration in code, edits to restored code and design pages are `advanced` only while decisions remain open; an accepted design basis that settles every decision makes that work `pure`. The model must read images when the work works from images — a duty note, not a check | `claude-sonnet-5-5`, run by the app |
| `pure` | 纯执行 | Tasks marked `执行档位：纯执行`, or work the host judges `pure` because a locked acceptance script settles right or wrong objectively. A `pure` run that meets something needing judgment hands it back to the host | `claude-haiku-5-5`, run by the app |
| `design` | 设计出图 | First-pass image generation for design-class tasks, and revisions from the user's annotations (a revision continues the same generation session). Never falls back: iteration is the user's feedback loop, not a model failure | `gpt-6.2-sol` through the `codex` CLI's built-in image generation (the slug exactly as `codex debug models` lists it) |
| `fallback` | 升级兜底 | Re-dispatch after two failed rounds on one model (acceptance, or failures the user declares); never takes a `design` task | `claude-opus-5-5`, run by the app |

Which tier applies:

- The task description carries only the two execution marks (`纯执行` / `高级`).
- Work with no task description — a standalone chat, an unmarked request — is still stated by the user in conversation (2026-11-28). The host judges the tier from what the user said plus its own questions, tells the user the how-to and the tier, and starts only after the user confirms; `pure` work that needs a locked acceptance script gets one written first. A `pure` run that meets a judgment call returns it to the host. Flow: `references/chat-workflow.md`.
- `design` applies when the task explicitly asks for generated images, or the board marks it design-class. Within a design-class task only the generated images are `design` (2026-11-28): an annotation revision to an image stays in its generation session, while restoration in code, edits to restored code, HTML pages and other design pages follow the judgment test — `advanced` while decisions remain open, `pure` when an accepted design basis settles every decision (the user, 2026-12-03) — and the build on the device follows the task's execution mark.
- `host` is the main chat itself; `decompose` and `fallback` are picked by workflow stage.

Not configured here:

- Thinking level and forwarding mode of a command-line run — asked every time per `references/external-cli-dispatch.md` § Dispatch choices.
- Writing memory, rules and skills — `host` work (2026-11-30): the current chat writes directly when it is already doing `host` work; otherwise it may open a new chat on the `host` model to write them. The current chat's own model is never checked.
- Acceptance of interactive and standalone work — the user accepts it personally, alongside any script checks. Its tier comes from the host's judgment confirmed with the user (Which tier applies, above, and `references/chat-workflow.md`), and where no script exists the failures the user declares carry the fallback count (§ Fallback).

## Values

Every tier value is an object with these fields (2026-11-28):

- `model` — the model name. With `run: agent`, exactly as the current agent app shows the model in its pool; never a resolved internal key, a `byok:` key, a UUID or a token. With `run: cli`, a name that the CLI lists.
- `run` — how the model is run: `agent` (the current agent app runs it directly; the default way) or `cli` (an external command line; the alternative path).
- `cli` — only with `run: cli`: one of the CLIs in `references/external-cli-dispatch.md` (`agent`, `claude`, `codex`).

A tier names exactly one way; a model that cannot run that way stops the dispatch and the host asks the user, it never switches `run` on its own. `host` takes only `run: agent`. `pure` is the only key that may hold a list of such objects: the candidates the user allows, in the user's order; dispatch takes the first one currently available, with no price comparison, and when none is available the host stops and asks the user. Every other key holds a single object.

The file holds only the tier mapping: no comment keys, no version key.

**Every value is the user's pick (2026-11-25).** The agent never writes a tier value on its own, into the global file or an override. A review recommendation, an earlier draft or a starting suggestion is not the user's approval: each value goes on the card and is written only after the user answers it.

## Host

- The main chat's model is chosen when the chat is opened. A running chat never changes model and never switches mid-way.
- Never judge or report which model the current chat runs on. Tier models decide only the model of a chat or subagent being opened.
- A main chat created automatically (cloud, board) gets its model from whoever creates the session, set to the effective `host`.
- No dedicated pre-check — a chat cannot reliably tell which model it runs on, so a check would raise false alarms. C1 covers a missing `host` key.

## Layering and merge

Effective value = global file ⊕ project override, per key: a key present in the project override wins, otherwise the global value applies. A list replaces the other side's value whole; lists are never merged item by item.

- Tier configuration is agent-specific (2026-11-25): each agent app keeps its own global file and its own project overrides, filled from its own pool, and never reads another app's. The key set (§ Tier set) is shared by every app; the values never are.
- The global file lives in the user config repo; the project override lives on the project's `<agent>/main`, never on the trunk. Exact paths: the current agent app's spec.
- The project override stores only differences from the global file. A value equal to the global one is not written.
- Project override missing → the project follows the global file. Do not ask.
- Global file missing a key, or missing entirely → stop and fill it (§ Pre-dispatch checks, C1). Never guess and never fall back to a default.

## New-project ask

Trigger: the agent's main chat creates `<agent>/main` in a project for the first time. That moment happens once, so no "asked" marker is kept. At no other time is the ask raised.

1. **Card: follow the global table?** The question names the project, states that this agent just created its base branch there, and lists the six current global values. Yes → done, no file. No → continue.
2. **Enumerate the pool** (the agent does this, no question): the current agent app's pool per its spec, plus the model lists of the CLIs in `references/external-cli-dispatch.md` § Dispatch choices.
3. **Ask which external subscriptions are usable now** (multi-select). The answer only shapes the recommendations; record no keys or tokens.
4. **One card, six questions in tier order.** Each question names the tier, its duty and the current global value, then offers three candidates with a one-line factual reason each; the user may also answer "the starting suggestions throughout". `host` candidates come from the app pool only. `pure` lists the models suited to pure execution (work whose locked acceptance script settles right or wrong objectively), with no price ranking; the user picks one or more and the order. `design` candidates are models that generate images; the reason names the generation channel.
5. **Write only differences.** Drop every pick equal to the global value; if none is left, write no file. Otherwise write the project override on a task branch and merge it into `<agent>/main` by merge request.

## Pre-dispatch checks

The main chat runs C1 → C4 before **every** dispatch. Any failure blocks the dispatch.

- **C1 Key set.** The global key set equals § Tier set. Missing key → stop; run § New-project ask steps 2–4 for the missing keys only — enumerate the pool, ask which external subscriptions are usable, then the card with three candidates per missing key (starting suggestion from § Tier set) — write the user's picks into the global file, commit and push the config repo as `SKILL.md` § Updating skills says, then restart at C1. Unknown key → report it and ask on a card whether to delete or rename it.
- **C2 Global values valid.** Every value is an object per § Values with non-empty `model`, a `run` of `agent` or `cli`, and a `cli` field exactly when `run` is `cli`; `host` has `run: agent`; `pure` may be a non-empty list of such objects. Failure → handle as a missing key.
- **C3 Project override is a subset of differences.** Project keys ⊆ global keys, and each project value differs from the global one. Unknown key → stop and report. A value equal to the global one → delete it (task branch + merge request into `<agent>/main`) and tell the user; an emptied file is deleted.
- **C4 Names are real.** Every effective `model` with `run: agent` — `host` included — appears in this run's live pool enumeration; every `run: cli` entry names a listed CLI and a model that CLI lists. No value matches `^byok:`, a UUID shape, `sk-` or `token`. Name not found → do not guess; replace it through a three-choice card, in the layer it came from. Forbidden pattern → stop, do not commit, replace it with a display name; if already committed, treat it as a leak and report.

## Fallback

**Two failures on either execution tier (2026-11-25, widened 2026-12-01).** `pure` and `advanced` alike: a task whose executing model has changed it twice and run the tests both times without a pass goes to `fallback`. The count is kept per tier, so a task re-marked from `pure` to `advanced` starts a fresh count of two there.

**What counts as a round (2026-12-01).** One round is the executing model making a change and running the check (the acceptance script, or the tests where the task has none) with no pass. It counts whatever the cause turns out to be — code, environment or spec. It does not count when the executor only investigated or reported without changing anything, or when the host or the user merely looked at the result again; the host re-checking a claim is verification, not a round.

On the second failure the main chat re-dispatches the task on the `fallback` model in a **new** chat or run; no chat ever switches models mid-way. Record the old chat or run id in the task notes. The re-dispatch brief carries the Handoff, the failure logs and acceptance output of both rounds, and their diff — never the old chat itself — and requires the new model to first explain why the two earlier rounds failed. Before re-dispatching, classify each failure as code, environment or spec per `references/project-rules.md` § Acceptance and maintenance practices and put the class in the brief; the class tells the `fallback` model where to look and never keeps a task off the `fallback` path. When the `fallback` model also fails two rounds, stop and hand the decision to the user; nothing escalates further on its own (2026-11-28).

**Standalone work counts declared failures (2026-11-26).** Standalone work — a standalone chat, an unmarked request — that has no acceptance script counts each failure the user declares in conversation after the executor changed something as one round on the tier the work is running; where the host wrote an acceptance script, failed rounds are settled by that script, as for board tasks. Two rounds on the same tier escalate to `fallback` through the same new-session re-dispatch and the same failure classification in the brief, with the re-dispatch brief carrying the two failures the user declared (the user's words and what was attempted each round) in place of the script output. `design` stays exempt (below).

**Design never falls back (2026-11-25).** A design-class task never takes this path: iteration means the user annotates in the same generation session and the session revises directly from those annotations; switching the generation model is something only the user may propose, never an action a rule triggers.

## Switching models

A running chat never changes model (§ Host). When work needs another model or another tier's capability, there are exactly two legal ways (2026-11-25):

1. **A new chat or run, re-dispatched** — fallback (§ Fallback) and tier changes. Every task-sized piece of work goes this way; a whole task never goes to a subagent.
2. **A subagent** — a chat spawns a subagent pinned to the needed model; its result comes back to the chat that spawned it. Two uses:
   - **Judgment** — the main chat spawns it for short judgment-type work (one call, one answer).
   - **Parallel small pieces (2026-11-26)** — the main chat, or the chat running a task for the pieces of its own task, runs several small pieces cut out of a piece of work concurrently as one batch, one subagent per piece, each pinned to the effective model of the piece's tier (a `pure` piece on the `pure` value, an `advanced` piece on the `advanced` value). Because subagents share the spawning chat's working tree, that chat spawns a batch only when the pieces touch disjoint files and none needs another's output. A failed piece counts one round on its tier toward § Fallback. A task chat's batch results ride in its report to the host; opening new chats stays with the host (way 1).

**Second opinion (2026-12-07).** A contested decision or a review may ask for a second opinion: the same brief runs on a model from another vendor, through whichever of the two ways the current agent app supports. The model is the user's pick, never the agent's, and a second opinion never changes which tier a task belongs to. The chat that asked for it owns the result: it reads the second opinion and writes its own summary. Verification-side use: `verification.md` § Second opinion.

Whether and how an app pins a subagent to a model is in its spec (`SKILL.md` § Agent-specific spec index). Until the spec records the mechanism as verified, way 2 is unavailable on that app: judgment work also goes through way 1, and no parallel batch runs. On a role-based app both ways are carried by roles (`references/agent-shapes.md` § Translation).
