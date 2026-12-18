# Tier models: tier → model configuration

Which model fills each workflow tier, how the configuration is layered, how a new project picks its values, and the checks run before every dispatch (the user's workflow review, 2026-11-25). Paths, the model-pool enumeration and the call that starts a run on a model are app-specific: read the current agent app's spec (`SKILL.md` § Agent-specific spec index).

| When | Read |
| --- | --- |
| Picking the model for any tier | § Tier set, § Values |
| Opening a main chat | § Tier set (`advanced`), § Main chat |
| First creation of `<agent>/main` in a project | § New-project ask |
| Before every dispatch | § Pre-dispatch checks |
| Two failed rounds on one problem (acceptance, or failures the user declares) | § Fallback |
| Work needs another model or tier | § Switching models |
| A model is offered by several providers | § Values (the provider pick), § Pre-dispatch checks (C5) |

## Tier set

This table is the authoritative key set. Every global file carries exactly these four keys (2026-12-11: the old `host` and `decompose` keys are gone, their duties are `advanced`'s; and no task is split into a `纯执行` or `高级` execution tier any more).

| Key | Tier | Duty | Starting suggestion |
| --- | --- | --- | --- |
| `advanced` | 高级 | The main chat itself, and the only tier that judges; it does no execution (below). It plans: aligns the requirements, splits the work, writes every task's Handoff plan and the acceptance scripts. It takes every judgment an executor reports, and accepts the work: re-runs the checks itself and reads the verification artifacts. It dispatches, attributes failures, judges whether a question goes to the user, matches past memory and triggers a re-split. It also writes memory, rules and skills (see Not configured here). When `pure` has failed twice on one problem it takes that problem over and fixes it (§ Fallback). The model must read images when the work works from images — a duty note, not a check | `claude-sonnet-5-5`, run by the app |
| `pure` | 执行 | The execution of every task, with no per-task choice of tier: edits, moves, implementation, running the prepared checks, reporting. The key keeps its old name so existing files stay valid. A run that meets something needing judgment that its Handoff does not settle stops and hands it back to `advanced` | `claude-haiku-5-5`, run by the app |
| `design` | 设计出图 | First-pass image generation for design-class tasks, and revisions from the user's annotations (a revision continues the same generation session). Never falls back: iteration is the user's feedback loop, not a model failure | `gpt-6.2-sol` through the `codex` CLI's built-in image generation (the slug exactly as `codex debug models` lists it) |
| `fallback` | 兜底 | Takes a problem over after `advanced` has also failed two rounds on it (§ Fallback); never takes a `design` task | `claude-opus-5-5`, run by the app |

A file written under the old six-key set still carries `host` and `decompose`. C1 reports them as unknown keys and asks whether to delete them; the user also decides whether `advanced` takes either old value, since it now carries both duties.

Which tier applies:

- There is no tier mark and no per-task tier judgment (2026-12-11). Every task's execution goes to `pure`; judgment, planning and acceptance are `advanced`'s. Task descriptions and `.tasks/` rows carry no `执行档位`; a mark left on an older task is ignored.
- Execution means carrying out a task's changes. The main chat's own work is not execution and stays with it: answering the user, investigating, reading, running checks to verify, writing the plan, writing memory, rules and skills. The one execution `advanced` does itself is the fix after two failed `pure` rounds (§ Fallback).
- Work with no task description — a standalone chat, an unmarked request — is still stated by the user in conversation (2026-11-28). The main chat works out the how-to from what the user said plus its own questions, tells the user the how-to, and starts only after the user confirms; where right or wrong is objectively checkable it writes a locked acceptance script first, and `pure` runs the work against it. A `pure` run that meets a judgment call returns it to the main chat. Flow: `references/workflow.md` § Standalone flow.
- `design` applies when the task explicitly asks for generated images, or the board marks it design-class. Within a design-class task only the generated images are `design` (2026-11-28): an annotation revision to an image stays in its generation session, while restoration in code, edits to restored code, HTML pages and other design pages are ordinary execution on `pure`. A decision still open there stops the run and returns to `advanced`; an accepted design basis that settles every decision lets it run (the user, 2026-12-03).
- `advanced` is the main chat itself; `fallback` is picked by the escalation chain (§ Fallback).

Not configured here:

- Thinking level and forwarding mode of a command-line run — asked every time per `references/external-cli-dispatch.md` § Dispatch choices.
- Writing memory, rules and skills — `advanced` work (2026-11-30, renamed 2026-12-11): the current chat writes directly when it is the main chat; otherwise it may open a new chat on the `advanced` model to write them. The current chat's own model is never checked.
- Acceptance of interactive and standalone work — the user accepts it personally, alongside any script checks. The main chat re-runs the script checks itself, and where no script exists the failures the user declares carry the fallback count (§ Fallback).

## Values

Every tier value is an object with these fields (2026-11-28):

- `model` — the model name. With `run: agent`, exactly as the current agent app shows the model in its pool; never a resolved internal key, a `byok:` key, a UUID or a token. With `run: cli`, a name that the CLI lists.
- `run` — how the model is run: `agent` (the current agent app runs it directly; the default way) or `cli` (an external command line; the alternative path).
- `cli` — only with `run: cli`: one of the CLIs in `references/external-cli-dispatch.md` (`agent`, `claude`, `codex`).

A tier names exactly one way; a model that cannot run that way stops the dispatch and the main chat asks the user, it never switches `run` on its own. `advanced` takes only `run: agent`. `pure` is the only key that may hold a list of such objects: the candidates the user allows, in the user's order; dispatch takes the first one currently available, with no price comparison, and when none is available the main chat stops and asks the user. Every other key holds a single object.

The file holds only the tier mapping: no comment keys, no version key.

**Every value is the user's pick (2026-11-25).** The agent never writes a tier value on its own, into the global file or an override. A review recommendation, an earlier draft or a starting suggestion is not the user's approval: each value goes on the card and is written only after the user answers it.

**The provider is part of the pick (2026-12-15).** Where the current app's pool offers the same model through more than one provider, every candidate on a model card names its provider, and the same model under two providers is two candidates; the provider is the user's to pick, never the agent's. Before every dispatch on such a model the provider is asked again (§ Pre-dispatch checks, C5), even when the tier value already records one: the user's standing choice (2026-12-15), a fresh pick each dispatch rather than a settled question (`references/conversation-norms.md` § Asking the user). The answer settles the provider of this dispatch; it does not rewrite the tier value.

## Main chat

- The main chat is the `advanced` tier (2026-12-11; it was the `host` tier before). Its model is chosen when the chat is opened. A running chat never changes model and never switches mid-way.
- Never judge or report which model the current chat runs on. Tier models decide only the model of a chat or subagent being opened.
- A main chat created automatically (cloud, board) gets its model from whoever creates the session, set to the effective `advanced`.
- No dedicated pre-check — a chat cannot reliably tell which model it runs on, so a check would raise false alarms. C1 covers a missing `advanced` key.

## Layering and merge

Effective value = global file ⊕ project override, per key: a key present in the project override wins, otherwise the global value applies. A list replaces the other side's value whole; lists are never merged item by item.

- Tier configuration is agent-specific (2026-11-25): each agent app keeps its own global file and its own project overrides, filled from its own pool, and never reads another app's. The key set (§ Tier set) is shared by every app; the values never are.
- The global file lives in the user config repo; the project override lives on the project's `<agent>/main`, never on the trunk. Exact paths: the current agent app's spec.
- The project override stores only differences from the global file. A value equal to the global one is not written.
- Project override missing → the project follows the global file. Do not ask.
- Global file missing a key, or missing entirely → stop and fill it (§ Pre-dispatch checks, C1). Never guess and never fall back to a default.

## New-project ask

Trigger: the agent's main chat creates `<agent>/main` in a project for the first time. That moment happens once, so no "asked" marker is kept. At no other time is the ask raised. A project where the agent has no spec file has no `<agent>/main` (`references/git-workflow.md` § Git workflow, Default flow): it never raises the ask and follows the global file.

1. **Card: follow the global table?** The question names the project, states that this agent just created its base branch there, and lists the four current global values. Yes → done, no file. No → continue.
2. **Enumerate the pool** (the agent does this, no question): the current agent app's pool per its spec, plus the model lists of the CLIs in `references/external-cli-dispatch.md` § Dispatch choices.
3. **Ask which external subscriptions are usable now** (multi-select). The answer only shapes the recommendations; record no keys or tokens.
4. **One card, four questions in tier order.** Each question names the tier, its duty and the current global value, then offers three candidates with a one-line factual reason each; the user may also answer "the starting suggestions throughout". `advanced` candidates come from the app pool only; the reason names that this model plans, judges, accepts and runs the main chat. `pure` lists the models suited to execution (work whose Handoff and locked acceptance script settle right or wrong), with no price ranking; the user picks one or more and the order. `design` candidates are models that generate images; the reason names the generation channel.
5. **Write only differences.** Drop every pick equal to the global value; if none is left, write no file. Otherwise write the project override on a task branch and merge it into `<agent>/main` by merge request.

## Pre-dispatch checks

The main chat runs C1 → C5 before **every** dispatch. Any failure blocks the dispatch. The checks run as `scripts/tier_check.py --agent <agent> --project <dir> --pool <file>` (the pool file is the current app's own model list as JSON, written from its lookup; add `--provider-sep <char>` where the app's spec names the separator its pool ids put between provider and model); the main chat acts on its findings as the items below say.

- **C1 Key set.** The global key set equals § Tier set. Missing key → stop; run § New-project ask steps 2–4 for the missing keys only — enumerate the pool, ask which external subscriptions are usable, then the card with three candidates per missing key (starting suggestion from § Tier set) — write the user's picks into the global file, commit and push the config repo as `references/configuration-updates.md` § Updating skills says, then restart at C1. Unknown key → report it and ask on a card whether to delete or rename it.
- **C2 Global values valid.** Every value is an object per § Values with non-empty `model`, a `run` of `agent` or `cli`, and a `cli` field exactly when `run` is `cli`; `advanced` has `run: agent`; `pure` may be a non-empty list of such objects. Failure → handle as a missing key.
- **C3 Project override is a subset of differences.** Project keys ⊆ global keys, and each project value differs from the global one. Unknown key → stop and report. A value equal to the global one → delete it (task branch + merge request into `<agent>/main`) and tell the user; an emptied file is deleted.
- **C4 Names are real.** Every effective `model` with `run: agent` — `advanced` included — appears in this run's live pool enumeration; every `run: cli` entry names a listed CLI and a model that CLI lists. No value matches `^byok:` or a UUID shape; the secret-word scan (`sk-`, `token`) covers the whole value, or only the model part after the provider separator where `--provider-sep` is passed — a provider name may legitimately carry those letters, a model name may not. Name not found → do not guess; replace it through a three-choice card, in the layer it came from. Forbidden pattern → stop, do not commit, replace it with a display name; if already committed, treat it as a leak and report.
- **C5 Provider pick.** Runs where the app's pool ids name the provider through a separator (the separator is in the app's spec, passed as `--provider-sep`). For every effective `run: agent` value that is dispatched — `pure` (each candidate) and `fallback` — the check groups the pool by model name and lists the providers offering it. More than one provider → ask the user on a card which provider this dispatch uses, one option per provider, and dispatch only after the answer. The ask repeats before every dispatch even when the tier value already records a provider (the user's standing choice, 2026-12-15; § Values). `advanced` is the running chat, not a dispatch, and is not checked here; its provider is settled when its chat is opened (§ Values).

## Fallback

**The escalation chain (2026-12-11, replacing the per-tier count of 2026-11-25).** A problem that the executing model changed twice and ran the check both times without a pass moves up one step, in this order: `pure` → `advanced` → `fallback`. The count follows the same problem — a task, or one defect inside it — and each step starts its own count of two. When `fallback` also fails two rounds, stop and hand the decision to the user; nothing escalates further on its own (2026-11-28).

**What counts as a round (2026-12-01).** One round is the executing model — `pure` while it executes, `advanced` or `fallback` once they have taken the problem over — making a change and running the check (the acceptance script, or the tests where the task has none) with no pass. It counts whatever the cause turns out to be — code, environment or spec. It does not count when the executor only investigated or reported without changing anything, or when the main chat or the user merely looked at the result again; the main chat re-checking a claim is verification, not a round.

**Step 1: `advanced` takes the problem over (2026-12-11).** On the second failed `pure` round the main chat fixes the problem itself, in its own chat: it already runs on `advanced`, so no chat switches models, and this fix is the one execution `advanced` does. First it reads the failure logs and acceptance output of both rounds and their diff, classifies each failure as code, environment or spec per `references/acceptance.md` § Acceptance and maintenance practices, and says why the two rounds failed before it changes anything; then it fixes the problem and runs the check. Record the failed `pure` run id and the takeover in the task notes.

**Step 2: `fallback` takes over.** On the second failed `advanced` round the main chat re-dispatches the problem on the `fallback` model in a **new** chat or run; no chat ever switches models mid-way. Record the failed run ids in the task notes. The re-dispatch brief carries the Handoff, the failure logs and acceptance output of every failed round so far, and their diffs — never an old chat itself — and the failure class of each; it requires the new model to first explain why the earlier rounds failed. The class tells the `fallback` model where to look and never keeps a problem off the path.

**Early takeover for whole tasks.** A whole task whose failures come from implementation difficulty rather than from the script or the Handoff may go up to `advanced` before the second round (`references/acceptance.md` § Acceptance and maintenance practices). For a delegated small piece, return the failed check to the execution tier for a correction after the first failed round; the main chat takes over after the second failed round on that problem. An unresolved decision returns to the main chat as a judgment call as soon as it is found.

**Standalone work counts declared failures (2026-11-26).** Standalone work — a standalone chat, an unmarked request — that has no acceptance script counts each failure the user declares in conversation after the executor changed something as one round on the step the work is running; where the main chat wrote an acceptance script, failed rounds are settled by that script, as for board tasks. Two rounds on the same step move the problem up the same chain through the same failure classification in the brief, with the brief carrying the two failures the user declared (the user's words and what was attempted each round) in place of the script output. `design` stays exempt (below).

**Design never falls back (2026-11-25).** A design-class task never takes this path: iteration means the user annotates in the same generation session and the session revises directly from those annotations; switching the generation model is something only the user may propose, never an action a rule triggers.

## Switching models

A running chat never changes model (§ Main chat). The tier determines who does the work and on which model; the current app's capabilities determine how it runs.

1. **A new chat or run** — use this if the app cannot run the execution task through a subagent with the selected model, required tools, workspace and evidence return, or if the user asks for a new chat. Follow `references/delegate-new-chat.md`. The `fallback` takeover still uses a fresh chat or run (§ Fallback). A configured external command-line run follows `references/external-cli-dispatch.md` § Dispatch choices.
2. **A subagent** — the default for `pure` execution where supported, for a whole task or a piece of one. The main chat gives the executor a Handoff, including fixed inputs, allowed paths, expected outputs and checks. For independent pieces, run them concurrently using the test below. The executor returns the artifacts, check results and open issues. The main chat reads the evidence and decides acceptance; an executor that delegates pieces includes their results in its report. For failed checks, see § Fallback. The main chat may also use a subagent for a short second opinion on a judgment, keeping the decision itself.

**Deciding what can run in parallel.** Apply this test to whole tasks and small pieces before dispatch:

1. List each piece's required inputs, files and state it can write (including generated outputs and temporary files), and shared tools or resources it needs.
2. Mark pieces independent when their inputs are ready, none relies on an unfinished result from another, each writes to a separate destination, their use of exclusive resources does not overlap, and each result can be checked separately and integrated safely. Shared read-only inputs are fine. A shared editor, database, port or other exclusive resource requires isolation or serial use; separate working directories alone do not isolate those resources.
3. Run all ready, independent pieces concurrently within the tool and project limits. When capacity is limited, start as many as fit and start the remaining ready pieces as slots open. Order the dependent work and shared writes. If several pieces contribute to one artifact, give each a separate output and schedule one integration step after they finish. For independent branch-based tasks needing separate checkouts, see `references/git-workflow.md` § Git workflow. Separate worktrees isolate files during execution; check overlapping merge changes before treating the work as independent.

**Second opinion (2026-12-07).** A contested decision or a review may ask for a second opinion: the same brief runs on a model from another vendor, through whichever of the two ways the current agent app supports. The model is the user's pick, never the agent's, and a second opinion never changes who carries a task. The chat that asked for it owns the result: it reads the second opinion and writes its own summary. Verification-side use: `verification.md` § Second opinion.

Read the current app's spec for supported dispatch methods and verified model pinning (`SKILL.md` § Agent-specific spec index). If subagent model pinning is unavailable, use the supported new-chat or role-session route on the selected model. On a role-based app both ways are carried by roles (`references/agent-shapes.md` § Translation).
