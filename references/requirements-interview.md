# Requirements interview

The agent-initiated questioning flow behind `references/workflow.md` § Workflow step 1. Read when the user states an idea or request whose real need is not yet clear: a product, a feature, a change, a document, a design, anything. A request that is already an explicit, single edit needs no interview.

| When | Read |
|------|------|
| Starting the interview | § Start, § Lead with knowledge |
| Running rounds | § Rounds |
| Deciding it is done | § Stop and confirm |

## Start

The agent starts the interview itself, right after the user's first message on the work. The user does not have to ask for questions.

## Lead with knowledge

The user knows what is wanted; the agent knows the domain better. The agent supplies the options, trade-offs and the questions the user would not know to ask, in words that fit the user's situation (Chinese speech order, content first; `references/conversation-norms.md` § Language).

When a domain skill exists, it supplies the topics to cover; this flow supplies how to ask. A product's topics: `jeffrey-product-dev-skill` `references/intake.md`.

## Rounds

1. Batch every open decision into one round of cards (`references/conversation-norms.md` § Asking the user): each card names its subject and background, options are short and genuinely different, free input stays possible.
2. Ask only what is unset. Check this conversation and memory first; a settled answer is never asked again.
3. Ask the decisions that belong to the user: scope, trade-offs the user would feel, anything that needs the user's environment. Settle technical details yourself and record them.
4. Offer only real options; an option with no mechanism behind it is padding and is left out.
5. A topic the user defers is closed; do not raise its details again in the same round.
6. Restate a requirement in the user's words before acting on it.

## Stop and confirm

Stop when every decision that execution would otherwise guess is settled. Then summarize the agreed understanding in the user's words and let the user correct it; the user's latest wording wins over earlier text. The agreed understanding is the input to the split (`references/workflow.md` § Workflow step 2). The interview writes nothing durable.
