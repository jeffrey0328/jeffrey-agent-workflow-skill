# Rule vs Skill triage (required before creating)

When the user asks to create behavior guidance, **triage first**. Do **not** assume Rule or Skill—recommend, **wait for confirmation**, then create files.

## Decision criteria

| Signal | → Rule (project instructions) | → Skill (`SKILL.md` in a skill directory) |
|--------|--------------------------------|-------------------------------------------|
| **Nature** | Short declarative: "always X / never Y" | Multi-step workflow, domain knowledge, procedure |
| **Length** | Prefer &lt; 10 lines inline in `AGENTS.md`; longer → satellite `.md` | Up to ~500 lines `SKILL.md` + `references/` |
| **Scope** | Repo-wide (AGENTS) or path-scoped (satellite / optional `.mdc`) | Personal the current agent app's default skills path or the project skills path |
| **Trigger** | AGENTS pointer trigger, or project `globs` / `alwaysApply` on `.mdc` | Description match or explicit `@skill-name` |
| **Structure** | `AGENTS.md` ± any `.md` satellite ± optional project `.mdc` rules | Directory with `SKILL.md` plus the required companion files; the companion list lives in `jeffrey-agent-check-skill/references/skill-authoring.md` § File roles |
| **Examples** | Naming, error-handling, path-scoped plugin norms | PR workflow, migrations, domain codegen |
| **Analogy** | Traffic rules | Driving tutorial |

**Heuristic**: A **few bullets** (&lt; 10 lines) that apply repo-wide → **inline in `AGENTS.md`**. Same length but **one directory only**, or **≥ 10 lines** → satellite **`.md` anywhere** + AGENTS pointer with **trigger** — no fixed `docs/` layout; **`.mdc` only** for globs/alwaysApply. **Steps / deep workflow** → **Skill**. Details: **`project-rules.md`** §1.1.1.

**Writing norms (Skills and Rules):** prefer affirmative Must; Must not only when it **contains/overlaps** a Must — **`jeffrey-agent-check-skill/references/skill-authoring.md`** § Positive / negative norms.

## Triage and confirmation workflow

1. **Analyze** the request: convention vs workflow.
2. **Recommend** Rule or Skill with one-sentence reason. Use AskQuestion when available: "Yes, create a Rule" / "Yes, create a Skill" / "Let me clarify".
3. **Wait for confirmation**—no files until confirmed.
4. **Execute**:
   - **Rule** → Rule creation workflow below.
   - **Skill** → **`jeffrey-agent-check-skill/references/skill-authoring.md`**.

## Where agent-specific content lives

Placement is owned by `jeffrey-agent-check-skill`: `references/rule-norms.md` § Which home (which repo / branch each kind of content sits in) and `references/skill-authoring.md` § Agent-specific spec file (how to write the per-agent spec). Content that only one agent app understands never goes into the shared parts; a shared skill mentions an agent-specific procedure only generically ("the current agent app's procedure") and points to where it lives.

## Judging agent-specific content

Run this judgment **automatically**, without being asked, whenever reading or applying project content (`AGENTS.md`, satellites, adapter files, per-app config directories) or skill content (hub, references, specs, scripts) — and before writing new content, to pick its home. Classify each passage into one of three owners: **shared**, **current app**, **another app**.

**Ownership tests** — a passage belongs to one app when any test names that app:

1. **Named**: it names the app concretely — its config directory, its spec file or base branch (the `.<agent>-customize/`, `<agent>-spec.md`, `<agent>/main` shapes with a real app name in them), its tools or APIs, or its install paths. The placeholder shapes alone are shared vocabulary, not naming.
2. **Executable only there**: following it requires a capability only that app has (its session/chat tools, deeplink or watcher mechanism, transcript format, UI).
3. **Homed**: it sits in that app's designated home per `jeffrey-agent-check-skill` `references/rule-norms.md` § Which home — the app's branch/spec, the app's config repo, or the project's thin adapter file for that app.
4. **Values**: it carries identifiers only that app understands (its model keys or display names, its config keys).
5. **Model-related**: anything that specifies a model — model names or keys, tier→model maps, model-selection rules, model config — belongs to the app whose models it names (Jeffrey 2026-11-21).

A passage is **shared** when it is written app-agnostically ("the current agent app", or `<agent>`-style placeholders each app fills with its own name), sits in a shared home (default branch, neutral `AGENTS.md`, plugin), and any app can follow it as-is. Project data such as `.stride/` is shared.

**Litmus when unclear**: could another agent app follow this passage as-is, substituting nothing but its own name and paths for `<agent>`-style placeholders? Yes → shared. Only the current app can → current app. Only another app can → another app's.

**Act on the judgment**:

- Apply only shared + current-app content; read the current app's spec when it exists (`SKILL.md` § Agent-specific spec index). Another app's rules are never applied to the current app, even when found inside a shared file.
- Write new agent-specific content into that app's home; keep shared content app-agnostic.
- On misplacement (one app's content sitting in a shared home), report both locations and move it per § Which home; when it is unclear whether the placement is wrong or intentional, ask Jeffrey.
- When the classification itself is genuinely ambiguous, ask Jeffrey rather than guess.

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
