# Cross-reference map

Records **who references each tracked file** and whether the reference is to the **whole file** or a **specific section (§)**.

**How to read:** Grep `^## ` for the target filename, then read only its row group.

## Maintenance rule (required)

- **Before editing** any file listed below (rename, move, delete, or rename/remove a `##` / `§` heading that appears in the Scope column), **read this record first** and update every listed referencer.
- **After editing**, keep this record in sync.
- **Scope of tracking:** all `references/*.md`, `scripts/*`, `examples/*`, and `kind.txt`. `SKILL.md` / `README.md` / `README-EN.md` appear as **referencers** only.
- Project rules, repo exploration and their examples are tracked in `jeffrey-agent-check-skill/references/cross-reference.md`.

## references/

### library.md and library-structure.md

The hub routes library requests here. Both design skills' update loops point to `library.md` for consent to file a principle. `library.md` and `local.example.md` point to `library-structure.md` for layout and local bindings.

### startup-and-layout.md
| Referenced by | Scope |
|---------------|-------|
| `SKILL.md` § Situations table rows + § Once loaded item 1 | Matching sections |
| `references/git-workflow.md` § Git workflow (flags and moves) | § Start of conversation |
| `references/external-cli-dispatch.md` § Branch discipline + § Worker context | § Start of conversation |
| `references/configuration-updates.md` § Updating skills (canonical checkout) | § Install paths |
| `scripts/preflight.py` header | § Start of conversation |
| sibling `jeffrey-agent-check-skill/references/common.md` § Human pages (project README shape); `project-norms.md` § Agent-specific rule format + § Check list; `preferences.md` § Skill shape & language + § Product & UI taste; `skill-authoring.md` § Post-write user brief | § Projects |
| **Cites:** `references/` file index; `memory/pitfalls.md` § Distilled; `kind.txt`; sibling `jeffrey-agent-check-skill/references/skill-authoring.md` § Experience records; `scripts/*` | § Layout |

### git-workflow.md
| Referenced by | Scope |
|---------------|-------|
| `SKILL.md` § Situations table rows + § Once loaded item 1 | Matching sections |
| `references/workflow.md` § Workflow steps 4 and 7 + § Standalone flow step 4 + § Finish verified work | § Git workflow / § Pull requests |
| `references/verification.md` § Demo video for acceptance | § Git workflow |
| `references/configuration-updates.md` § Updating skills | § Privacy in committed content |
| `references/external-cli-dispatch.md` § Branch discipline | § Git workflow |
| `references/delegate-new-chat.md` § Steps (Finish) | § Updating skills / § Pull requests |
| `references/agent-shapes.md` § Unchanged in both shapes | § Git workflow + § Pull requests |
| `references/project-without-board.md` § Task store + § What replaces the board | § Git workflow |
| sibling `jeffrey-agent-check-skill/references/common.md` § Committed content; `project-norms.md` § Agent-specific rule format; `project-rules.md` § 1.0; `skill-authoring.md` § Agent-specific spec file | § Git workflow / § Privacy in committed content |
| **Cites:** `references/external-cli-dispatch.md` § Branch discipline; `references/startup-and-layout.md` § Start of conversation; sibling `jeffrey-agent-check-skill/references/rule-norms.md` § Which home; sibling `jeffrey-agent-toolbox-skill/references/private-input.md` (§ Privacy in committed content); `references/conversation-norms.md` § Asking the user; sibling `jeffrey-agent-check-skill/references/preferences.md` § Working style; the repository's `AGENTS.md` (§ Pull requests) | Matching sections |

### configuration-updates.md
| Referenced by | Scope |
|---------------|-------|
| `SKILL.md` § Situations table rows + § Once loaded item 5 | Matching sections |
| `references/agent-shapes.md` § Who does what | § Memory updates |
| `references/startup-and-layout.md` § Layout | Whole file |
| `references/workflow.md` § Standalone flow step 3 | § Updating skills / § Memory updates |
| sibling `jeffrey-repo-sync-skill/references/playbook.md` | § Updating skills |
| sibling `jeffrey-agent-check-skill/references/common.md` § Before writing; sibling `jeffrey-agent-check-skill/references/preferences.md` § Working style | § Updating skills |
| **Cites:** `references/tier-models.md` § Tier set; `references/workflow.md` § Standalone flow; `references/git-workflow.md` § Privacy in committed content; `references/startup-and-layout.md` § Install paths; `references/conversation-norms.md` § Asking the user; sibling `jeffrey-agent-check-skill/references/common.md`, `skill-authoring.md` and `memory-norms.md` § Write | § Updating skills / § Memory updates |

### conversation-norms.md
| Referenced by | Scope |
|---------------|-------|
| `SKILL.md` § Situations table rows + § Once loaded items 2-3 | Matching sections |
| `references/workflow.md` § Workflow step 1 + § When a judgment comes up + § Standalone flow | § Asking the user |
| `references/requirements-interview.md` § Lead with knowledge + § Rounds | § Asking the user / § Language |
| `references/tier-models.md` § Recommendation order | § Asking the user |
| `references/git-workflow.md` § Pull requests | § Asking the user |
| `references/configuration-updates.md` § Updating skills | § Asking the user |
| `references/agent-shapes.md` § Translation + § Unchanged in both shapes | § Announcing a new chat / § Unrelated input |
| `references/external-cli-dispatch.md` § Worker context | § Announcing a new chat |
| `references/update-loop.md` (domains it watches) | Whole file |
| sibling `jeffrey-agent-check-skill/references/preferences.md` § Working style; `skill-authoring.md` § Post-write user brief | § Asking the user / § Language / § Unrelated input / § Announcing a new chat |
| **Cites:** `<agent>-spec.md` § Dispatch window (where present); `stride-workbench`; `references/delegate-new-chat.md` § Agent-specific procedure; `references/tier-models.md` § Recommendation order; sibling `jeffrey-human-like-skill/references/flow.md` § Terms | § Suspended content / § Asking the user / § Language / § Unrelated input / § Announcing a new chat / § Research and evidence |

### workflow.md
| Referenced by | Scope |
|---------------|-------|
| `SKILL.md` § Situations table rows | § Workflow / § Standalone flow / § Finish verified work |
| `references/tier-models.md` § Tier set | § Standalone flow |
| `references/configuration-updates.md` § Updating skills | § Standalone flow (short-task path) |
| § Workflow step 7 + § Standalone flow step 4 (within this file) | § Finish verified work |
| `references/project-without-board.md` § Task store | § Standalone flow |
| `references/verification.md` § Demo video for acceptance | § Who accepts |
| § Workflow step 5 (within this file) | § Who accepts |
| `references/requirements-interview.md` intro | § Workflow step 1 |
| `references/agent-shapes.md` § Unchanged in both shapes | § Workflow / § Standalone flow |
| `README.md` / `README-EN.md` | Whole file |
| sibling `jeffrey-product-dev-skill/references/intake.md` | § Workflow step 1 |
| **Cites:** `references/tier-models.md` (including § Switching models for independent execution), `references/configuration-updates.md`, `references/agent-shapes.md`, `references/requirements-interview.md`, `references/project-without-board.md`, `references/delegate-new-chat.md`, `references/conversation-norms.md` § Asking the user, `references/verification.md`, `references/git-workflow.md` § Git workflow + § Pull requests, `references/acceptance.md`, `SKILL.md` § Agent-specific spec index, `stride-workbench`, `stride-toolbox` `run_checks.py` | Workflow, dispatch and closeout |

### acceptance.md
| Referenced by | Scope |
|---------------|-------|
| `SKILL.md` § Situations table rows | Whole file |
| `references/workflow.md` § Workflow step 5 + § Standalone flow step 4 | Whole file |
| `references/tier-models.md` § Fallback | Whole file |
| `references/project-without-board.md` § Task store + § Unchanged | Whole file |
| `references/update-loop.md` (domains it watches) | Whole file |
| `references/startup-and-layout.md` § Layout | File index only |
| **Cites:** `references/tier-models.md` § Fallback; `references/verification.md` | Pointer |

### cross-reference.md (this file)
| Referenced by | Scope |
|---------------|-------|
| `SKILL.md` § Situations table row (editing a skill) | Whole file |
| `references/startup-and-layout.md` § Layout | Whole file |
| sibling `jeffrey-agent-check-skill/references/skill-authoring.md` § Exploration checklist (read before editing any skill) | Whole file |

### delegate-new-chat.md
| Referenced by | Scope |
|---------------|-------|
| `SKILL.md` § Situations table rows | Handoff and dispatch / § Watchdog |
| `references/workflow.md` § Workflow step 4 + § Standalone flow step 3 | Handoff and dispatch |
| `references/tier-models.md` § Switching models (new-chat route) | Handoff and dispatch |
| `references/external-cli-dispatch.md` § Progress watchdog | § Watchdog |
| `references/conversation-norms.md` § Unrelated input + § Announcing a new chat | § Agent-specific procedure |
| sibling `jeffrey-agent-check-skill/references/cross-reference.md` | § Agent-specific procedure |
| **Cites:** `SKILL.md` § Agent-specific spec index; `references/tier-models.md` § Switching models; sibling `jeffrey-agent-check-skill/references/content-boundaries.md` § Where agent-specific content lives; `stride-workbench` `references/dispatch.md` | Pointer |

### external-cli-dispatch.md
| Referenced by | Scope |
|---------------|-------|
| `SKILL.md` § Situations table rows | Whole file |
| `references/startup-and-layout.md` § Layout | Whole file |
| `references/git-workflow.md` § Git workflow (project trunk content) | § Branch discipline |
| `references/tier-models.md` § Dispatch choices | Whole file |
| `references/update-loop.md` (domains it watches) | Whole file |
| `README.md` / `README-EN.md` | Whole file |
| `<agent>-spec.md` (external-CLI section; Model selection) | Pointer; § Dispatch choices + § Worker context |
| sibling `jeffrey-agent-check-skill/references/common.md` § Agent-app names | § Agent-app names reference |
| **Cites:** sibling `jeffrey-agent-check-skill/references/common.md` § Agent-app names; the current agent app's spec; `references/git-workflow.md` § Git workflow + § Pull requests; `references/startup-and-layout.md` § Start of conversation; `stride-workbench` § Handoff and checks; `references/tier-models.md`; `references/external-worker.md`; `jeffrey-agent-check-skill` | Pointer |

### external-worker.md
| Referenced by | Scope |
|---------------|-------|
| `references/external-cli-dispatch.md` § Worker context (first line of every brief, by absolute path) | Whole file |
| `references/startup-and-layout.md` § Layout | Whole file |
| `references/agent-shapes.md` § Who does what (limits of every non-host role) | § Scope + § Output |
| `README.md` / `README-EN.md` | Whole file |
| **Cites:** `references/tier-models.md` § Switching models (independence criteria) | Pointer |

### tier-models.md
| Referenced by | Scope |
|---------------|-------|
| `SKILL.md` § Situations table rows | Whole file |
| `references/workflow.md` § Workflow steps 3 and 5 + § When a judgment comes up + § Standalone flow | § Tier set / § Switching models (including independence criteria) / § Fallback |
| `references/external-worker.md` § Scope | § Switching models (independence criteria) |
| `references/configuration-updates.md` § Updating skills + § Memory updates | § Tier set |
| `references/acceptance.md` | § Fallback |
| `references/project-without-board.md` § Unchanged | § Tier set + § Pre-dispatch checks + § Fallback + § Switching models |
| `references/agent-shapes.md` § Tiers as roles + § Translation + § Who does what + § Unchanged in both shapes | Matching sections |
| `references/external-cli-dispatch.md` § Dispatch choices + § Worker context + § Codex CLI | Whole file / § Fallback |
| `references/conversation-norms.md` § Asking the user + § Unrelated input | § Recommendation order |
| `references/delegate-new-chat.md` intro + § Stride task dispatch | § Switching models |
| `references/verification.md` § Second opinion | § Switching models (second-opinion paragraph) |
| `references/startup-and-layout.md` § Layout | Whole file / § Local event log |
| `scripts/tier_check.py` | § Pre-dispatch checks |
| `README.md` / `README-EN.md` | Whole file |
| `<agent>-spec.md` on each agent's base branch (Model selection) | Whole file |
| sibling `jeffrey-agent-check-skill/references/project-rules.md` § 8.5 | § Tier set |
| **Cites:** `references/workflow.md` § Standalone flow; `scripts/tier_check.py` (§ Pre-dispatch checks); `scripts/model_history.py` (§ Local event log) | Pointer / usage |

### requirements-interview.md
| Referenced by | Scope |
|---------------|-------|
| `SKILL.md` § Situations table rows + § Once loaded item 4; `references/workflow.md` § Workflow step 1; `references/startup-and-layout.md` § Layout | Whole file |
| `references/workflow.md` § Standalone flow step 2 | § Stop and confirm |
| `README.md` / `README-EN.md` | Whole file |
| sibling `jeffrey-product-dev-skill/references/intake.md` | Whole file |
| **Cites:** `references/conversation-norms.md` § Asking the user + § Language; `references/workflow.md` § Workflow step 2; sibling `jeffrey-product-dev-skill/references/intake.md` | Pointer |

### project-without-board.md
| Referenced by | Scope |
|---------------|-------|
| `SKILL.md` § Situations table rows | Whole file |
| `references/workflow.md` § Workflow step 2 | Whole file |
| `references/startup-and-layout.md` § Layout | Whole file |
| `references/agent-shapes.md` § Who does what | Whole file |
| `README.md` / `README-EN.md` | Whole file |
| **Cites:** `references/workflow.md`; `references/conversation-norms.md` § Asking the user; `references/git-workflow.md` § Git workflow; `stride-workbench`; `references/tier-models.md`; `references/acceptance.md` | Pointer |

### agent-shapes.md
| Referenced by | Scope |
|---------------|-------|
| `SKILL.md` § Situations table rows | Whole file |
| `references/workflow.md` intro | Whole file |
| `references/startup-and-layout.md` § Layout | Whole file |
| `references/tier-models.md` § Switching models | § Translation |
| `README.md` / `README-EN.md` | Whole file |
| `<agent>-spec.md` on a role-based agent's base branch | Whole file |
| **Cites:** `SKILL.md` § Agent-specific spec index; `references/conversation-norms.md` § Announcing a new chat; `references/workflow.md` § When a judgment comes up; `references/configuration-updates.md` § Memory updates; `references/git-workflow.md`; `references/tier-models.md`; `references/project-without-board.md`; `references/external-worker.md` | Pointer |

### verification.md
| Referenced by | Scope |
|---------------|-------|
| `SKILL.md` § Situations table rows | Whole file |
| `references/workflow.md` § Workflow step 5 | Whole file |
| `references/acceptance.md` | § Verification artifacts outlive the run |
| `references/startup-and-layout.md` § Layout | Whole file |
| `references/unattended-runs.md` § Earn the trust first | Whole file |
| `README.md` / `README-EN.md` | Whole file |
| **Cites:** `references/tier-models.md` § Switching models (second-opinion paragraph); `stride-toolbox` `run_checks.py`; `references/git-workflow.md` § Git workflow; sibling `jeffrey-agent-toolbox-skill` `references/desktop-app-recording.md` + `references/browser-capture.md` | Pointer |

### corrections.md
| Referenced by | Scope |
|---------------|-------|
| `SKILL.md` § Situations table rows | Whole file |
| `references/startup-and-layout.md` § Layout | Whole file |
| `references/update-loop.md` | § From the first correction |
| `scripts/check_hub.py` header | Whole file |
| `README.md` / `README-EN.md` | Whole file |
| sibling `jeffrey-agent-check-skill/references/agent-check.md` § Flow + § Must; `hub-norms.md` § Must | § From the first correction |
| **Cites:** sibling `jeffrey-agent-check-skill/references/de-prose-audit.md`; sibling `jeffrey-agent-check-skill/scripts/run_agent_check.py` | Pointer |

### unattended-runs.md
| Referenced by | Scope |
|---------------|-------|
| `SKILL.md` § Situations table rows | Whole file |
| `references/startup-and-layout.md` § Layout | Whole file |
| `README.md` / `README-EN.md` | Whole file |
| **Cites:** `references/verification.md` | Pointer |

### update-loop.md
| Referenced by | Scope |
|---------------|-------|
| `SKILL.md` § Situations table rows | Whole file |
| `references/startup-and-layout.md` § Layout | Whole file |
| `README.md` / `README-EN.md` | Whole file |
| sibling `jeffrey-agent-check-skill/scripts/run_agent_check.py` (`evolving-loop` check) | Whole file (its presence) |
| **Cites:** sibling `jeffrey-agent-check-skill/references/skill-authoring.md` § Experience records + § Skill kind; `references/corrections.md` § From the first correction; `memory/pitfalls.md`; `references/git-workflow.md`, `references/conversation-norms.md`, `references/acceptance.md`, `references/external-cli-dispatch.md` | Pointer |

## examples/

### case-index.md
| Referenced by | Scope |
|---------------|-------|
| `references/startup-and-layout.md` § Layout | Whole file |
| **Cites:** `SKILL.md` § Situations; `references/corrections.md`; `memory/pitfalls.md` | Pointer |

## kind.txt
| Referenced by | Scope |
|---------------|-------|
| `references/startup-and-layout.md` § Layout | Whole file |
| sibling `jeffrey-agent-check-skill/references/skill-authoring.md` § Skill kind | Whole file |

## memory/

### pitfalls.md
| Referenced by | Scope |
|---------------|-------|
| `SKILL.md` § Situations table row (after any work in this domain) | § Distilled + matching records |
| `references/startup-and-layout.md` § Layout; `references/update-loop.md` | § Distilled + matching records |
| sibling `jeffrey-agent-check-skill/references/skill-authoring.md` § Experience records | Whole file (layout) |
| **Cites:** `references/startup-and-layout.md` § Start of conversation; `references/external-cli-dispatch.md` § Proxy env | Pointer |

## scripts/

### model_history.py
| Referenced by | Scope |
|---------------|-------|
| `references/tier-models.md` § Local event log | `record` and `rank` usage |
| `references/startup-and-layout.md` § Layout | Script inventory |

### preflight.py / test_preflight.py
| Referenced by | Scope |
|---------------|-------|
| `SKILL.md` § Once loaded item 1 | Whole file (usage) |
| `references/startup-and-layout.md` § Start of conversation + § Layout | Whole file (usage, flags) |
| `test_preflight.py` | `preflight.py` (tests) |
| **Cites:** `scripts/git_state.py` (`check`, `git`, `MOVES`) | Import |

### check_hub.py / test_check_hub.py
| Referenced by | Scope |
|---------------|-------|
| `references/startup-and-layout.md` § Layout | Whole file |
| `test_check_hub.py` | `check_hub.py` (tests) |

### git_state.py / test_git_state.py
| Referenced by | Scope |
|---------------|-------|
| `references/git-workflow.md` § Git workflow | Whole file (usage) |
| `references/startup-and-layout.md` § Start of conversation + § Layout | Whole file (flags and moves) |
| `references/external-cli-dispatch.md` § Branch discipline | Whole file |
| `scripts/preflight.py` | `check`, `git`, `MOVES` (import) |
| `scripts/git_land.py` | `check`, `branches`, `count`, `exists`, `git`, `MOVES` |
| sibling `jeffrey-agent-check-skill/scripts/run_agent_check.py` (`sync` check) | Whole file (subprocess) |
| `test_git_state.py` | `git_state.py` (tests) |

### git_land.py / test_git_land.py
| Referenced by | Scope |
|---------------|-------|
| `references/git-workflow.md` § Git workflow (Default flow) | Whole file (usage) |
| `references/startup-and-layout.md` § Layout | Whole file |
| `memory/pitfalls.md` | Whole file |
| `README.md` / `README-EN.md` | Whole file |
| `test_git_land.py` | `git_land.py` (tests) |
| **Cites:** `scripts/git_state.py` | Import |

### check_reply.py / test_check_reply.py
| Referenced by | Scope |
|---------------|-------|
| `SKILL.md` § Once loaded item 2 | Whole file (usage) |
| `references/conversation-norms.md` § Language | Whole file |
| `references/startup-and-layout.md` § Layout | Whole file |
| `memory/pitfalls.md` | Whole file |
| `test_check_reply.py` | `check_reply.py` (tests) |

### tier_check.py / test_tier_check.py
| Referenced by | Scope |
|---------------|-------|
| `references/tier-models.md` § Pre-dispatch checks | Whole file (usage and flags) |
| `references/startup-and-layout.md` § Start of conversation (step 5) + § Layout | Whole file |
| `README.md` / `README-EN.md` | Whole file |
| `opencode-spec.md` | Pointer |
| `test_tier_check.py` | `tier_check.py` (tests) |
| **Cites:** `references/tier-models.md` § Pre-dispatch checks; `<agent>-spec.md` model pool section | Pointer |
