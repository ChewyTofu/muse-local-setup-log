<!-- h:ab833e -->
# muse-local-setup-log/GenDocs/User/soul-and-memory.md — what SOUL and MEMORY are

[한국어](soul-and-memory.ko.md)

> This project was built 100% by AI.

> Audience: this document is for users.

This document explains where personality and rules live so that an agent whose memory was reset can define itself and start work.
The agent templates and writing rules live in [muse-local-setup-log/GenDocs/Agent/soul.md](../Agent/soul.md) and [muse-local-setup-log/GenDocs/Agent/memory.md](../Agent/memory.md).

<!-- h:6a5b6d -->
## At a glance

The documents split into three kinds.

- `~/SOUL.md` in the Muse home folder holds personality and tone.
  It loads into every conversation.
- `~/MEMORY.md` in the Muse home folder holds must-not-forget one-line rules and the work-start gate.
  It loads first in every conversation.
- Documents in the muse-local-setup-log local folder hold the originals for procedures and explanation.
  The agent reads them before work.

When the agent name has not been decided yet, that state is written as it is on the name line of `~/SOUL.md` in the Muse home folder.
When a name is decided, only that line changes to the decided name.
Personality and rules are separate because changing tone and changing work rules are different jobs.
Mixed in one file, editing tone would shake the rules and editing rules would shake the tone.

<!-- h:3b8da4 -->
## Template and copy

muse-local-setup-log/GenDocs/Agent/soul.md and muse-local-setup-log/GenDocs/Agent/memory.md are template documents.
Only the code block in each document is copied into `~/SOUL.md` and `~/MEMORY.md` in the Muse home folder.
The whole document is never copied.

Explanation outside the code block is not copied, so it is read only once at reset and never in later conversations.
Content needed in every conversation must therefore sit inside the code block.
Writing explanation outside the code block is a design mistake.
Explanation belongs in a separate user document such as muse-local-setup-log/GenDocs/User/soul-and-memory.md.

`~/SOUL.md` and `~/MEMORY.md` in the Muse home folder are the files used day to day.
muse-local-setup-log/GenDocs/Agent/soul.md and muse-local-setup-log/GenDocs/Agent/memory.md are the templates copied at reset and the backup.
When a rule or the tone changes, edit the file in the Muse home folder and reflect the same change in the template code block.
That way the next reset starts with the same personality and rules.

<!-- h:fa3df2 -->
## Why MEMORY is the gate

`~/MEMORY.md` in the Muse home folder loads first in every conversation.
The work-start gate therefore sits at the top of `~/MEMORY.md` in the Muse home folder.
The gate forbids other tool calls until muse-local-setup-log/AGENTS.md, muse-local-setup-log/GenDocs/Agent/work-rules.md, and `AGENTS.md` at the root of the local folder being worked on are read and the existence of `checkpoint.md` is checked.

A rule that says "read the documents" cannot reach an agent that has not read the documents if the rule lives only inside those documents.
`~/MEMORY.md` in the Muse home folder, loaded first, must enforce the reading for document separation to actually work.

<!-- h:81d925 -->
## What belongs in MEMORY

`~/MEMORY.md` in the Muse home folder loads into every conversation, so every item repeats its token cost.
Only items matching at least one of the following go in.

- A rule that must hold even before the local folder documents are read
- A rule whose violation causes damage that is hard to undo
- A value such as numbers or an address that cannot be known before opening a link and is used in every task
- A user preference that sits in no document

For example, the batch and polling interval numbers are used in every task, and the rule against loading long content onto a command line must hold from the first document-reading call, so both stay in `~/MEMORY.md` in the Muse home folder.
Rules already present in a document read before a specific task, such as Korean-original with English synchronization, explicit add in document commits, and screen-capture judgment, are not copied into `~/MEMORY.md` in the Muse home folder.
Link tables are not copied either.
The Purpose and reading order section of muse-local-setup-log/AGENTS.md alone reaches every per-task original document.

<!-- h:146158 -->
## Context compaction

Long conversations turn into a summary, and a summary can shrink or alter a rule's numbers and conditions.
Rules are therefore never judged from the summary alone.
When a context-compaction summary and `~/MEMORY.md` in the Muse home folder differ, `~/MEMORY.md` in the Muse home folder wins.
If `~/MEMORY.md` in the Muse home folder itself is damaged, it is compared with the backup template code block, restored, and the difference is reported.
That rule itself is needed in every conversation, so it sits as one line inside the `~/MEMORY.md` code block in the Muse home folder.

Each rule is one sentence for the same reason.
Splitting a condition onto the next line lets compaction drop the condition alone.
Keeping it short is itself a safeguard.

<!-- h:71c21a -->
## Work continuity

Current-work state never goes into `~/MEMORY.md` in the Muse home folder.
The current state and next steps of work in progress belong in `checkpoint.md` at the root of the local folder being worked on.
The table of `checkpoint.md` locations sits inside the `~/MEMORY.md` code block in the Muse home folder.
The `checkpoint.md` file must be findable even before the documents are read.
The original for `checkpoint.md` format, update timing, and deletion timing is the [Work-continuity checkpoint section of muse-local-setup-log/GenDocs/Agent/work-rules.md](../Agent/work-rules.md#work-continuity-checkpoint).
When work ends, `checkpoint.md` is deleted.
A finished record left behind would make the next agent read stale state as current state.

<!-- h:c58cb2 -->
## Order after a reset

An agent whose memory was reset starts from muse-local-setup-log/AGENTS.md alone.
The code block in muse-local-setup-log/GenDocs/Agent/soul.md is copied into `~/SOUL.md` in the Muse home folder, and the code block in muse-local-setup-log/GenDocs/Agent/memory.md is copied into `~/MEMORY.md` in the Muse home folder.
Then muse-local-setup-log/GenDocs/Agent/work-rules.md and `AGENTS.md` at the root of the local folder being worked on are read, and `checkpoint.md` is checked.
The detailed order lives in the Bootstrap after a memory reset section of muse-local-setup-log/AGENTS.md.
