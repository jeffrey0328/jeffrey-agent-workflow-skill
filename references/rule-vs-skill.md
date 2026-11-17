# Rule vs Skill triage (required before creating)

When the user asks to create behavior guidance, **triage first**. Do **not** assume Rule or Skill—recommend, **wait for confirmation**, then create files.

## Decision criteria

| Signal | → Rule (project instructions) | → Skill (`SKILL.md` in a skill directory) |
|--------|--------------------------------|-------------------------------------------|
| **Nature** | Short declarative: "always X / never Y" | Multi-step workflow, domain knowledge, procedure |
| **Length** | Prefer &lt; 10 lines inline in `AGENTS.md`; longer → satellite `.md` | Up to ~500 lines `SKILL.md` + `references/` |
| **Scope** | Repo-wide (AGENTS) or path-scoped (satellite / optional `.mdc`) | Personal the current agent app's default skills path or the project skills path |
| **Trigger** | AGENTS pointer trigger, or project `globs` / `alwaysApply` on `.mdc` | Description match or explicit `@skill-name` |
| **Structure** | `AGENTS.md` ± any `.md` satellite ± optional project `.mdc` rules | Directory with `SKILL.md` plus the required companion files; the companion list lives in `jeffrey-skills-check-skill/references/skill-authoring.md` § File roles |
| **Examples** | Naming, error-handling, path-scoped plugin norms | PR workflow, migrations, domain codegen |
| **Analogy** | Traffic rules | Driving tutorial |

**Heuristic**: A **few bullets** (&lt; 10 lines) that apply repo-wide → **inline in `AGENTS.md`**. Same length but **one directory only**, or **≥ 10 lines** → satellite **`.md` anywhere** + AGENTS pointer with **trigger** — no fixed `docs/` layout; **`.mdc` only** for globs/alwaysApply. **Steps / deep workflow** → **Skill**. Details: **`project-rules.md`** §1.1.1.

**Writing norms (Skills and Rules):** prefer affirmative Must; Must not only when it **contains/overlaps** a Must — **`jeffrey-skills-check-skill/references/skill-authoring.md`** § Positive / negative norms.

## Triage and confirmation workflow

1. **Analyze** the request: convention vs workflow.
2. **Recommend** Rule or Skill with one-sentence reason. Use AskQuestion when available: "Yes, create a Rule" / "Yes, create a Skill" / "Let me clarify".
3. **Wait for confirmation**—no files until confirmed.
4. **Execute**:
   - **Rule** → Rule creation workflow below.
   - **Skill** → **`jeffrey-skills-check-skill/references/skill-authoring.md`**.

## Where agent-specific content lives

Content that only one agent app understands never goes into the shared parts. Shared parts hold only what every agent app reads: skills, plugins, and `AGENTS.md`.

| Content | Home |
| --- | --- |
| Rule, script, command or hook for one agent app, outside any skill | That app's own config repo (one repo per agent app, no branches), in its global config directory, not in a project |
| Agent-only part of a skill that several agent apps share | A per-agent branch `agent/<agent>` of that skill's own repo (not `<agent>` alone: a remote can already hold `<agent>/...` branches, and git cannot hold both), as one `<agent>-spec.md` in the skill folder (naming rule: `jeffrey-skills-check-skill` `skill-authoring.md` § Agent-specific spec file). `SKILL.md` indexes it by the naming rule only. The skill repo is referenced by several skills parent repos (one per agent app); each parent pins its own branch. Files and rules that belong to that part go on the same branch |
| Skill for one agent app only | That app's skills parent repo |
| What every agent app reads | The shared parts: skill on the default branch, plugin, `AGENTS.md` |

A shared skill mentions an agent-specific procedure only generically ("the current agent app's procedure") and points to where it lives.

## Rule creation workflow

**A. Gather requirements**

1. Purpose  
2. Scope: repo-wide vs one directory / file type?  
3. Length estimate (&lt; 10 lines vs longer)

**B. Place per `project-rules.md` §1.1.1**

- **Both** &lt; 10 lines **and** not directory-only → write into **`AGENTS.md`** (no new satellite).
- Otherwise → satellite (**any `.md` path**; use `.mdc` **only** if globs/alwaysApply is needed) + **`AGENTS.md` pointer that states trigger + path (+ section) + how to read**.

**C. If writing `.mdc`** (optional — folder `.md` is fine when that fits better):

```markdown
---
description: Brief description of what this rule does
globs: **/*.ts
alwaysApply: false
---

# Rule Title

Rule content—concise, actionable, concrete examples.
```

**D. Constraints**

- One concern per rule; do not invent satellites for short repo-wide bullets.
- Actionable; good/bad examples; no narration that restates code.

**E. Frontmatter** (`.mdc` only)

| Field | Description |
|-------|-------------|
| `description` | Shown in rule picker |
| `globs` | Applies when matching files are open |
| `alwaysApply` | If `true`, every session |

**E. Patterns**

Always apply:

```yaml
---
description: Core coding standards for the project
alwaysApply: true
---
```

File-specific:

```yaml
---
description: TypeScript conventions
globs: "**/*.ts"
alwaysApply: false
---
```
