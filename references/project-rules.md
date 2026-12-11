# Project Rules authoring workflow

Read this when the user asks to **create or update project-level agent instructions** for a **code repository**—typically with intent like「创建项目规则」「写 project rules」「加一条 rule」「整理适配器文件」「迁移 AGENTS.md」.

Deliverables are **`AGENTS.md`** (canonical hub) plus agent-neutral satellites (plain `.md`, or skills under `.agents/skills/`). Agent-specific files (thin adapter file, project `.mdc` glob rules) exist only when that agent needs them; see **§1.0** first, then **§1.1** / **§1.1.1**.

**How to read**: placement principle → **§1.0**; channels → **§1.1**; inline vs jump → **§1.1.1**; consume/partial-read → **§1.2**; create `.mdc` (agent-specific only) → **§2–3**; DoD → **§11**.

If the user has **not** already confirmed **Rule vs Skill**, read **`jeffrey-agent-check-skill/references/content-boundaries.md` § Rule vs Skill triage first**, recommend, and **wait for confirmation**. This file assumes the deliverable is project **Rules / instructions**, not a Skill.

---

## 1. What project Rules are for

Project instructions are **short, always-on or file-scoped constraints** that tell the agent **how to work in this repo** without loading a full Skill.

### 1.0 Placement principle: neutral first, agent-specific only when needed (required)

A project repo carries **agent-neutral** files by default. Agent-specific files are the exception.

| Kind | Paths | Rule |
|------|-------|------|
| **Neutral (default)** | `AGENTS.md`; `.agents/` (plural); any plain `.md` satellite | All shared rules, skills and pointers live here |
| **Agent-specific (exception)** | that agent's own directory or adapter file (singular `.agent/` is a legacy path) | Create **only** when the content is needed **by that agent alone**; the file holds **only** that part |

Under `.agents/`, only `.agents/skills/<name>/SKILL.md` is read across agents (checked 2026-11-16; re-verify before relying on it). Rules, workflows and hooks under it are read by one agent only, so they are agent-specific. The neutral directory is **`.agents`** (plural); singular `.agent` is a different, legacy path.

**Must**: put every shared rule, trigger table and code-map pointer in `AGENTS.md` or a plain `.md` it points to; put project-shared skills in `.agents/skills/`.

**Must not** put neutral content into an agent-specific directory. *(← Must: neutral content goes to `AGENTS.md` / `.agents`)*

**Branch placement (2026-11-21):** which repo and branch each kind of agent-specific content sits in: `jeffrey-agent-check-skill` `references/rule-norms.md` § Which home. Branch set, naming and propagation: `SKILL.md` § Git workflow.

### 1.1 Instruction channels (`AGENTS.md` + `.agents/` + optional agent-specific adapters)

**Default for new or migrating repos (cross-tool):** **Layout D** — **`AGENTS.md` canonical** + **plain `.md` satellites / `.agents/skills/`**; add a thin adapter file or agent-specific `.mdc` **only** per **§1.0**.

| Channel | Typical path | Who reads it | Role |
|---------|--------------|--------------|------|
| **`AGENTS.md`** | repo root | Any agent that reads a root hub | **Canonical** bootstrap: tiers, code map pointers, skill triggers, compile gate |
| **Satellites** | any `.md` path; `.agents/skills/` for skills | Opened via `AGENTS.md` pointer (trigger + path) | Long or directory-scoped detail |
| **Adapter file** *(agent-specific)* | repo root | Agents that read this filename | **Adapter only** — pointer to `AGENTS.md`; short agent-only notes (&lt; ~15 lines) |
| **`.mdc` glob rules** *(agent-specific)* | project `.mdc` rules directory | Agents that support globs / always-apply | Only what needs `globs` / `alwaysApply`; not a second hub |

**Notes:**

- Many agents read **`AGENTS.md`** at the repo root. Directory-scoped detail does not need `.mdc`: a satellite `.md` plus an `AGENTS.md` pointer with a path trigger does the same job for every agent.
- The **adapter file** is not every agent's native format; keep it as a **thin adapter**, not a duplicate hub. Create it only if the repo is used with an agent that needs it.

**Recommended layouts** (pick with the user; **prefer D** unless they insist otherwise):

| Layout | Files | When |
|--------|-------|------|
| **A — Single hub** | `AGENTS.md` only (or a legacy adapter file only) | Tiny repo, &lt; ~80 lines, no globs yet |
| **B — Hub + `.mdc`** | `AGENTS.md` + agent-only `.mdc` | Only when agent-only `globs` / `alwaysApply` is really needed |
| **C — `.mdc` only** | `.mdc` including one `alwaysApply` bootstrap | **Discouraged** (agent-specific hub); migrate to `AGENTS.md` |
| **D — AGENTS + neutral satellites (recommended)** | `AGENTS.md` (body) + plain `.md` satellites + `.agents/skills/`; optional thin adapter file / agent-specific `.mdc` per §1.0 | Cross-tool + UE/large repos; **migrate legacy adapter file / `.mdc` monoliths here** |

**Thin hub** lives in **`AGENTS.md` only** (not duplicated in an adapter file or `alwaysApply` `.mdc`):

```markdown
# [Project] agent bootstrap
Long / dir-scoped detail: pointers below (plain `.md`). Code map: `docs/plugin-map.md` (one section per task).
Tiers S/M/L → map section → skill triggers → work → compile → update map if new files.
```

**Token note**: Duplicating the same bootstrap in **`AGENTS.md` + an adapter file + `alwaysApply` `.mdc`** triples Cache Read. **One canonical body** (`AGENTS.md`); adapters point only.

### 1.1.1 Inline in `AGENTS.md` vs jump to a file (required)

Treat each **single rule** (one concern) with this gate **before** creating a satellite file:

| Place **inline in `AGENTS.md`** when **both** are true | **Jump to a separate file** (AGENTS only keeps a short pointer) when **either** is true |
|------------------------------------------------------|----------------------------------------------------------------------------------------|
| Body **&lt; 10 lines** (excluding headings) | Body **≥ 10 lines** |
| **Not** scoped to only one specific directory / path tree | Rule applies **only** under a specific directory (e.g. `Plugins/<Plugin>/**`) |

**Jump targets** — AGENTS only keeps a short pointer. **No prescribed folder layout** for satellites (not required under `docs/`, not required under the plugin, etc.) except when you intentionally create a agent-only **`.mdc`** (then use the project `.mdc` rules directory; see **§1.0**).

**Skill-covered content is not restated** (2026-11-21). `AGENTS.md` keeps only what is specific to this project or overrides a skill rule. Content a skill already states, with no project override, is removed from `AGENTS.md` and replaced by a short pointer to the skill and section. When it is unclear whether the project means to override the skill's wording, ask the user before keeping or removing the passage.

Every AGENTS pointer **must** state **when** to open the target (trigger), not only the path:

```markdown
## Bake / StaticMesh paths
When the task touches bake or `Content/<Plugin>/Baked/`: read only section `## StaticMesh / 烘焙` in `Plugins/<Plugin>/PublicAgentRules.md` (Grep `^## ` → Read that section — do not load the whole file).
```

| Prefer when | Target |
|-------------|--------|
| Long and/or dir-scoped rule (default) | **Any `.md` path that fits the repo** — no mandated directory; use `##` + a how-to-read line when the file is long |
| Need agent-only **globs / alwaysApply** (cannot be done by an `AGENTS.md` path-trigger pointer) | **Then only**: `<name>.mdc` in the project `.mdc` rules directory, holding only the agent-specific part (§1.0) |
| Multi-step workflow | **Skill** (project-shared: `.agents/skills/<name>/SKILL.md`), not a Rule — see **`jeffrey-agent-check-skill/references/content-boundaries.md` § Rule vs Skill triage** |

**Pointer checklist** (required on every jump line/block in `AGENTS.md`):

1. **Trigger** — concrete conditions (paths, task kinds, keywords) — when the agent must follow the pointer.
2. **Target** — exact file path (+ `##` section name if partial-read).
3. **How to read** — e.g. Grep `^## ` → Read section only; **no** whole-file default.

**Must (placement)**

- Apply the inline/satellite gate above; AGENTS pointers include **trigger + target + how to read**; use `.mdc` only for globs/alwaysApply; keep short repo-wide rules in `AGENTS.md`.

**Must not**

- Invent a required tree like “must live under `docs/`” or “must live next to the plugin”. *(← Must: layout unconstrained aside from `.mdc`)*
- Default every jump to the project `.mdc` rules directory. *(← Must: `.mdc` only for globs/alwaysApply)*
- Write a bare path with **no trigger** (e.g. only `See …/Rules.md`). *(← Must: pointer checklist)*
- Split a **&lt; 10 line**, non–directory-specific rule into a satellite just for “neatness”. *(← Must: short rules stay in AGENTS)*
- Inline a **directory-only** or **≥ 10 line** rule into `AGENTS.md`. *(← Must: gate → satellite)*
- Leave a pointer with **no** target file, or a second hop through another adapter before the real section. *(← Must: ≤1 hop + target)*

**Must**: Rules **point**; Skills **teach** — keep Skill bodies and full code maps out of Rules. Apply **§1.1.1** before every new rule.

| Put in **`AGENTS.md`** (canonical) | Put in **thin adapter file** | Put in **satellite** | Put in **Skills** |
|-----------------------------------|----------------------------|----------------------|-------------------|
| Startup order, S/M/L tiers (**inline** if each block &lt; 10 lines) | Pointer to `AGENTS.md` | Any suitable **`.md`** (path unconstrained) | Multi-step workflows (project-shared: `.agents/skills/`) |
| Skill trigger table (short bullets) | Agent-only imports / subagents (if any) | `.mdc` **only if** agent-only globs/alwaysApply needed (§1.0) | Engine source corpora |
| Code map INDEX pointers | | | Scripts |
| Compile gate (short) | | | |
| Any other **&lt; 10 line** non–dir-only rule | | | |

### 1.2 Partial read (rules → context/cache)

When an agent **consumes** project or plugin rules (not when the product auto-injects a short `AGENTS.md` / `.mdc`):

- **Must**: Search for `^## ` (or follow the how-to-read line), then read **only** the matching section; entry files **point** ≤1 hop.
- Read an entire multi-section rules file in full by default into context only when the whole file is required. *(prefer Must above)*
- Author long plugin-specific norms in a dedicated file with a sectioned how-to-read guide; keep root `AGENTS.md` as thin pointers + always-on bootstrap (see **§1.1.1**).

Same rule as Skills: **only needed content enters prompt cache**—see **`jeffrey-agent-check-skill/references/common.md`** § Partial read.

When the user has a **legacy monolithic adapter file**:

1. **Read** the current adapter file.
2. **Move** full bootstrap body → **`AGENTS.md`** (create or replace); then **split** per **§1.1.1** (short non–dir rules stay inline; long / dir-only → satellites + pointers).
3. **Replace** the adapter file with a thin adapter per **`../examples/agent-adapter.md`**.
4. **Keep / add** satellites only for rules that fail the inline gate (any `.md`; `.mdc` only if globs needed).
5. Keep bootstrap canonical in **`AGENTS.md`** — omit a second full copy in `alwaysApply: true` `.mdc`.

---

## 2. Before writing any `.mdc` (agent-specific; §1.0 gate first)

Write a `.mdc` only after confirming the content cannot be an `AGENTS.md` inline rule or a plain `.md` satellite with a path-trigger pointer, and that it is needed by one agent alone.

### 2.1 Explore the target repo (required)

Read-only, scoped exploration—see **`repo-exploration.md`** for large UE / plugin trees.

1. **Existing instructions**: read **`AGENTS.md`**, any adapter file, and list the project `.mdc` rules directory if present; avoid duplicates and contradictions.
2. **Project docs**: `README`, `docs/`, any `*-map.md` / code map INDEX.
3. **Layout**: where source lives (e.g. `Plugins/<Plugin>/`, `Source/`).
4. **User-stated workflow**: task tiers, skill names, compile command; note if **`AGENTS.md` / the adapter file** exist and which is canonical.

**Must**: use only paths, skill names, and globs confirmed from exploration (or ask). If the code map or skill list is missing, **list gaps** and ask—or create only the **bootstrap** rule that points to paths the user confirms.

### 2.2 Plan the rule set (hub + satellites)

**First** apply **§1.1.1**: short + not dir-only → stay in **`AGENTS.md`**. Only then plan satellites.

Prefer **several focused satellite files** over one giant rule — and over inventing satellites for rules that belong inline in AGENTS.

| File (examples) | When |
|-----------------|------|
| *(prefer AGENTS.md)* | Single rule **&lt; 10 lines** and **not** dir-only |
| Any project **`.md`** (path unconstrained) | Default satellite for long / dir-scoped norms |
| the project `.mdc` rules directory | **Only** globs / alwaysApply — sole prescribed path convention |

Prefer satellites under any suitable path—**no** required `docs/` tree. When **`AGENTS.md`** exists, keep bootstrap there (omit a second full copy in `alwaysApply: true` `.mdc`).

### 2.3 Gather requirements (ask if unclear)

Use **the current agent app's question-card tool** when available:

1. **Purpose**: What must the agent always do in this repo?
2. **Scope**: Always apply, or only certain paths / file types?
3. **Globs**: Exact patterns (e.g. `Plugins/<Plugin>/**/*.cpp`).
4. **Skill triggers**: Which skills, under what conditions? (user `/skill` vs rule-triggered)
5. **Code map**: Path to INDEX; which sections are read per tier?
6. **Compile / test**: Command to run before marking a task done.

---

## 3. Rule file format

**Location**: `<kebab-name>.mdc` in the **project** `.mdc` rules directory (not under the current agent app's default skills path).

```markdown
---
description: One line for the rule picker (what it enforces)
globs: Plugins/<Plugin>/**/*
alwaysApply: false
---

# Title

Body: concise, actionable bullets and short good/bad examples.
```

### Frontmatter

| Field | Type | Notes |
|-------|------|-------|
| `description` | string | Shown in rule picker; include trigger keywords |
| `globs` | string | Optional. Single pattern or comma-separated. Omit when `alwaysApply: true` |
| `alwaysApply` | boolean | `true` = every session in this workspace |

**Constraints**

- Body stay focused (soft cap **&lt; 50 lines** excluding frontmatter); prefer AGENTS §1.1.1 so most short rules never become `.mdc`.
- **One concern per file**; split when growing.
- **Actionable** imperatives: Must / Must not / When / Then.
- **Positive / negative pairing (required):** the single home is `jeffrey-agent-check-skill/references/common.md` § Positive / negative norms (applies to Skills and Rules alike); follow it.
- **Concrete** good/bad snippets where helpful; no vague aspirations.
- **No narration** that restates what code already says.
- **English or Chinese**: match the project's human docs unless the user requests otherwise; keep `description` discoverable.

---

## 4. Bootstrap content (`AGENTS.md` template)

Use this shape for the **canonical** repo-root **`AGENTS.md`**. **Replace** bracketed placeholders after exploration. Put the same body only in **`AGENTS.md`**; for an adapter file use **`../examples/agent-adapter.md`**.

```markdown
# [ProjectName] agent bootstrap

**Canonical** cross-tool instructions. Glob detail: the project `.mdc` rules directory. Adapter file: adapter only.

## Startup order (every task)

1. **User profile** — already auto-loaded; do not re-read unless user asks.
2. **This rule set** — apply all matching `.mdc` for open files.
3. **Task tier** — agent classifies **S / M / L** from the request; state `Tier: …` one line; user may override (below).
4. **Code map** — read only the relevant INDEX section: `[path/to/CODE-MAP.md#section]`.
5. **Skills** — load per trigger table; max **2** skills per task unless user explicitly asks for more.
6. **Execute** — minimal diff; match existing patterns in repo.
7. **Update code map** — only when **new files** were created (incremental section edit).
8. **Compile gate** — run `[BuildCommand]` before marking done.

## Task tiers

Agent classifies from the user's request; state one line `Tier: S|M|L` (+ brief reason) before loading skills/maps. Default if ambiguous: **M**. User may override.

| Tier | When | Load |
|------|------|------|
| **S** | Single file, known location, &lt; ~10 lines | `@file` + code map one-liner |
| **M** | One feature area | bootstrap + **1** domain skill + code map **one section** |
| **L** | New tool, cross-module, first time in area | bootstrap + router + workflow skill + code map section |

**Tier discipline:** Use **S** for obvious small fixes (**S** may skip full `jeffrey-ue-dev-skill` unless Build.cs/API changes). Reserve **L** for large/cross-cutting work. Max **2** skills per task.

## Skill trigger table

| IF task involves… | THEN |
|-------------------|------|
| [condition A] | User or agent invokes `@skill-a` |
| [condition B] | `@skill-b` |
| No match | **Do not** load domain skills |

User may always override with explicit `/skill-name`.

## Context

- **One conversation = one [acceptance unit]** (compile-passing chunk); **new chat** for the next unit.

## Must not

- Read the **entire** code map every turn.
- Whole-tree recursive scans on `Plugins/` or `Engine/` (use scoped Glob/Grep).
```

---

## 5. Skill trigger table (rules vs skills)

Rules should contain a **compact trigger table**, not Skill content.

**Good (in Rule)**

```markdown
| IF | THEN |
|----|------|
| Landscape C++ tool in `Plugins/<Plugin>/Landscape*` | `@jeffrey-ue-dev-skill` → `modules/landscape/code-main.md` |
| PCG node C++ | `@jeffrey-ue-dev-skill` → `modules/pcg/code-main.md` |
```

**Bad (in Rule)**

- Pasting `SKILL.md` workflow steps
- Engine source paths that belong in `ue-*-skill/references/`
- Long tutorials

**Invocation modes** (document in bootstrap rule):

| Mode | Who starts | When |
|------|------------|------|
| **Explicit** | User `/skill-name` or `@skill` | Always valid |
| **Rule-triggered** | Agent after reading trigger table | Only when IF matches; **no match = no load** |

Default **`disable-model-invocation: true`** on workflow skills unless the user wants ambient auto-invoke.

---

## 6. Code map pointer (in Rules)

Rules reference the map; they **do not duplicate** it.

```markdown
## Code map

- **INDEX**: `docs/<plugin>-map.md` (or repo-specific path)
- **S tier**: locate row only; do not read full file
- **M/L tier**: read **one** `## Section` matching the plugin or module
- **After new file**: append row to the correct section + update `Last updated` line
```

If no code map exists yet, the Rule should say: **ask user for map path** or **create INDEX stub** only after user confirms layout.

---

## 7. Step-by-step creation workflow (agent)

1. **Triage** — if not confirmed: **`jeffrey-agent-check-skill/references/content-boundaries.md` § Rule vs Skill triage** → recommend Rule → wait.
2. **Explore** — §2.1; read **`AGENTS.md`**, any adapter file, and the project `.mdc` rules directory.
3. **Choose layout** — §1.1 (**default D** unless user says otherwise).
4. **Plan** — apply **§1.1.1** per rule: inline vs satellite; optional adapter file.
5. **Draft** — short non–dir rules in **`AGENTS.md`**; satellites only when the gate fails; thin adapter file only if §1.0 allows.
6. **Verify** — no duplicate bootstrap; no satellite for &lt; 10 line repo-wide rules; every AGENTS jump has **trigger + path (+ section) + how to read**; globs match if `.mdc`.
7. **Summarize** — what landed in **`AGENTS.md`** vs which pointers/satellites; adapter file is adapter-only if used.

---

## 8. Migrate legacy adapter file / agent-specific directory content → Layout D

When the user asks to migrate, or rules already live in a **monolithic adapter file** or in agent-specific directories:

| Step | Action |
|------|--------|
| 0 | Scan the repo for agent-specific files (each agent's own directory and adapter file, `.agent/`). Per file decide: **neutral** → move to `AGENTS.md` / plain `.md` / `.agents/skills/`; **truly agent-only** (for example `globs`) → keep, reduced to the agent-specific part. Show the user the per-file plan before moving or deleting |
| 1 | Read the full adapter file and list the project `.mdc` rules directory |
| 2 | Create or update **`AGENTS.md`** with the former adapter file body (fix title; add one line: canonical cross-tool hub) |
| 3 | Replace the adapter file with a thin adapter from **`../examples/agent-adapter.md`** |
| 4 | Add satellites only for rules that fail the inline gate: plain **`.md`** (any path) + AGENTS pointers with a path trigger; project-shared skills to **`.agents/skills/`**; an agent-specific **`.mdc`** only if it passes §1.0 |
| 5 | Grep repo for adapter file references in maps/docs; point to **`AGENTS.md`** where they mean "project rules" |
| 6 | Tell user: edit **`AGENTS.md`** for bootstrap/triggers; **adapter file** only for agent-specific notes |

**Must**: keep bootstrap in **one** place (`AGENTS.md`); when migrating, **replace** a monolithic adapter file with the thin adapter (keep the file if the repo already has it — do not delete it).

---

## 8.5 Writer model (2026-11-25)

Project rule files (`AGENTS.md`, `.mdc`, adapter files) are created and updated as `advanced` work (`references/tier-models.md` § Not configured here); the change takes effect only after the user approves it. The content-boundary and language checks in this file and in `jeffrey-agent-check-skill` apply to that writer as to any other.

## 9. Updating existing rules

1. Read the current `AGENTS.md` / satellite / `.mdc` and matched project docs **before** editing.
2. **Minimal diff, in place** — if the topic already exists, update that passage; if not, add it at the fitting section (not blindly at the end); split file if body would exceed 50 lines.
3. If bootstrap and a glob rule conflict, **bootstrap wins** for session order; glob rules win for file-specific style.
4. Sync substance with code map / README only when the user asked for doc alignment—not automatic rewrites.

---

## 10. Examples

### 10.1 `AGENTS.md` hub (minimal)

```markdown
# <Project> agent bootstrap

**Canonical** cross-tool instructions. Glob rules: the project `.mdc` rules directory.

- Classify **S/M/L** before loading skills.
- Code map INDEX: `docs/code-map.md` — read **one section** per task.
- Compile before done: per project script or UBT command.
- New files → update code map section; no full-map rewrite.
```

### 10.2 Adapter file (minimal)

See **`../examples/agent-adapter.md`**.

### 10.3 File-scoped UE plugin rule

```markdown
---
description: <Plugin> plugin C++ conventions and in-plugin search first
globs: Plugins/<Plugin>/**/*
alwaysApply: false
---

# <Plugin> plugin scope

## Must

- Before new code: search `Plugins/<Plugin>/` for similar APIs and match patterns.
- Minimal diff; do not rename public API without user approval.

## Must not

- Scan entire `Plugins/` or `Engine/` recursively.
- Copy engine sample code without aligning to existing <Plugin> modules.
```

### 10.4 Anti-pattern (too long / wrong channel)

Put multi-step UE tooling tutorials in **Skills**; keep Rules as triggers + pointers only.

---

## 11. Definition of Done (project Rules)

- [ ] **Rule vs Skill** triage done; user confirmed **Rule** (unless user invoked solely for rule creation).
- [ ] **§1.1.1 gate applied**: each rule either **inline in `AGENTS.md`** (&lt; 10 lines **and** not dir-only) or **satellite + AGENTS pointer with explicit trigger** (≥ 10 lines **or** dir-only).
- [ ] Every jump in **`AGENTS.md`** has **trigger + target path (+ section) + how to read** — no bare “see file X”.
- [ ] Target repo explored; read **`AGENTS.md`**, **adapter file**, the project `.mdc` rules directory.
- [ ] Layout chosen (**D** default for cross-tool); user agreed if migrating from a monolithic adapter file.
- [ ] **Canonical short rules** in **`AGENTS.md`**—not duplicated in an adapter file or `alwaysApply` `.mdc`.
- [ ] **§1.0 gate**: no neutral content in agent-specific files; every agent-specific directory or file exists only because that agent alone needs it, and holds only that part.
- [ ] **Adapter file** (only if the repo is used with an agent that needs it) is a thin adapter—see **`agent-adapter.md`**.
- [ ] Long / dir-scoped rules as plain `.md` satellites (**any path**) when they fail the inline gate; project-shared skills in `.agents/skills/`; `.mdc` only for agent-only globs/alwaysApply.
- [ ] Each satellite: one concern; long `.md` has a how-to-read line / `##` when useful; `.mdc` has valid frontmatter.
- [ ] No Skill body duplication; triggers point to `@skill-name` only.
- [ ] **`AGENTS.md`** includes tier discipline.
- [ ] User told: edit **`AGENTS.md`** for short repo-wide rules; satellites for long / path-scoped; **adapter file** for agent-only notes.
- [ ] **Positive/negative pairing**: every Must not overlaps a Must — **`jeffrey-agent-check-skill/references/common.md`** § Positive / negative norms.

| Topic | File |
|-------|------|
| Rule vs Skill triage | `jeffrey-agent-check-skill/references/content-boundaries.md` § Rule vs Skill triage |
| Large repo exploration | `repo-exploration.md` |
| Adapter file template | `../examples/agent-adapter.md` |
| Copyable `.mdc` bootstrap (glob-rules fallback) | `../examples/project-rule-bootstrap.mdc` |

## 12. Acceptance and maintenance practices (2026-11-25)

- **Check scripts are read-only to the worker.** The acceptance script is written before implementation (by the `advanced` tier, when it plans) and locked; a merge fails if the worker's branch changed it.
- **A new script must fail first.** Before use, run it against an empty or deliberately wrong implementation; it must fail. A script that passes anything is not a criterion.
- **Failure classification.** Classify every failed round as code, environment or spec and record the class for the re-dispatch brief. Every round counts toward the two that move the problem up a step of the chain `pure` → `advanced` → `fallback`, whatever its class; a round is the executing model changing something and running the check with no pass (`references/tier-models.md` § Fallback). A spec failure is also reported to the main chat.
- **Testable but hard may go up early.** A task whose acceptance is objectively testable, but whose repeated failures come from implementation difficulty (not from the script or the Handoff), may be taken over by `advanced` right away, without waiting out the two `pure` rounds; tell the user why.
- **Verification runs isolated.** Build and test verification runs in a fresh session of its own — clean context, separate from the implementation session it checks; the main chat receives only the result.
- **Verification artifacts outlive the run.** Recordings, screenshots, diagrams and reports a check produces are kept where the review reads them; a cleanup removes instances and scratch state, never the evidence (`verification.md`).
- **An exit code of 0 proves nothing about the work.** On every completion notification, before reading the report: `git status --short` on the expected paths (no changes = nothing happened), the log's size/tail (a report vs a bare prompt echo), and grep the log for `usage limit` / `Reconnecting` / `sed: can't read`. Never call a batch done or green until the file changes exist.
- **Never conclude green from a piped command.** `python check.py 2>&1 | tail -25` reports the exit code of `tail`, always 0. Capture the script's own exit code (`>log 2>&1; echo $?`) and read the summary lines, not the tail.
- **The main chat re-runs the acceptance itself; intermittent means unfixed.** A dispatched chat's "N/N passed" is not evidence — the main chat re-runs the script. When one run is red and another green on identical code, that is a defect to root-cause, not noise to re-roll: demand N consecutive full-suite rounds plus a mutation check (revert the fix and the new assertion must fail deterministically). An assertion that never fails against the old code proves nothing.
- **Runtime status claims need hard evidence.** Before telling the user a detached runner is alive/dead/done, gather at least two of: process creation-time + CPU-time delta over a few seconds; session/state files; on-disk effects (diff, commits, PR list). UI task panels do not show detached CLI jobs; print-mode logs stay empty until exit. Report evidence, not inference; verify before stopping a job too.
- **Regression is cumulative.** Each task's acceptance script joins the project's full suite; the full suite runs before every merge.
- **Accepted work is frozen on re-split.** A re-decomposition touches only not-yet-started tasks; accepted tasks reopen only when explicitly marked invalid; the re-split ships as an old-versus-new diff for the user to confirm before it takes effect.
- **Memory entries carry scope and date.** When an agent decides by past judgment, it names the entry or decision record it relied on, so the user can correct the wrong analogy afterwards.
- **Record every dispatch and its outcome.** Model used, rounds of revision, whether fallback ran; plus the outcome measures the project can collect — whether the change was reverted or fixed by a later change, and the share of tokens spent on verification. The user reviews the data monthly and adjusts tier values from it, not from impression.
