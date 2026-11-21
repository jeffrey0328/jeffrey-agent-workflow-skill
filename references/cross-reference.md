# 关联记录 / Cross-reference map

Records **who references each tracked file** and whether the reference is to the **whole file (整篇)** or a **specific section (§)**.

**读法:** Grep `^## ` for the target filename, then read only its row group.

## Maintenance rule (required)

- **Before editing** any file listed below (rename, move, delete, or rename/remove a `##` / `§` heading that appears in the 范围 column), **read this record first** and update every listed referencer.
- **After editing**, keep this record in sync.
- **Scope of tracking:** all `references/*.md`, `scripts/*`, `examples/*`, and `kind.txt`. `SKILL.md` / `README.md` / `README-EN.md` appear as **referencers** only.

## references/

### cross-reference.md (this file)
| Referenced by | 范围 |
|---------------|------|
| `SKILL.md` § Layout | 整篇 |
| sibling `jeffrey-agent-check-skill/references/skill-authoring.md` § Exploration checklist (read before editing any skill) | 整篇 |

### rule-vs-skill.md
| Referenced by | 范围 |
|---------------|------|
| `SKILL.md` § Rules, Skills and repos (triage + route row) + § Agent-specific spec index (ownership judgment) | § Decision criteria / § Triage and confirmation workflow / § Where agent-specific content lives / § Judging agent-specific content |
| `README.md` / `README-EN.md` (Rules, Skills and repos / 规则、Skill 和仓库) | 整篇 |
| `references/delegate-new-chat.md` § Agent-specific procedure | § Where agent-specific content lives |
| **Cites:** sibling `jeffrey-agent-check-skill/references/skill-authoring.md` § File roles / § Positive / negative norms / § Agent-specific spec file; sibling `jeffrey-agent-check-skill/references/rule-norms.md` § Which home (placement); `references/project-rules.md` §1.1.1 | 指针 |

### project-rules.md
| Referenced by | 范围 |
|---------------|------|
| `SKILL.md` § Rules, Skills and repos route row | 整篇（§1.0 / §1.1.1） |
| `README.md` / `README-EN.md` (Rules, Skills and repos / 规则、Skill 和仓库) | 整篇 |
| `references/rule-vs-skill.md` § Decision criteria (heuristic) | §1.1.1 |
| sibling `jeffrey-agent-check-skill/references/skill-authoring.md` § Positive / negative norms | § Writing norms |
| **Cites:** `examples/agent-adapter.md`, `examples/project-rule-bootstrap.mdc` | 模板 |

### repo-exploration.md
| Referenced by | 范围 |
|---------------|------|
| `SKILL.md` § Rules, Skills and repos route row | 整篇 |
| `README.md` / `README-EN.md` (Rules, Skills and repos / 规则、Skill 和仓库) | 整篇 |
| sibling `jeffrey-agent-check-skill/references/skill-authoring.md` § Exploration checklist (large repos) | 整篇 |
| sibling `jeffrey-agent-check-skill/examples/agent-snippet.md` | 指针 |

### delegate-new-chat.md
| Referenced by | 范围 |
|---------------|------|
| `SKILL.md` § Workflow steps 3–4 + § Unrelated input + route row | § Stride tasks: one chat per task (concept + pointer) / § When to delegate / § Agent-specific procedure |
| `README.md` / `README-EN.md` (Workflow / Pure execution / 工作流程 / 纯执行 / 常见改动) | 整篇 |
| `stride-workbench` `references/dispatch.md` (intro + § What to do) + `references/workflow.md` § Handoff and checks › Dispatch | 经 § Agent-specific procedure 指向应用 spec（指针） |
| `<agent>-spec.md` on each agent's base branch | § Agent-specific procedure（契约）；执行细节各自承载 |
| **Cites:** `SKILL.md` § Agent-specific spec index; `references/rule-vs-skill.md` § Where agent-specific content lives; `stride-workbench` `references/dispatch.md` (board flow) | 指针 |

## examples/

### agent-adapter.md
| Referenced by | 范围 |
|---------------|------|
| `references/project-rules.md` (adapter steps + templates table + DoD) | 整篇 |
| `SKILL.md` § Layout | 整篇 |

### project-rule-bootstrap.mdc
| Referenced by | 范围 |
|---------------|------|
| `references/project-rules.md` templates table | 整篇 |
| `SKILL.md` § Layout | 整篇 |

## kind.txt
| Referenced by | 范围 |
|---------------|------|
| `SKILL.md` § Layout | 整篇 |
| sibling `jeffrey-agent-check-skill/references/skill-authoring.md` § Skill kind | 整篇 |

## Root spec files (this branch only)

### qoder-spec.md
| Referenced by | 范围 |
|---------------|------|
| `SKILL.md` § Agent-specific spec index (naming rule; file exists only on that agent's base branch) | 整篇 |
| **Cites:** `SKILL.md` § Pull requests; `references/delegate-new-chat.md` § When to delegate / § Agent-specific procedure; `stride-workbench` § Handoff and checks + `references/dispatch.md` (board flow) | 指针 |