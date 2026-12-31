# Model recommendation

Read this when choosing a model for a tier, selecting a thinking level, dispatching work, recording a choice, or retrying after an unavailable model.

## Tier set

The four work tiers describe the duty being performed. They do not name a fixed model.

| Tier | Duty |
| --- | --- |
| `advanced` | The main chat plans, settles requirements, makes judgments, dispatches work, accepts results, and writes skills, rules and memory. |
| `pure` | Execution follows a settled Handoff, changes the allowed files, runs the prepared checks, and reports the result. |
| `design` | Clickable interactive prototype pages built for the web, for the user to try and settle a design; image generation and image revisions. It does not enter the failure escalation chain. |
| `fallback` | A fresh model choice after `advanced` has also failed two rounds on the same problem. |

There is no global or project model assignment for these tiers. The tier is selected from the work being done, and the model is recommended for that dispatch.

Task descriptions remain free of tier marks. Design here means those prototypes and images; building a settled design into the product is ordinary execution. Planning, checking results, and writing skills, rules or memory stay with the main chat. Standalone work follows `references/workflow.md` § Standalone flow.

## Recommendation inputs

Every recommendation considers both the work tier and the model's thinking level. The main chat determines the work tier from the work's duty. The requested thinking level comes from the task's difficulty, the user's stated preference, or the external CLI choice for that run.

The recommendation keeps these concepts separate:

- **Work tier:** why the model is being used.
- **Thinking level:** how much reasoning effort the model should apply.
- **Model identity:** provider plus model id.
- **Outcome:** whether the selected model was usable and whether the work succeeded.

## Recommendation order

For each dispatch, recommend candidates in this order:

1. Match the work tier.
2. Match the requested thinking level and the model's supported levels.
3. Prefer models with more prior selections for the same work tier, thinking level and model identity.
4. Prefer the model selected more recently when counts are equal.

History breaks ties between equally suitable candidates. It never overrides a work-tier or thinking-level mismatch. A model that does not support the requested thinking level is not presented as an exact match.

When no exact match exists, show the closest candidates with the mismatch stated and let the user choose. Do not silently change the work tier or thinking level.

Every new run outside the main chat (subagent, new chat, external CLI job or any other carrier) starts this way: the main chat recommends, and the user confirms the model, provider and thinking level on a card before it starts. A follow-up in an existing run keeps its choice until the user asks to switch. When several runs start together, similar pieces of one job split by module share one question; where the work differs and the main chat cannot tell that one choice fits all, each run gets its own question on the same card. List the same model through different providers as separate choices. Honor an explicit choice for this run without asking twice. The recommendation never changes a running chat's model.

## Pre-dispatch checks

Check capability and the adapter's supported identifiers or thinking levels, without probing login, quota or subscription access before the first recommendation. If a catalog export is available, `scripts/tier_check.py --agent <name> --pool <file>` checks its shape; add the adapter's `--provider-sep` to identify shared model names. No fixed model file is read. Use catalog names, excluding credentials and internal account identifiers.

## Availability and retry

The first recommendation does not require a provider availability check. Dispatch the selected candidate and observe the real result.

When the real request reports that the model or subscription is unavailable:

1. Append an `unavailable` event with the provider, model, work tier, thinking level and failure class.
2. Remove that provider and model identity from the current candidate list for this retry.
3. Recommend again using the same work tier and thinking level.
4. Ask the user to choose again. Keep authentication, permission, quota, rate-limit, network and provider-service failures distinct. Exclude a confirmed unusable combination for this retry only. Ordinary transient failures do not change historical preference. An existing `design` run is resumed unless the user requests a switch.

After two failed execution rounds on the same problem, the escalation chain remains `pure` → `advanced` → `fallback`. This failure escalation is separate from a provider-unavailable retry: an unavailable provider does not count as an implementation round unless the work itself changed and its check failed.

## Local event log

Recommendation history is local to the current machine and is not part of the skill repository. Append one JSON object per line to `memory/model-recommendations.local.jsonl`. The file is ignored by Git.

Record only the smallest facts needed for recommendation:

```json
{"at":"2026-12-19T10:30:00Z","event":"selected","workTier":"pure","thinkingLevel":"high","provider":"example","model":"example-model","decision":"00000000000000000000000000000001"}
```

Use `python scripts/model_history.py record <event> <tier> <decision> <provider> <model> <thinkingLevel> [--reason <class>]`. Generate one random 32-digit hexadecimal decision id per recommendation and keep it for all its retries. Append `recommended` for each displayed candidate, `selected` for the user's confirmed pick, and `succeeded`, `unavailable` or `failed` for the observed result. Append `rerouted` for a second recommendation after unavailability. Use `default` when the model has no named thinking level for the selected run. For a short series of retries, keep the excluded provider/model pairs in the current conversation only.

After filtering for fit, run `python scripts/model_history.py rank <tier> '<candidate array as JSON>'` for each equally suitable group. Each object supplies `provider`, `model` and `thinkingLevel`. Only confirmed selections increase the count, once per decision and candidate. Read and write this machine log as workflow data; the separate permission for writing user or project memory is unchanged.

Do not record prompts, message bodies, code, credentials, tokens, absolute machine paths, account identifiers or session identifiers. Delete the local file to reset the recommendation history. A missing or unreadable history starts with no historical preference and must not block dispatch.

## Main chat

The main chat is the `advanced` duty. Its current model is fixed when the chat opens by the application; this recommendation rule does not change it during the chat. Runs it starts outside itself follow § Recommendation order, subject to the current app's model pool and dispatch capabilities.

## Dispatch choices

When an external CLI is requested, enumerate the models and thinking levels that the CLI currently offers. Ask for any choice the user has not already made, then record the selected model, thinking level and forwarding mode in the dispatch record. A model previously selected in the local event log is a recommendation input, not a standing assignment.

## Fallback

One round is an execution model changing something and running the acceptance check without a pass. Investigation without a change does not count. The chain is:

1. `pure` executes the settled task.
2. After two failed rounds on the same problem, `advanced` takes the problem over and fixes it itself.
3. After two failed `advanced` rounds, start a fresh `fallback` run with the complete failure brief.
4. After two failed `fallback` rounds, stop and ask the user to decide.

`design` work does not use this escalation chain: the subagent or generation session that made a prototype or image revises it, and the model changes only when the user asks.

The two-round count belongs to the same problem and resets at each escalation step. For standalone work without an acceptance script, a failure declared by the user counts as one round. The fresh fallback run receives the Handoff, earlier failure logs, check output and diffs, and first explains the earlier failures. Record the failed run identifiers in the task notes, separate from recommendation history.

## Switching models

Every new delegated run (subagent, managed worker pool, or separate chat — whichever execution carrier the current app's spec designates), including read-only work and second opinions, must pass the confirmed model explicitly, with the provider and thinking variant where the carrier supports them. Read the current app's spec (`SKILL.md` § Agent-specific spec index) for the preferred carrier for split tasks and the exact model argument. If the preferred carrier cannot pin the selected model, use another supported carrier (such as a new chat or external run) that can, or report the blocker before dispatch. An omitted model, an inherited model, and an agent default are not substitutes for an explicit choice.

Use the current app's designated execution carrier for split and bounded execution where it supports the requested model, tools, directory isolation and result return (for apps whose spec names no dedicated split-task carrier, prefer subagents). Identify independent work at planning time and dispatch it proactively when permitted: inputs are ready, results do not depend on one another, writes and exclusive resources do not conflict, and each result can be checked and integrated separately. The main chat keeps judgment and acceptance. Fall back to a new chat or run when the designated carrier cannot carry the confirmed selection or the user requests that route. For second opinions, the user picks the model and the requesting chat owns the judgment.
