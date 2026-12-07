# Verification: proving a change on the real artifact

Read this when a task needs proof that it works, when a project has no scripted way to prove its behavior, when a review is about to start, or when a property matters beyond what tests reach.

| When | Read |
|---|---|
| Deciding what counts as proof for a task | § Prove the real artifact |
| A project has a runnable surface and no way to drive it | § Project verification skill |
| A review is about to start | § Review reads evidence |
| Tests cannot reach the case that breaks a promise | § Formal verification |
| A decision or a review is contested | § Second opinion |

## Prove the real artifact (2026-12-07)

Verify against the real artifact: run the feature, read the actual value, inspect the real diff. A proxy, the executing model's own report, or a successful build is not verification.

Where a project has a runnable surface (a UI, a CLI or TUI, a desktop app, a service, a library), the check runs that surface and leaves evidence (§ Project verification skill). Script checks (`stride-toolbox` `run_checks.py`) stay the floor: they settle what they can, and the advanced tier still judges what no script covers.

## Project verification skill (2026-12-07)

Every project with a runnable surface carries a project-local skill that lets an agent drive the real app the way a user does and capture evidence. It is written for an agent that reads it cold, mid-task, and has never seen the app. Its facts come from the repository; the user is asked only for what the repository cannot show.

### What the skill contains

- **Launch** — the exact command that starts the app for verification, and how to tell it is ready. Ready means usable, not merely answering: include migrations and seed data, and say what a usable state looks like. Include teardown.
- **Doctor** — one read-only check that answers whether this instance is worth driving: process up, right build, the port is ours, auth valid. An agent runs it first whenever anything looks off.
- **Drive** — the harness recipe with this repository's real selectors and commands. Prefer stable handles (accessible names, data attributes, prompt strings, route paths) over coordinates and tab order.
- **Evidence** — what to capture and where it goes. The proof standard: exercise the real user path rather than internal setters or test-only endpoints; capture the action and the resulting state, not only the final screen; verify side effects (files written, rows inserted, messages sent) alongside what is visible. Mocks stand only where a production boundary already isolates the external system.
- **Cleanup** — how to tear down what the run created. Kill what the run started, never by process name. Cleanup removes instances and scratch state and keeps the evidence.
- **Helpers** — every script the skill ships is executable, and the skill body shows how to call it.

### Feature map

The skill carries a feature map: an index plus one file per user-facing feature, seeded from routes, commands, menus or docs (the top few to start). Each file answers, from the user's point of view: what the feature is, how to reach it, how to drive it with the harness, what observable end state proves it works, and the gotchas.

The map is the project's maintained verification source. A journey that lacks a precondition reports the failure and its reason; the journey is never weakened to make it pass. A proof that drives one convenient entry point is incomplete while the map lists others.

### Prove the skill before handing it over

Run the generated skill's own instructions end to end once: launch, doctor, drive one mapped feature, capture evidence, clean up — then confirm the evidence still exists where the skill says. A generated skill that was never executed is a draft, not a deliverable. When it was proved against a stand-in for the real target, list every step the stand-in did that the target will not; those steps stay unverified until a run on the real target covers them.

## Review reads evidence (2026-12-07)

A review reads the verification artifacts — recording, screenshot, diagram, report — rather than the diff alone; the diff stays for what artifacts cannot show. For visual or interactive work the artifacts are the primary review material, and the acceptance verdict is given on them.

## Formal verification (2026-12-07)

Use it where a break costs the most and tests reach least: the order of concurrent steps, retries, state machines, parsers, unsafe code. The question chooses the tool. Whether events can happen in a bad order suits a model checker over a small model of the design; whether the code itself behaves for every input suits a verifier that runs on the code; a property that must hold at every size may need a proof. Prefer a tool the project's developers can install and run, and tell the user why it was chosen.

What a formal check owes:

- **True to the code.** Every part of the model or proof points at code a reviewer can open, and what the verification treats as one indivisible step is one step in the code.
- **Able to fail.** Show the property failing on a broken variant of the code it guards (a removed check, a reordered step). A check never seen failing proves nothing.
- **Findings stay findings.** Report a break with its counterexample in the code's terms. Do not weaken the property or the model until it passes, and do not change product code unless the user asks.
- **Honest about scope.** State what is verified, under which bounds and assumptions, and what is left out; a pass covers the model or the bound, not the whole system.
- **Readable without the tool.** The property and the harm in one plain sentence each; a counterexample as a short sequence of steps in the code's words.
- **Cheap to rerun.** One command, a reproducible tool version, and a run short enough that the next agent runs it on every relevant change.
- **Kept in step with the code.** Record which files and functions each check covers and the commit at which it last matched them; when the covered code changes after that commit, the next agent sees that the verification needs another look.

## Second opinion (2026-12-07)

A contested decision or a review may ask for a second opinion from a model of another vendor. The mechanism, and what a second opinion may not change, live in `tier-models.md` § Switching models › Second opinion.
