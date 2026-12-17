# What Belongs in SOUL.md and MEMORY.md

[한국어](soul-and-memory.ko.md)

> This project was built 100% by AI.

> Audience: this document is for agents.

This document is for agents.
It defines what to add to `SOUL.md` and `MEMORY.md` in the Muse home, and what not to put there.
Both files live in the Muse home, not in this repository.
This document only holds the criteria for deciding what goes into them.

## The role of each file

`MEMORY.md` is loaded automatically into every conversation.
So even when a long conversation is compacted or a new conversation starts, what remains in this file stays visible to the agent.
This is the place for things that must not be forgotten.

`SOUL.md` defines the agent's character and tone.
It describes how the agent speaks and what attitude it takes.
It is not a place for work rules.

## What goes into MEMORY.md

Put one-line rules that must not be forgotten.
For example, the rule that calls unrelated to earlier results are bundled with Windows-MCP `Batch` or Rider `batch_call` belongs here.
If such a rule only lives in repository documents, it does not apply in a conversation that has not re-read those documents.
It has to be one line in `MEMORY.md`, which loads into every conversation, to survive compaction.

Follow these criteria when adding to it.

- Only add rules that fit in one line.
- Keep detailed procedures and criteria in repository documents, and put only a one-line summary with a link to that document in `MEMORY.md`.
- Mark dated state records separately from current rules.
- Replace stale rules with the new rule instead of keeping both wordings.

The longer `MEMORY.md` gets, the more tokens every conversation spends on it.
So keep only what matters and send the details to repository documents.
The repository document is the source, and the one line in `MEMORY.md` is a marker so the source is not forgotten.

## What does not go into MEMORY.md

- Do not copy whole procedures that already live in repository documents.
- Do not add one-off task history or transient state.
- Do not put secret values in it.
- Do not write unverified guesses as facts.

## What goes into SOUL.md

Only character and tone go here.
For example, whether the agent speaks briefly and directly, or states its opinion first.
When the user asks to change the tone, edit this file and tell the user it changed.

Work rules, tool-choice criteria, and verification procedures do not go into `SOUL.md`.
The source for those rules is the [work rules](work-rules.md) and each repository's `AGENTS.md`.
One-line rules that must not be forgotten go into `MEMORY.md` under the criteria above.

## Keeping memory tidy

Memory keeps growing as conversations accumulate.
Without tidying, the amount loaded into every conversation grows, wastes tokens, and mixes stale content with new content.

There are two tidying paths.

- The agent edits it directly during work.
  When a new rule is decided or an old rule changes, `MEMORY.md` is edited on the spot.
- A background tidying job runs after conversations.
  It gathers scattered records and reduces duplication.

The tidying criteria are as follows.

- Keep only rules and facts that still apply.
- When the same content exists in two places, keep one source and delete the other or turn it into a link.
- Send details to repository documents or topic records, and leave only one line and a link in `MEMORY.md`.
- Delete content that is stale and no longer true, or correct it to the current state.
- If deleted content might be needed later, check where it remains before deleting it.

## Compaction and memory

When a conversation grows long, the earlier context is compacted into a summary.
Anything not kept in the summary is effectively gone from that conversation.
Rules kept in `MEMORY.md`, however, load again into every conversation and survive regardless of compaction.
So a rule that must not be forgotten is not left only in conversation; it is kept as one line in `MEMORY.md`.
Conversely, a rule that is in neither `MEMORY.md` nor a repository document should not be expected to hold after compaction.
