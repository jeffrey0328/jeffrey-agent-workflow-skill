# Case index

Cases come from use, not from the author's imagination. A case is added here only after the same kind of failure has repeated, as recorded in [pitfalls](../memory/pitfalls.md), and the rule text was not enough to prevent it. Each case names what was skipped and the move that now prevents it.

| Case | What went wrong | Correct move | Source record |
|------|-----------------|--------------|---------------|
| Reply rules skipped | A report came out with English words, code names and no outcome shape, though the rules were written in the skill | The rules sit in the hub's always-apply block and the draft runs through the reply check before it is sent | Reply rules written down but skipped in every report |
| Closing question written as prose | A reply ended with a plain "do you want me to …?" sentence instead of a card | Any yes/no or preset question, including a closing one, goes on a question card in the same turn | (rule text; see `references/conversation-norms.md` § Closing questions go on a card) |
| Skill invoked without syncing | A skill was invoked and acted on while its checkout was behind the remote; the old text was read as current | Run the sync command first, and re-read the skill text when the sync changed it | Stale skill snapshot read as current rules |
| Dispatched run waited on silently | A dispatched run stayed quiet past the launch window and nobody inspected it until much later | Watchdog: past the window, inspect the log, process and last line, and install a monitor when the job outlives the turn | (rule text; see `references/delegate-new-chat.md` § Watchdog) |
