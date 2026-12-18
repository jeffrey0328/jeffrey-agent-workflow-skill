# Cross-reference map

Records **who references each tracked file** and whether the reference is to the **whole file** or a **specific section (§)**.

**How to read:** Grep `^## ` for the target filename, then read only its row group.

## Maintenance rule (required)

- **Before editing** any file listed below (rename, move, delete, or rename/remove a `##` / `§` heading that appears in the Scope column), **read this record first** and update every listed referencer.
- **After editing**, keep this record in sync.
- **Scope of tracking:** all `references/*.md`, `scripts/*`, `examples/*`, and `kind.txt`. `SKILL.md` / `README.md` / `README-EN.md` appear as **referencers** only.

## references/

### startup-and-layout.md
| Referenced by | Scope |
|---------------|------|
| `SKILL.md` § Start of conversation + § Layout + § Install paths + § Projects | Matching sections; existing hub citations still route to these sections |
| **Cites:** `references/` file index; `examples/agent-adapter.md` and `examples/project-rule-bootstrap.mdc`; `memory/pitfalls.md` § Distilled; `kind.txt`; sibling `jeffrey-agent-check-skill/references/skill-authoring.md` § Experience records | § Layout |

### git-workflow.md
| Referenced by | Scope |
|---------------|------|
| `SKILL.md` § Git workflow + § Privacy in committed content + § Pull requests | Matching sections |
| `references/tier-models.md` § Switching models (separate checkouts for independent branch work) | § Git workflow |
| `references/verification.md` § Demo video for acceptance (separate checkout for recording) | § Git workflow |
| **Cites:** `references/external-cli-dispatch.md` § Branch discipline; `references/tier-models.md` § New-project ask; sibling `jeffrey-agent-check-skill/references/rule-norms.md` § Which home | § Git workflow |
| **Cites:** sibling `jeffrey-agent-toolbox-skill/references/private-input.md` | § Privacy in committed content |
| **Cites:** `SKILL.md` § Asking the user; sibling `jeffrey-agent-check-skill/references/preferences.md` § Working style; the repository's `AGENTS.md` | § Pull requests |

### configuration-updates.md
| Referenced by | Scope |
|---------------|------|
| `SKILL.md` § Installing external skills and plugins + § Updating skills + § Memory updates | Matching sections |
| **Cites:** `references/tier-models.md` § Not configured here; `SKILL.md` § Asking the user + § Privacy in committed content + § Install paths; sibling `jeffrey-agent-check-skill/references/common.md`, `jeffrey-agent-check-skill/references/skill-authoring.md` and `jeffrey-agent-check-skill/references/memory-norms.md` § Write | § Updating skills / § Memory updates |

### conversation-norms.md
| Referenced by | Scope |
|---------------|------|
| `SKILL.md` § Suspended content + § Asking the user + § Language + § Unrelated input + § Research and evidence | Matching sections |
| `references/workflow.md` § Workflow, step 1 | § Asking the user |
| `references/tier-models.md` § Values + § Pre-dispatch checks (C5) | § Asking the user (the provider ask repeats by the user's standing choice) |
| **Cites:** `<agent>-spec.md` § Dispatch window (where present); `stride-workbench`; `references/delegate-new-chat.md` § Agent-specific procedure | § Suspended content / § Asking the user / § Language / § Unrelated input |

### workflow.md
| Referenced by | Scope |
|---------------|------|
| `SKILL.md` § Workflow | Whole file |
| **Cites:** `references/tier-models.md`, `references/chat-workflow.md`, `references/agent-shapes.md`, `references/requirements-interview.md`, `references/project-without-board.md`, `references/delegate-new-chat.md`, `references/conversation-norms.md` § Asking the user, `references/verification.md`, `references/git-workflow.md` § Git workflow, `SKILL.md` § Agent-specific spec index + § Pull requests + § Asking the user, `stride-workbench`, `stride-toolbox` `run_checks.py` | Workflow and dispatch |

### cross-reference.md (this file)
| Referenced by | Scope |
|---------------|------|
| `references/startup-and-layout.md` § Layout | Whole file |
| sibling `jeffrey-agent-check-skill/references/skill-authoring.md` § Exploration checklist (read before editing any skill) | Whole file |

### library-structure.md
| Referenced by | Scope |
|---------------|------|
| `SKILL.md` § Rules, Skills and repos route row | Whole file |
| `references/startup-and-layout.md` § Layout | Whole file |
| `README.md` / `README-EN.md` (功能介绍 / Features, 怎么用 / How to use, 常见改动 / Common changes) | Whole file |
| **Cites:** `local.md` key `COMMON_LIBRARY_ROOT` (see `local.example.md`) | § Creating a library |

### project-rules.md
| Referenced by | Scope |
|---------------|------|
| `SKILL.md` § Rules, Skills and repos route row | Whole file (§1.0 / §1.1.1) |
| `README.md` / `README-EN.md` (Rules, Skills and repos / 「规则、Skill 和仓库」) | Whole file |
| sibling `jeffrey-agent-check-skill/references/content-boundaries.md` § Rule vs Skill triage (heuristic) + § Rule creation workflow | §1.1.1 |
| sibling `jeffrey-agent-check-skill/references/common.md` § Positive / negative norms | § Writing norms |
| `references/tier-models.md` § Fallback (failure triage before fallback) | § 12 Acceptance and maintenance practices |
| `references/project-without-board.md` § Task store (dispatch record) + § Unchanged (locked scripts, regression, batch cap) | § 12 Acceptance and maintenance practices |
| **Cites:** `examples/agent-adapter.md`, `examples/project-rule-bootstrap.mdc` | Templates |

### repo-exploration.md
| Referenced by | Scope |
|---------------|------|
| `SKILL.md` § Rules, Skills and repos route row | Whole file |
| `README.md` / `README-EN.md` (Rules, Skills and repos / 「规则、Skill 和仓库」) | Whole file |
| sibling `jeffrey-agent-check-skill/references/skill-authoring.md` § Exploration checklist (large repos) | Whole file |
| sibling `jeffrey-agent-check-skill/examples/agent-snippet.md` | Pointer |

### delegate-new-chat.md
| Referenced by | Scope |
|---------------|------|
| `SKILL.md` § Rules, Skills and repos route row; `references/workflow.md` § Workflow step 4; `references/chat-workflow.md` § Steps 3; `references/conversation-norms.md` § Unrelated input | Handoff and dispatch / § Agent-specific procedure |
| `references/tier-models.md` § Switching models (new-chat route) | Handoff and dispatch |
| `README.md` / `README-EN.md` (Features / Common changes / 「功能介绍」/「常见改动」) | Whole file |
| `stride-workbench` `references/dispatch.md` (intro + § What to do) + `references/workflow.md` § Handoff and checks › Dispatch | Points to the app spec via § Agent-specific procedure (pointer) |
| `<agent>-spec.md` on each agent's base branch | § Agent-specific procedure (contract); each spec carries its own execution details |
| **Cites:** `SKILL.md` § Agent-specific spec index + § Updating skills / § Pull requests (Steps › Finish); `references/tier-models.md` § Switching models (intro); sibling `jeffrey-agent-check-skill/references/content-boundaries.md` § Where agent-specific content lives; `stride-workbench` `references/dispatch.md` (board flow) | Pointer |

### external-cli-dispatch.md
| Referenced by | Scope |
|---------------|------|
| `SKILL.md` § Rules, Skills and repos route row; `references/startup-and-layout.md` § Layout | Whole file |
| `references/git-workflow.md` § Git workflow (project trunk content: merge the trunk in before cutting) | § Branch discipline |
| `README.md` / `README-EN.md` (Features / How to use / Common changes / 「功能介绍」/「怎么用」/「常见改动」) | Whole file |
| `<agent>-spec.md` on each agent's base branch (external-CLI section; Model selection) | Pointer to the shared flows; § Dispatch choices + § Worker context; the spec keeps only host-specific details |
| `references/tier-models.md` | § Dispatch choices (CLI list, thinking level and forwarding mode asked) |
| **Cites:** sibling `jeffrey-agent-check-skill/references/common.md` § Agent-app names (dispatch-target exemption); the current agent app's spec (host-injected proxy env); `SKILL.md` § Git workflow + § Pull requests (§ Branch discipline) + § Start of conversation (§ Worker context: synced checkout before pointing a worker at it; § Branch discipline: the update flow when the base lags the trunk) + § Unrelated input › Every new chat is announced (§ Worker context: a new session is logged and told); `stride-workbench` § Handoff and checks (§ Worker context reading list: acceptance evidence); `references/tier-models.md` (§ Dispatch choices: configured tier settles the model) + § Fallback (§ Codex CLI: no quota card for `design`; § Worker context: a model switch opens a new session); `references/external-worker.md` (§ Worker context: first line of the brief); `jeffrey-agent-check-skill` authoring spec and check gate (§ Worker context reading list) | Pointer |

### external-worker.md
| Referenced by | Scope |
|---------------|------|
| `references/external-cli-dispatch.md` § Worker context (first line of every brief, by absolute path) | Whole file |
| `references/startup-and-layout.md` § Layout | Whole file |
| `README.md` / `README-EN.md` (Features / Common changes / 「功能介绍」/「常见改动」) | Whole file |
| `references/agent-shapes.md` § Who does what (limits of every non-host role) | § Scope + § Output |
| **Cites:** `references/tier-models.md` § Switching models (§ Scope: way 2 parallel-pieces exception) | Pointer |

### tier-models.md
| Referenced by | Scope |
|---------------|------|
| `SKILL.md` § Rules, Skills and repos route row; `references/startup-and-layout.md` § Layout; `references/workflow.md` § Workflow step 3 | Whole file; step 3 also § Switching models |
| `references/workflow.md` § When a judgment comes up | § Switching models |
| `references/configuration-updates.md` § Updating skills + § Memory updates (writers) | § Not configured here |
| `references/git-workflow.md` § Git workflow (first creation of `<agent>/main`) | § New-project ask |
| `scripts/tier_check.py` (key set, value shape, override rule as checks) | § Tier set + § Values + § Pre-dispatch checks |
| `references/delegate-new-chat.md` intro + § Stride task dispatch; `references/chat-workflow.md` § Steps 3 | § Switching models |
| `references/external-worker.md` § Scope (a worker's subagent batch for its own task's pieces) | § Switching models |
| `references/external-cli-dispatch.md` § Dispatch choices | Whole file |
| `references/external-cli-dispatch.md` § Codex CLI (quota card skips `design`) + § Worker context (model switch → new session) | § Fallback |
| `README.md` / `README-EN.md` (Features / Common changes / 「功能介绍」/「常见改动」) | Whole file |
| `<agent>-spec.md` on each agent's base branch (Model selection) | Whole file; § Fallback from the dispatch steps; § Switching models from the subagent-pinning status |
| `references/chat-workflow.md` intro + § Shared mechanics | Whole file |
| `references/chat-workflow.md` § Steps 1 (the main chat works out the how-to; no tier judgment) | § Tier set (Which tier applies) |
| `references/chat-workflow.md` § Shared mechanics | § Switching models |
| `references/chat-workflow.md` § Steps 4 (failed rounds) | § Fallback |
| `references/project-without-board.md` § Unchanged | § Tier set + § Pre-dispatch checks + § Fallback + § Switching models |
| `references/agent-shapes.md` § Tiers as roles + § Translation + § Who does what + § Unchanged in both shapes | § Tier set (incl. Not configured here) + § Main chat + § Pre-dispatch checks + § Switching models + § Values + § Fallback |
| `references/verification.md` § Second opinion | § Switching models › Second opinion |
| `references/project-rules.md` § Acceptance and maintenance practices (early takeover and delegated pieces) | § Fallback |
| **Cites:** `SKILL.md` § Agent-specific spec index (§ Switching models: subagent pinning per app) + § Updating skills + § Asking the user (§ Values + C5: the provider ask is a fresh pick every dispatch); `references/external-cli-dispatch.md` § Dispatch choices (CLI list, thinking level and forwarding mode asked); `references/project-rules.md` § Acceptance and maintenance practices (failure triage before fallback); `references/chat-workflow.md` (§ Tier set Which tier applies + Not configured here: the standalone-chat flow); `references/agent-shapes.md` § Translation (§ Switching models: both ways carried by roles) | Pointer |

### requirements-interview.md
| Referenced by | Scope |
|---------------|------|
| `SKILL.md` § Rules, Skills and repos route row; `references/workflow.md` § Workflow step 1; `references/startup-and-layout.md` § Layout | Whole file |
| `README.md` / `README-EN.md` (Features / 「功能介绍」 first bullet) | Whole file |
| `jeffrey-product-dev-skill` `references/intake.md` (topics fill this flow) | Whole file |
| **Cites:** `SKILL.md` § Asking the user + § Language + § Workflow step 2 | Pointer |

### chat-workflow.md
| Referenced by | Scope |
|---------------|------|
| `SKILL.md` § Workflow; `references/workflow.md` opening route; `references/startup-and-layout.md` § Layout | Whole file |
| `references/tier-models.md` § Tier set (Which tier applies; Not configured here) | Whole file |
| `references/project-without-board.md` § Task store (standalone-chat entries) | Whole file |
| `README.md` / `README-EN.md` (Features / 「功能介绍」 workflow bullet, trailing pointer) | Whole file |
| **Cites:** `SKILL.md` § Workflow (project flow; § Steps 3: › When a judgment comes up) + § Pull requests (non-project row) + § Asking the user; `references/tier-models.md` (whole) + § Tier set + § Switching models + § Fallback; `references/project-without-board.md` § Task store (§ Steps 3: `S` entries) | Pointer |

### project-without-board.md
| Referenced by | Scope |
|---------------|------|
| `SKILL.md` § Rules, Skills and repos route row; `references/workflow.md` § Workflow step 2; `references/startup-and-layout.md` § Layout | Whole file |
| `references/agent-shapes.md` § Who does what (acceptance bookkeeping without the board) | Whole file |
| `references/chat-workflow.md` § Steps 3 (in-project standalone record) | § Task store |
| `README.md` / `README-EN.md` (Features / 「功能介绍」 workflow bullet, trailing pointer) | Whole file |
| **Cites:** `SKILL.md` § Workflow + § Asking the user + § Git workflow (project trunk content; branch path; § Task store: `S` entry branch naming); `stride-workbench` (board detection); `references/tier-models.md` § Tier set + § Pre-dispatch checks + § Fallback; `references/project-rules.md` § Acceptance and maintenance practices; `references/chat-workflow.md` (§ Task store: standalone-chat entries) | Pointer |

### agent-shapes.md
| Referenced by | Scope |
|---------------|------|
| `SKILL.md` § Rules, Skills and repos route row; `references/workflow.md` intro; `references/startup-and-layout.md` § Layout | Whole file |
| `references/tier-models.md` § Switching models (both ways carried by roles) | § Translation |
| `README.md` / `README-EN.md` (Features / 「功能介绍」 workflow bullet, trailing pointer) | Whole file |
| `<agent>-spec.md` on a role-based agent's base branch, once one exists (app shape, role creation, role-model pinning status) | Whole file |
| **Cites:** `SKILL.md` § Agent-specific spec index + § Unrelated input (Every new chat is announced) + § Workflow › When a judgment comes up + § Memory updates + § Git workflow + § Pull requests; `references/tier-models.md` § Tier set + § Main chat + § Pre-dispatch checks + § Switching models + § Values + § Fallback; `references/project-without-board.md`; `references/external-worker.md` § Scope + § Output | Pointer |

### verification.md
| Referenced by | Scope |
|---------------|------|
| `references/workflow.md` § Workflow step 5 | Whole file; step 5 points at it |
| `SKILL.md` § Rules, Skills and repos route row | Whole file |
| `references/startup-and-layout.md` § Layout | Whole file |
| `README.md` / `README-EN.md` (功能介绍 / Features, 常见改动 / Common changes) | Whole file |
| `references/unattended-runs.md` § Earn the trust first | Whole file |
| `references/project-rules.md` § 12 Acceptance and maintenance practices | § Verification artifacts outlive the run |
| `references/tier-models.md` § Switching models › Second opinion | § Second opinion |
| **Cites:** `references/tier-models.md` § Switching models; `stride-toolbox` `run_checks.py` (script checks stay the floor); `references/git-workflow.md` § Git workflow (§ Demo video for acceptance: clean copy, temporary files); sibling `jeffrey-agent-toolbox-skill` `references/desktop-app-recording.md` + `references/browser-capture.md` (§ Demo video for acceptance: the recording procedure) | Pointer |

### corrections.md
| Referenced by | Scope |
|---------------|------|
| `SKILL.md` § Rules, Skills and repos route row | Whole file |
| `references/startup-and-layout.md` § Layout | Whole file |
| `README.md` / `README-EN.md` (功能介绍 / Features, 常见改动 / Common changes) | Whole file |
| sibling `jeffrey-agent-check-skill/references/agent-check.md` § Flow + § Must | § From the first correction (check placement by scope) |
| sibling `jeffrey-agent-check-skill/references/hub-norms.md` § Must | § From the first correction (check placement by scope) |
| **Cites:** sibling `jeffrey-agent-check-skill/references/de-prose-audit.md` (§ De-prose audit: trigger + pointer); sibling `jeffrey-agent-check-skill/scripts/run_agent_check.py` (§ The rule table: the table shape the check script reads) | Pointer |

### unattended-runs.md
| Referenced by | Scope |
|---------------|------|
| `SKILL.md` § Rules, Skills and repos route row | Whole file |
| `references/startup-and-layout.md` § Layout | Whole file |
| `README.md` / `README-EN.md` (功能介绍 / Features, 常见改动 / Common changes) | Whole file |
| **Cites:** `references/verification.md` (the verification means an unattended run needs) | Pointer |

### update-loop.md
| Referenced by | Scope |
|---------------|------|
| `SKILL.md` § Rules, Skills and repos route row | Whole file |
| `references/startup-and-layout.md` § Layout | Whole file |
| `README.md` / `README-EN.md` (功能介绍 / Features) | Whole file |
| sibling `jeffrey-agent-check-skill/scripts/run_agent_check.py` (`evolving-loop` check) | Whole file (its presence) |
| **Cites:** sibling `jeffrey-agent-check-skill/references/skill-authoring.md` § Experience records + § Skill kind; `references/corrections.md` § From the first correction; `memory/pitfalls.md`; `references/git-workflow.md`, `references/conversation-norms.md`, `references/project-rules.md`, `references/external-cli-dispatch.md` (the domains it watches) | Pointer |

## examples/

### agent-adapter.md
| Referenced by | Scope |
|---------------|------|
| `references/project-rules.md` (adapter steps + templates table + DoD) | Whole file |
| `references/startup-and-layout.md` § Layout | Whole file |

### project-rule-bootstrap.mdc
| Referenced by | Scope |
|---------------|------|
| `references/project-rules.md` templates table | Whole file |
| `references/startup-and-layout.md` § Layout | Whole file |

## kind.txt
| Referenced by | Scope |
|---------------|------|
| `references/startup-and-layout.md` § Layout | Whole file |
| sibling `jeffrey-agent-check-skill/references/skill-authoring.md` § Skill kind | Whole file |

## memory/

### pitfalls.md
| Referenced by | Scope |
|---------------|------|
| `references/startup-and-layout.md` § Layout; `references/update-loop.md` (Record step) | § Distilled + matching records |
| sibling `jeffrey-agent-check-skill/references/skill-authoring.md` § Experience records | Whole file (layout) |
| **Cites:** `SKILL.md` § Start of conversation; `references/external-cli-dispatch.md` § Proxy env | Pointer |

## scripts/

### git_state.py / test_git_state.py
| Referenced by | Scope |
|---------------|------|
| `references/git-workflow.md` § Git workflow (before any piece of work; branch names) | Whole file (usage) |
| `references/startup-and-layout.md` § Start of conversation + § Layout | Whole file (flags and moves) |
| `references/external-cli-dispatch.md` § Branch discipline | Whole file (start branch, branch name) |
| sibling `jeffrey-agent-check-skill/scripts/run_agent_check.py` (`sync` check) | Whole file (called as a subprocess) |
| `test_git_state.py` | `git_state.py` (tests) |
| `scripts/git_land.py` | `git_state.py` (`check`, `branches`, `count`, `exists`, `git`, `MOVES`; one decision rule for base vs. no base) |

### git_land.py / test_git_land.py
| Referenced by | Scope |
|---------------|------|
| `references/git-workflow.md` § Git workflow (Default flow) | Whole file (usage) |
| `references/startup-and-layout.md` § Layout | Whole file |
| `memory/pitfalls.md` (hand-written landing function entry) | Whole file |
| `README.md` / `README-EN.md` (功能介绍 / Features) | Whole file |
| **Cites:** `scripts/git_state.py` (`check`, `branches`, flags, helpers) | Import |
| `test_git_land.py` | `git_land.py` (tests; a fake `gh` stands in, the real one is never called) |

### check_reply.py / test_check_reply.py
| Referenced by | Scope |
|---------------|------|
| `SKILL.md` (Every report) | Whole file (usage) |
| `references/conversation-norms.md` § Language (Report shape) | Whole file (what is checked) |
| `memory/pitfalls.md` (reports written in the wrong language and shape) | Whole file |
| `test_check_reply.py` | `check_reply.py` (tests; the rejected 2026-12-12 report is the regression) |

### tier_check.py / test_tier_check.py
| Referenced by | Scope |
|---------------|------|
| `references/tier-models.md` § Pre-dispatch checks (C1-C5) | Whole file (usage and flags) |
| `references/startup-and-layout.md` § Start of conversation (step 5) + § Layout | Whole file |
| `README.md` / `README-EN.md` (功能介绍 / Features) | Whole file |
| **Cites:** `references/tier-models.md` § Tier set + § Values + § Layering and merge (the key set, the value shape, the override rule, the provider pick); `<agent>-spec.md` § Tier configuration files (file paths, where present) + the pool section (the provider separator, where present) | Pointer |
| `test_tier_check.py` | `tier_check.py` (tests; temp files only) |
