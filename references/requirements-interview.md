# Requirements interview

The agent-initiated questioning flow behind `references/workflow.md` § Workflow step 1. Every time the user raises a request, at any point in a conversation (opening message, added scope, feedback on delivered work), first judge whether what the user wants can be determined from it. When it cannot, whether it is a product, a feature, a change, a document, a design or anything else, interview by this file and keep asking until it can. A request that is already clear, such as an explicit single edit, needs no interview.

| When | Read |
|------|------|
| Starting the interview | § Start, § Lead with knowledge |
| Running rounds | § Rounds |
| Deciding it is done | § Stop and confirm |

## Start

Start from the actual request and available evidence. Identify what outcome is wanted, who or what depends on it, and what observable result would count as done. These are lenses, not a questionnaire: if the request already settles them, act without an interview. For “rename this column to Amount”, the requested edit is also the acceptance condition.

## Lead with knowledge

The user knows what is wanted; the agent knows the domain better. The agent supplies the options, trade-offs and the questions the user would not know to ask, in words that fit the user's situation (Chinese speech order, content first; `references/conversation-norms.md` § Language).

When a domain skill exists, it supplies the topics to cover; this flow supplies how to ask. A product's topics: `jeffrey-product-dev-skill` `references/intake.md`.

## Rounds

1. Work from the broadest unresolved decision to its consequences. If the goal itself is unclear, ask one focused open question in the user's terms. Offer a card when there are real alternatives; show what each would change for the user. Group independent decisions in one round and defer questions that depend on an earlier answer (`references/conversation-norms.md` § Asking the user).
2. Ask only what is unset. Check this conversation and memory first; a settled answer is never asked again.
3. Ask the decisions that belong to the user: scope, trade-offs the user would feel, anything that needs the user's environment. Settle technical details yourself and record them.
4. Offer only real options; an option with no mechanism behind it is padding and is left out.
5. A topic the user defers is closed; do not raise its details again in the same round.
6. Where words alone obscure the choice, use a small example or contrast: for a report, “a decision in the meeting or a reference afterwards?”; for a data change, “skip duplicates or update the existing record?”. Use the user's actual context rather than these examples verbatim.

## Stop and confirm

Stop asking when the agent can state what the user wants without guessing and further answers would not change the deliverable or its acceptance. Every interview then ends with a restatement: put the goal, the boundary and the completion condition back to the user briefly, marking which points are the user's words and which are the agent's inferences. The restatement goes out as a reply of its own with no card in it; the card asking whether it is right is sent on its own afterwards (how, per app: `<agent>-spec.md` § Asking the user). A correction is folded in and the restatement goes back for confirmation. Execution, or the task split when one is needed, starts once the user confirms. A request that needed no interview goes straight to execution. The interview writes nothing durable.
