# Startup and repository layout

| Situation | Read |
| --- | --- |
| First invocation of any skill in a conversation; first turn, before relying on project rules | § Start of conversation |
| Finding file roles, experience records or the cross-reference map before editing | § Layout |
| Installing or locating the canonical checkout | § Install paths |
| Updating a product or project | § Projects |

## Start of conversation

Global rule. A Cloud VM boots from a prebuilt snapshot, so the repositories and skills on it can be hours behind GitHub. Sync a skill's checkout the first time that skill is invoked in a conversation (the `skill` tool call, an `@` or `/` attach, or reading its files), not later and not only on the first turn: the text the invocation returns may already be stale, so the sync is the first action after it, before acting on that text. Later invocations of the same skill in the conversation do not sync again. On the first turn of every conversation, also sync the project repository before relying on any project rule:

1. Run `python scripts/preflight.py --agent <current agent app, lowercase name> --skill <dir> [--skill <dir> ...] [--project <dir>]` once for every checkout you will read or change: this skill, other attached skills, and the project repository. It fetches, fast-forwards a clean checkout that is only behind its remote branch (`git pull --ff-only`), and reports every other flag with its move.
2. Act on what it reports. `OK` and `synced` need nothing more. `needs attention: FLAG...` prints the move for each flag. `BEHIND_TRUNK`: run the update flow first, the project's own trunk-update flow when its rules define one, otherwise merge the trunk into the base branch on a `sync/<agent>-main-trunk-<id>` branch (§ Git workflow, "Merging the trunk into a base branch") and merge that by pull request. `NOT_ON_EXPECTED`, `DETACHED`, `DIRTY`, `EDITING_PROTECTED`, `UNPUSHED`, `NO_UPSTREAM`, `NO_REPO`, `NO_REMOTE` and `FETCH_FAILED`: `references/git-workflow.md` § Git workflow, "Before any piece of work".
3. The script never fast-forwards over uncommitted work or from a work branch (`ON_WORK_BRANCH`); report exceptions in one sentence and continue.
4. If the sync changed this skill or the project's `AGENTS.md`, re-read it before acting.
5. For a project, also run `scripts/tier_check.py --agent <name> --project <project dir>` to see whether the model tiers are set in the current agent and whether the project has an override file (`references/tier-models.md` § Pre-dispatch checks).

A checkout belongs on `<agent>/main` where `origin/<agent>/main` carries `<agent>-spec.md`, otherwise on the trunk (`references/git-workflow.md` § Git workflow, Default flow).

Read a skill file only after you have confirmed it is the synced, latest version. Having run the sync is not proof that it worked:

- The script reports `OK` or `synced` and no remaining flags for that checkout.
- Check that `<skills path>/<name>` really points at that checkout.
- If either check fails, what you would read is a stale copy. Do not treat it as current rules. Fix the sync first, then read.

## Layout

| Path | Role |
| --- | --- |
| `README.md` | Chinese README (default human page); top link jumps to English |
| `README-EN.md` | English README; top link jumps to Chinese |
| `DEVLOG.md` | Chinese update log: newest first, each entry covers what changed, why and files involved |
| `SKILL.md` | Required attachment, situation routes and global command pointer |
| `references/` | `workflow.md`, `conversation-norms.md`, `configuration-updates.md`, `git-workflow.md`, `startup-and-layout.md`, `acceptance.md`, `requirements-interview.md`, `project-without-board.md`, `agent-shapes.md`, `delegate-new-chat.md`, `external-cli-dispatch.md`, `external-worker.md`, `tier-models.md`, `verification.md`, `corrections.md`, `unattended-runs.md`, `update-loop.md` (how this evolving skill takes in what work shows), `cross-reference.md` (cross-reference map) |
| `examples/` | [`case-index.md`](../examples/case-index.md): real cases from this skill's repeated misses, selected by the situation they illustrate |
| `memory/` | `pitfalls.md`: experience records (entry fields Symptom, Cause, Do next time); read its `## Distilled` before the work an entry covers, append what a run showed — layout in `jeffrey-agent-check-skill` `references/skill-authoring.md` § Experience records |
| `scripts/` | `preflight.py` (syncs the checkouts this turn reads before acting on their text; one command instead of the five-step rule) and its test `test_preflight.py`; `git_state.py` (where a checkout rests, whether it is level with the remote and the trunk, the branch name for new work) and its test `test_git_state.py`; `git_land.py` (lands the current work branch by pull request along the Default flow, `--dry-run` shows the steps) and its test `test_git_land.py`; `tier_check.py` (checks C1-C5 on the model tiers: global file, project override, pool names, providers offering one model) and its test `test_tier_check.py`; `check_reply.py` (checks a reply draft for the language and report shape) and its test `test_check_reply.py`; `check_hub.py` (checks this hub's rows and description: every cited path exists, every reference is routed, no broken hub-only citation) and its test `test_check_hub.py` |
| `kind.txt` | Rewrite policy: one line `演进` or `底本` |
| `local.example.md` | Copy to gitignored `local.md` per machine |

## Install paths

| Fleet | Path |
| --- | --- |
| Current agent app | `<skills path>/jeffrey-agent-workflow-skill` (the app's default skills path) |

Repo: `https://github.com/jeffrey0328/jeffrey-agent-workflow-skill`

Only one checkout per machine. On the user's machine it is `<skills path>/jeffrey-agent-workflow-skill`; if it is missing, clone the repo there. On Cloud it is `/agent/repos/jeffrey-agent-workflow-skill`, and `<skills path>/jeffrey-agent-workflow-skill` is a link to it (created by the project's sync script). Edit and push in that one checkout. Do not keep other copies (no project skills directory, no copies under other agent apps).

## Projects

A **product / project** repo (not a skill) carries the same README pair as a skill — `README.md` Chinese (default) + `README-EN.md` English, same facts, links both ways — plus a Chinese `DEVLOG.md`. Everything else in that repo is English.

1. **README.md** (Chinese). Introduce what the project is for. Not a progress dump — that belongs in the update log.
2. **README-EN.md** (English). The same introduction for English readers; top link back to `README.md`.
3. **DEVLOG.md** (Chinese update log). Record how far the work has gotten. Update it when progress changes.

On every project update: check whether `README.md` and `README-EN.md` still describe the project; update `DEVLOG.md` so current progress is not stale. Do not skip this.

File language and the README pair shape follow `/jeffrey-agent-check-skill`; a project's `README.md` stays Chinese by default.
