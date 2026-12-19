# Pitfalls

Right-or-wrong failures observed while using this skill. Each entry: Symptom, Cause, Do next time. Layout rules: `jeffrey-agent-check-skill` `references/skill-authoring.md` § Experience records.

## Distilled

Patterns across the log; consult these before adding a new rule.

| Pattern | Entries that show it | Do next time |
|---------|----------------------|--------------|
| A precondition on the agent's own action is skipped until one command does it and an always-apply line names it | Stale skill snapshot read as current rules; Reply rules written down but skipped in every report; Submitted a task for human review and did not hang the watcher | Put the rule in the hub's always-apply block and give it a script (`preflight.py`, `check_reply.py`, `check_hub.py`); do not rely on a reference section alone |
| Prose rules lose to habit; the same correction repeats | Reply rules written down but skipped in every report; Stopped at the read-only part of the user's request | Lift the rule or script it; a repeated correction gets a case in `examples/` |
| Claimed state must come from a command run now, not from assumption | Stale skill snapshot read as current rules; An exit code of 0 proves nothing (acceptance); Landing a fork failed because the GitHub CLI picked the upstream repository | Read the script's own output (`OK` / `synced`, exit code, guard), re-run it before concluding, and fix the check when it misses a case |
| A dependent step must run after its input exists | A file read ran in the same parallel block as the copy it depended on | Sequence dependent reads in their own step; read back what was registered |
| Environment, not the task, explains a mystery stall | Stalled external run that was not dead; Script file blocked by the machine's execution policy; Non-ASCII text piped from the shell into Python came out mangled | Check the environment first (proxy app, policy, encoding), then retry nothing blindly; record the cause |
| A safeguard nobody reads is dropped; a rule whose mistake cannot happen is deleted | An expiry date nothing reads | Name what reads a field and what happens when it trips; otherwise drop it |

## Log

### Stale skill snapshot read as current rules

**Applies to**: start of a conversation on a Cloud VM that boots from a prebuilt snapshot.
**Symptom**: a snapshot about 8 hours old still carried the previous rule text although the new rule was already on the trunk; a new conversation read the old text as current. A fresh VM also lacked pull requests merged the same day and this skill's newest rules.
**Cause**: the snapshot lags GitHub, and having run the sync was taken as proof that it worked.
**Do next time**: follow `SKILL.md` § Start of conversation: compare `git rev-parse HEAD` with `origin/<branch>` after the fetch, and check that the skill path points at that checkout, before reading any skill file.
**Logged**: 2026-11-15

### Stalled external run that was not dead

**Applies to**: external-CLI dispatch on a proxied machine.
**Symptom**: a batch stayed quiet, retried for about 1 h 45 min, and finished normally once the user reopened the proxy app.
**Cause**: the proxy service was down while the proxy env vars were set; the CLI kept reconnecting.
**Do next time**: follow `references/external-cli-dispatch.md` § Proxy env: probe the log, ask whether the proxy app is up, and do not re-dispatch.
**Logged**: 2026-11-24

### Script file blocked by the machine's execution policy

**Applies to**: any machine whose shell refuses to run script files (`.ps1` on Windows).
**Symptom**: a helper written as a `.ps1` file failed to start with a policy error, and time went into retrying.
**Cause**: the execution policy forbids script files; it is a machine setting, not a bug in the script.
**Do next time**: run the commands inline in the shell, or write the helper in Python; never change or bypass the policy to run the file.
**Logged**: 2026-12-11

### Non-ASCII text piped from the shell into Python came out mangled

**Applies to**: Windows shell sessions that hand Chinese or other non-ASCII text to Python.
**Symptom**: text sent through a pipe or a here-string into `python` arrived as question marks or wrong characters, and a file written from it was corrupt.
**Cause**: the shell and the Python process disagree on the code page of the pipe.
**Do next time**: write the text into a UTF-8 `.py` file (or use `\u` escapes) and run that file; write files with an explicit UTF-8 encoding and `newline=''` so existing line endings stay.
**Logged**: 2026-12-11

### The same multi-step git landing function written by hand again and again

**Applies to**: a session that lands several branches by pull request.
**Symptom**: the same hand-written function (push, pull request, merge, cherry-pick the shared part, sync branch, delete branches) was typed five times in one session, each time with its own small slips.
**Cause**: the Default flow existed only as prose, so each landing was rebuilt from it.
**Do next time**: use `scripts/git_land.py` (`--dry-run` first); turned into steps in `references/git-workflow.md` § Git workflow.
**Logged**: 2026-12-11

### Submitted a task for human review and did not hang the watcher

**Applies to**: any project run on the task board where a task stops at `awaiting_human`.
**Symptom**: the user clicked pass on the task page and nothing woke the conversation; the agent only found the accepted task much later through `pull_events`, when the user asked about the callback.
**Cause**: the rule existed in the board skill (hang the watcher after submit, seed the cursor first) but is four manual steps, so it was skipped after each submit.
**Do next time**: in the same step as `submit_task` for a human-review task, seed the cursor with `pull_events` and start `stride watch` as a background command; a later submit re-hangs it, because the previous one exits on the agent's own write. The board skill (`stride-workbench`) is vendored from the Stride repository: a helper that does the four steps in one command belongs there, not in this skill.
**Logged**: 2026-12-12

### A file read ran in the same parallel block as the copy it depended on

**Applies to**: registering a file as a board output, or any step that reads what an earlier command in the same block produces.
**Symptom**: the decision record registered on the board was a 404 error page of 460 characters, and the task was submitted with it.
**Cause**: the copy into the served folder and the fetch that read it were issued together, so the fetch ran first; nothing checked what was registered.
**Do next time**: run a dependent read in its own step after the write; refuse to register when the read does not start with the expected heading; after registering, read the output back and compare its size and first line before submitting.
**Logged**: 2026-12-12

### Stopped at the read-only part of the user's request

**Applies to**: any turn where the user asks to judge, check or review something.
**Symptom**: after the user asked whether a lesson belongs in a skill, the turn read four reference files and ended with no change; the user asked again and then lost patience.
**Cause**: each reading step was reported as progress, and the writing was left for the next prompt.
**Do next time**: read only what the edit needs, decide, write, run the check and report in the same turn (see `jeffrey-agent-check-skill` `references/preferences.md` § Working style, One correction, the whole class).
**Logged**: 2026-12-12

### Landing a fork failed because the GitHub CLI picked the upstream repository

**Applies to**: a repository whose remotes include both a fork `origin` and an `upstream`, landed with `scripts/git_land.py`.
**Symptom**: `gh pr create` stopped with "No commits between main and the work branch" and blank head and base, although the branch had been pushed.
**Cause**: with no default repository set, the CLI resolved the pull request against `upstream`.
**Do next time**: nothing by hand; `scripts/git_land.py` now passes `-R <owner/name of origin>` to every `gh` call (`origin_slug`, with a unit test). Also on such a machine a pre-push hook that runs `bun` needs `BUN_PATH`'s folder on the PATH of that one command.
**Logged**: 2026-12-12

### Reply rules written down but skipped in every report

**Applies to**: every reply to the user, above all reports after a change or a decision.
**Symptom**: reports came out with English words, code names, commands and no "what changed, then what is different in practice" shape; the user had to remind the agent more than once in one session, although both rules are written in this skill.
**Cause**: the skill loads as a thin index and the agent read only the sections its current task seemed to need. The reply rules sit in a section about conversation, so they never looked relevant to the task at hand, and nothing looked at a draft before it was sent.
**Do next time**: a standing line at the top of `SKILL.md` names the rules for every reply, and `scripts/check_reply.py --report <draft file>` runs on the draft before each report; fix every finding first. The rejected 2026-12-12 report is the regression in `scripts/test_check_reply.py`.
**Logged**: 2026-12-12

### Secret-word scan flagged a legitimate provider name

**Applies to**: the pre-dispatch tier check on an app whose provider names may carry the letters "token" or "sk-".
**Symptom**: C4 rejected a valid tier value because the provider prefix contained the word "token", blocking a model whose name was a real pool entry.
**Cause**: the secret-word scan covered the whole provider-qualified name, the provider prefix included.
**Do next time**: nothing by hand; `scripts/tier_check.py` now scans only the model part after the provider separator when `--provider-sep` is passed, and the whole value otherwise (unit tests cover both sides: a provider name carrying "token" passes clean, a secret word in the model part is still flagged).
**Logged**: 2026-12-15

### An expiry date nothing reads

**Applies to**: writing or reviewing a rule that adds a safeguard field (a date, an owner, a tag) to an exception or waiver.
**Symptom**: the correction rule required every check exception to carry an expiry date, but no script read the date, no behavior was defined for its passing, and no dated exception had ever been written.
**Cause**: the field guarded a failure mode (a temporary waiver turning permanent) that existing triggers already cover: the exception sits on the offending line, and the gate runs before every use and update of that content, forcing a re-judgment then.
**Do next time**: before keeping a safeguard field, name what reads it and what happens when it trips; when nothing does and an existing trigger already forces the revisit, drop the field — a rule is dropped once its mistake cannot happen.
**Logged**: 2026-12-16
