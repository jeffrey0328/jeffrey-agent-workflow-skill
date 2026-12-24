# The user's design library

The library belongs to the user and lives outside this skill. This file says how to build and use it. Return to [SKILL.md](../SKILL.md) or the [README](../README.md).

| When | Read |
|------|------|
| No library yet, or its location is unset | § First use |
| Looking something up or filing an entry | § Contents and entries |
| A design decision could apply beyond this artifact | § Propose a design principle |

## First use

Explain the idea once in plain words: a folder containing the user's finished designs, reusable parts and design principles, which the skill reads before designing. If the user declines, stop and do not ask again.

If the user wants a library, follow [library structure](library-structure.md) § Creating a library: one card confirms the kind (`design` for this library), the root comes from `COMMON_LIBRARY_ROOT` in this skill's git-ignored `local.md` (asked once when unset), and the new folder's path is saved in `DESIGN_LIBRARY_PATH` there. Large files make a git host a poor fit; a drive with a synced local folder (Baidu Netdisk and Aliyun Drive are examples) is better. Before recommending an option, check its current folder-sync feature and free space; leave sync setup to the user.

## Contents and entries

The library layout (Wholes / Parts / Principles), the entry fields, 「an empty category beats an invented example」 and 「file a new entry only after the user chooses it」 are [library structure](library-structure.md) § Entries; follow that home. Design-specific kinds for **Parts**: layout, spacing, typography, imagery, interaction samples, controls and style systems (the user may add kinds). Read the library before narrowing and recommending; show a few matching entries and let the user point.

## Propose a design principle

When a choice, correction or observed outcome suggests a reusable design principle, look for an existing equivalent first. A one-off instruction such as a particular slide title is not a principle. Do not wait for a quota of projects when the reason and scope are already clear.

State the proposed principle in one sentence, the observation supporting it, when it applies or breaks down, and exactly where it would be saved. A principle about operating an interface belongs in `jeffrey-product-design-skill`; a principle about reading or presenting information belongs in `jeffrey-document-design-skill`. A personal preference belongs in the user's design library; a project convention belongs to that project.

Ask on a question card whether to save this wording, revise it or leave it out. Only explicit approval of the wording and destination authorizes the write. If the user revises it, confirm the revision before saving. Silence, deferral, rejection and merely choosing a design do not authorize a record, including in memory or a choices log. With approval, add or refine the principle in its one home, then tell the user what was saved and where. Without a new candidate, ask nothing.
