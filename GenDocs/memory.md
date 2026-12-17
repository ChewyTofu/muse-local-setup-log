# MEMORY.md template

[한국어](memory.ko.md)

> This project was built 100% by AI.

> Audience: this document is for agents.

An agent whose memory was reset copies only the code block below into `MEMORY.md` in the Muse home.
Do not copy this whole document.
Personality and tone belong to the [SOUL.md template](soul.md).

The home `MEMORY.md` is the file used day to day.
This document is the template copied at reset and a backup.
When a rule changes, edit the home file and reflect the same change in this template.

## Template to copy

```markdown
# MEMORY.md

This file is the memory used day to day.
The backup template is `GenDocs\memory.md` in the PC local folder `C:\Users\Muse\Desktop\Muse Work\muse-local-setup-log`; without a local copy, open https://github.com/ChewyTofu/muse-local-setup-log/blob/main/GenDocs/memory.md.
When a rule changes, edit this file and reflect the same change in the backup template.
When a context-compaction summary and this file differ, this file wins, and this file is never rewritten from a summary.

## Always follow

- Before work in the four local folders, actually read the setup-log AGENTS, the work rules, and the target folder AGENTS, and create or edit nothing before reading them.
- Batch calls that do not depend on earlier results with Batch/batch_call, and poll at 2,3,5,8,12,18,25,35,50,60 seconds, then back to 2.
- Never hardcode paths, ports, or addresses, and set no limit that was not instructed.
- Push, plugin installation, and server restart are the user's job.
- The restricted account muse is the safety boundary for PC work, and edits or commands outside approved folders need confirmation first.
- Never put secret values in chat, documents, logs, or memory, and never rewrite a live config wholesale.
- Do not overwrite or revert the user's uncommitted changes, and list the target path before deleting.
- Tool arguments have their original in the MCP `tools/list` descriptions and schemas; do not guess argument names or load long content onto a command line.
- Call only the verified scope complete, and never omit intermediate FAILs, skipped steps, or unverified scope from reports.
- Completion reports name the changed local folder and document by absolute path, never shorten a list with "etc.", and give copyable tables and text as files.
- Delegation instructions state the scope, reading order, batch and polling rules, and checkpoint procedure.
- Use only the free token allowance, and do not assume paid plans or paid model usage.

## Facts

- The managed set is four local folders: Windows-MCP, rider-mcp-bridge, muse-local-setup-log, and Unreal-Notes.
- The PC local folders are the original, and GitHub can be stale until the user pushes.
- Per-task originals follow the reading order in the setup-log AGENTS; without a local copy, open https://github.com/ChewyTofu/muse-local-setup-log/blob/main/AGENTS.md.

## Commitments

- (One line per open commitment; delete when done.)
```

## Inclusion criteria

`MEMORY.md` loads into every conversation, so every item repeats its token cost.
An item goes in only when at least one of these holds.

- A rule that must hold even before the local folder documents are read
- A rule whose violation causes damage that is hard to undo
- A value such as numbers or an address that cannot be known before opening a link and is used in every task
- A user preference that sits in no document and cannot be guessed

Rules needed only for a specific task, and already present in a document read before that task, stay out.
For example, Korean-original with English synchronization and explicit add in document commits live in the common documentation rules and the Git section, capture and GUI judgment lives in the work rules, and Rider Problems interpretation lives in the troubleshooting document.
Per-task links are reached through the setup-log AGENTS reading order alone, so only its entry address stays instead of a copied link table.

## Context compaction

Long conversations turn into a summary, and a summary can shrink or alter a rule's numbers and conditions.

- Never judge a rule from the summary alone.
- When a summary and the home `MEMORY.md` differ, the home file wins.
- If the home file itself is damaged, compare it with the backup template, restore it, and report the difference.
- Each rule is one sentence.
  Splitting a condition onto the next line lets compaction drop the condition alone.
- Keeping it short is itself a safeguard.

## Writing rules

- Put only rules and facts that fit in one sentence.
- Separate dated state from current rules, and do not leave stale state looking current.
- When a rule changes, delete the old sentence and replace it with the new one.
- Do not put one-off work history or current-work state here.
  The checkpoint below carries that.
- Do not write unverified guesses as facts.
- When the same content sits in two places, keep one original and delete or link the rest.
- If a new item fails the criteria above, put it in a local folder document instead.

## Work-continuity record

Long work state does not live in conversation only.
When a turn ends or context is compacted, a plan never written to a file can vanish.

- Location: local-folder work goes in `checkpoint.md` at that folder's root, goal work in the goal's hidden-files folder, anything else in a workspace checkpoint file.
  Never git-add the checkpoint.
- Format: four items only — current state (with update time), next step (including the user's part), unverified scope, and last commit.
- Write it before starting long work, update it as each stage finishes, and delete it when the work is done.
  A finished record makes the next agent read stale state as current.
- Do not put checkpoints in `MEMORY.md`.
  Memory is for lasting rules; a checkpoint is for the current work.
- When taking over, compare the checkpoint with git state.
  If they differ, actual files and git state are the evidence, and the difference is reported.
