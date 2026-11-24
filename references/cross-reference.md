# Cross-reference map

Records **who references each tracked file** and whether the reference is to the **whole file** or a **specific section (§)**.

**How to read:** Grep `^## ` for the target filename, then read only its row group.

## Maintenance rule (required)

- **Before editing** any file listed below (rename, move, delete, or rename/remove a `##` / `§` heading that appears in the Scope column), **read this record first** and update every listed referencer.
- **After editing**, keep this record in sync.
- **Scope of tracking:** all `references/*.md`, `scripts/*`, `examples/*`, and `kind.txt`. `SKILL.md` / `README.md` / `README-EN.md` appear as **referencers** only.

## references/

### cross-reference.md (this file)
| Referenced by | Scope |
|---------------|------|
| `SKILL.md` § Layout | Whole file |
| sibling `jeffrey-agent-check-skill/references/skill-authoring.md` § Exploration checklist (read before editing any skill) | Whole file |

### project-rules.md
| Referenced by | Scope |
|---------------|------|
| `SKILL.md` § Rules, Skills and repos route row | Whole file (§1.0 / §1.1.1) |
| `README.md` / `README-EN.md` (Rules, Skills and repos / 「规则、Skill 和仓库」) | Whole file |
| sibling `jeffrey-agent-check-skill/references/content-boundaries.md` § Rule vs Skill triage (heuristic) + § Rule creation workflow | §1.1.1 |
| sibling `jeffrey-agent-check-skill/references/skill-authoring.md` § Positive / negative norms | § Writing norms |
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
| `SKILL.md` § Workflow steps 3–4 + § Unrelated input + route row | § Stride tasks: one chat per task (concept + pointer) / § When to delegate / § Agent-specific procedure |
| `README.md` / `README-EN.md` (Workflow / Pure execution / 「工作流程」/「纯执行」/「常见改动」) | Whole file |
| `stride-workbench` `references/dispatch.md` (intro + § What to do) + `references/workflow.md` § Handoff and checks › Dispatch | Points to the app spec via § Agent-specific procedure (pointer) |
| `<agent>-spec.md` on each agent's base branch | § Agent-specific procedure (contract); each spec carries its own execution details |
| **Cites:** `SKILL.md` § Agent-specific spec index; sibling `jeffrey-agent-check-skill/references/content-boundaries.md` § Where agent-specific content lives; `stride-workbench` `references/dispatch.md` (board flow) | Pointer |

### external-cli-dispatch.md
| Referenced by | Scope |
|---------------|------|
| `SKILL.md` § Rules, Skills and repos route row + § Layout | Whole file |
| `README.md` / `README-EN.md` (Features / How to use / Common changes / 「功能介绍」/「怎么用」/「常见改动」) | Whole file |
| `<agent>-spec.md` on each agent's base branch (external-CLI section) | Pointer to the shared flows; the spec keeps only host-specific details |
| **Cites:** sibling `jeffrey-agent-check-skill/references/skill-authoring.md` § Agent-app names (dispatch-target exemption); the current agent app's spec (host-injected proxy env) | Pointer |

## examples/

### agent-adapter.md
| Referenced by | Scope |
|---------------|------|
| `references/project-rules.md` (adapter steps + templates table + DoD) | Whole file |
| `SKILL.md` § Layout | Whole file |

### project-rule-bootstrap.mdc
| Referenced by | Scope |
|---------------|------|
| `references/project-rules.md` templates table | Whole file |
| `SKILL.md` § Layout | Whole file |

## kind.txt
| Referenced by | Scope |
|---------------|------|
| `SKILL.md` § Layout | Whole file |
| sibling `jeffrey-agent-check-skill/references/skill-authoring.md` § Skill kind | Whole file |

## Root spec files (this branch only)

### qoder-spec.md
| Referenced by | Scope |
|---------------|------|
| `SKILL.md` § Agent-specific spec index (naming rule; file exists only on that agent's base branch) | Whole file |
| **Cites:** `SKILL.md` § Pull requests; `references/delegate-new-chat.md` § When to delegate / § Agent-specific procedure; `references/external-cli-dispatch.md` (shared CLI flows; spec keeps only the Qoder-injected proxy detail); `stride-workbench` § Handoff and checks + `references/dispatch.md` (board flow) | Pointer |
