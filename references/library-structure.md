# Library structure

Every library the user asks for is built to this one layout, so any skill finds what it needs in the same place. A library is a folder of the user's own reusable material, kept outside every project and skill repository; a skill reads it before it works. This is the generic layout for every library kind; the design library this skill reads is one of them (`references/library.md`). Return to [SKILL.md](../SKILL.md).

| When | Read |
|------|------|
| Creating a library, or moving one | § Layout, § Creating a library |
| Naming a folder or file in a library | § Naming |
| Filing an entry or a principle | § Entries |
| A library does not match the layout | § Existing libraries |

## Layout

```text
<library root>/
  README.md                      index: one line per library
  <kind>-library/
    README.md                    what this library is for and who reads it
    wholes/                      complete finished things
      <entry-slug>/
        entry.md
        ...files of the entry
    parts/                       reusable pieces
      <part-kind>/
        <entry-slug>/
          entry.md
          ...files of the entry
    principles/
      user-level-principles.md   the user's standing rules for this kind
      choices-log.md             short log of choices with the user's stated reasons; created with the first choice
```

- One library root per machine, holding every library. The user picks its location once; the next library does not ask again.
- `<kind>` is one English noun for the content type (`design`, `code`, `writing`). One library per kind.
- `wholes`, `parts` and `principles` exist in every library, empty or not. Never rename, add or drop one of the three; anything else goes inside them.
- `<part-kind>` groups parts by what they are (for design: `layout`, `typography`, `controls`); the user may add kinds.

## Naming

- Every folder and every file in a library is named in English: lowercase letters, digits and hyphens, no spaces. A library folder ends in `-library`. An entry folder is a short descriptive slug; dates live inside `entry.md`, never in names.
- File contents (README, entries, principles) are written in the user's language.
- A filed asset is renamed to an English slug; its original name goes in `entry.md` only when it matters.

## Entries

An entry is a self-contained folder holding an `entry.md` and its files.

- **Wholes:** `entry.md` carries the title; what it is for and for whom; where it came from (the user's own project, or for a real product its address and the date it was seen); why it was kept; the files.
- **Parts:** `entry.md` carries the name; the kind; one openable sample.
- File an entry only after the user chooses it. An empty folder beats an invented example.
- `principles/user-level-principles.md` is a list of `## <n>. <title>` blocks; each states the rule, its source (date, project) and where it has been applied. Project-level principles stay in the project, not here.

## Creating a library

1. Confirm the kind name with the user on one card; a kind the user already stated is not asked again. Take the library root from `COMMON_LIBRARY_ROOT` in this skill's git-ignored `local.md`; if it is unset, ask once where it lives and save it there.
2. Create `<kind>-library/` with `wholes/`, `parts/`, `principles/` and its `README.md`.
3. Add one line for it to the root `README.md` index; create the index when it is missing.
4. Save the new folder's path in the git-ignored `local.md` of the skill that reads this library, under that skill's key (for example `DESIGN_LIBRARY_PATH`), and add the key with a `<PLACEHOLDER>` value to that skill's `local.example.md`.
5. Tell the user what was created and where, in one short list.

Left alone unless the user asks: cloud sync and a git repository. Libraries stay out of skill and project repositories, and hold no credentials (those stay under `SECRETS_DIR`). An absolute library path lives only in `local.md`, never in committed text.

## Existing libraries

A library that does not match this layout is brought into line the next time it is touched. Tell the user before renaming anything.
