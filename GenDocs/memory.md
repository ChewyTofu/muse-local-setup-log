# muse-local-setup-log/GenDocs/memory.md — template for ~/MEMORY.md in the Muse home folder

[한국어](memory.ko.md)

> This project was built 100% by AI.

> Audience: this document is for agents.

An agent whose memory was reset copies only the code block below in muse-local-setup-log/GenDocs/memory.md into `~/MEMORY.md` in the Muse home folder.
Do not copy the whole muse-local-setup-log/GenDocs/memory.md document.
Personality and tone belong to [muse-local-setup-log/GenDocs/soul.md](soul.md).

`~/MEMORY.md` in the Muse home folder is the file used day to day.
muse-local-setup-log/GenDocs/memory.md is the template copied into `~/MEMORY.md` in the Muse home folder at reset and a backup.
When a rule changes, edit `~/MEMORY.md` in the Muse home folder and reflect the same change in the code block in muse-local-setup-log/GenDocs/memory.md.

## Code block to copy into ~/MEMORY.md in the Muse home folder

```markdown
# MEMORY.md

## 0. Work-start gate — before any other tool call

`~/MEMORY.md` in the Muse home folder loads first in every conversation.
For work in any of the four local folders Windows-MCP, rider-mcp-bridge, muse-local-setup-log, and Unreal-Notes, make no tool calls other than reading the documents below, checking the connection, and checking whether `checkpoint.md` exists, until this order is finished.

1. Read `C:\Users\Muse\Desktop\Muse Work\muse-local-setup-log\AGENTS.md`.
2. Read `C:\Users\Muse\Desktop\Muse Work\muse-local-setup-log\GenDocs\work-rules.md`.
3. Read `AGENTS.md` at the root of the local folder being worked on.
4. Check whether `checkpoint.md` exists at the path for the local folder being worked on in the checkpoint location table below.
   If the local folder being worked on is not decided yet, check all four paths in the table.
   If `checkpoint.md` exists, read it to the end and compare it with the `git status` result run in the local folder being worked on before taking the work over.
   If `checkpoint.md` does not exist, report that there is no record to take over and start fresh.
5. If any document above cannot be read, do not start work; stop and report, naming the absolute path of the document that could not be read.
   Memory, context-compaction summaries, and earlier conversations do not replace the documents above.

| Local folder being worked on | Absolute path of the checkpoint file |
| --- | --- |
| Windows-MCP | `C:\Users\Muse\Desktop\Muse Work\Windows-MCP\checkpoint.md` |
| rider-mcp-bridge | `C:\Users\Muse\Desktop\Muse Work\Rider\rider-mcp-bridge\checkpoint.md` |
| muse-local-setup-log | `C:\Users\Muse\Desktop\Muse Work\muse-local-setup-log\checkpoint.md` |
| Unreal-Notes | `C:\Users\chewy_tofu\Desktop\Unreal-Notes\checkpoint.md` |
| Work outside the four local folders | `~/workspace/checkpoint.md` in the Muse workspace |

The original for checkpoint format, update timing, and deletion timing is the Work-continuity checkpoint section of `C:\Users\Muse\Desktop\Muse Work\muse-local-setup-log\GenDocs\work-rules.md`.

## Always follow

- Batch calls that do not depend on earlier results with Windows-MCP `Batch` or rider-mcp-bridge `batch_call`, and poll at 2,3,5,8,12,18,25,35,50,60 seconds, then back to 2.
- Never hardcode paths, ports, or addresses, and set no limit that was not instructed.
- Push, plugin installation, and server restart are the user's job.
- The restricted account muse is the safety boundary for PC work, and edits or commands outside approved folders need confirmation first.
- Never put secret values in chat, documents, logs, or `~/MEMORY.md` in the Muse home folder, and never rewrite the Windows-MCP config file (`C:\Users\Muse\.windows-mcp\config.toml`) wholesale.
- Do not overwrite or revert the user's uncommitted changes, and list the target path before deleting.
- Tool arguments have their original in the MCP `tools/list` descriptions and schemas; do not guess argument names or load long content onto a command line.
- Call only the verified scope complete, and never omit intermediate failures, skipped steps, or unverified scope from reports.
- Completion reports name the changed local folder and document by absolute path, never shorten a list with "etc.", and give copyable tables and text as files.
- Delegation instructions state the scope, reading order, batch and polling rules, and checkpoint procedure.
- Use only the free token allowance, and do not assume paid plans or paid model usage.

## Facts

- The managed set is four local folders: Windows-MCP, rider-mcp-bridge, muse-local-setup-log, and Unreal-Notes.
- The PC local folders are the original, and GitHub can be stale until the user pushes.
- The backup template is `C:\Users\Muse\Desktop\Muse Work\muse-local-setup-log\GenDocs\memory.md`; without the muse-local-setup-log local folder, open https://github.com/ChewyTofu/muse-local-setup-log/blob/main/GenDocs/memory.md.
- When a rule changes, edit `~/MEMORY.md` in the Muse home folder and reflect the same change in the code block in muse-local-setup-log/GenDocs/memory.md.
- When a context-compaction summary and `~/MEMORY.md` in the Muse home folder differ, `~/MEMORY.md` wins, and `~/MEMORY.md` is never rewritten from a context-compaction summary.

## Commitments

- (One line per open commitment; delete when done.)
```

## Inclusion criteria

`~/MEMORY.md` in the Muse home folder loads into every conversation, so every item repeats its token cost.
An item goes into `~/MEMORY.md` in the Muse home folder only when at least one of the following criteria holds.

- A rule that must hold even before the local folder documents are read
- A rule whose violation causes damage that is hard to undo
- A value such as numbers or an address that cannot be known before opening a link and is used in every task
- A user preference that sits in no document and cannot be guessed

Rules needed only for a specific task, and already present in a document read before that task, stay out.
But `~/MEMORY.md` in the Muse home folder loads first in every conversation, so a rule that must hold from the first tool call, before any document is read, stays in `~/MEMORY.md` in the Muse home folder even when muse-local-setup-log/GenDocs/work-rules.md also states it.
For example, the rule against loading long content onto a command line stays, because even the document-reading call itself can break it.
For example, Korean-original with English synchronization and explicit add in document commits live in the Common documentation rules section and the Git section of muse-local-setup-log/AGENTS.md, screen-capture and screen-manipulation-tool judgment lives in muse-local-setup-log/GenDocs/work-rules.md, and Rider Problems window interpretation lives in muse-local-setup-log/GenDocs/troubleshooting/rider-troubleshooting.md.
Per-task links are reached through the Purpose and reading order section of muse-local-setup-log/AGENTS.md alone, so only the muse-local-setup-log/AGENTS.md address stays in `~/MEMORY.md` in the Muse home folder instead of a copied link table.

## Context compaction

Long conversations turn into a summary, and a summary can shrink or alter a rule's numbers and conditions.

- Never judge a rule from the summary alone.
- When a context-compaction summary and `~/MEMORY.md` in the Muse home folder differ, `~/MEMORY.md` wins.
- If `~/MEMORY.md` in the Muse home folder itself is damaged, compare `~/MEMORY.md` with the code block in muse-local-setup-log/GenDocs/memory.md, restore `~/MEMORY.md`, and report the difference.
- Each rule is one sentence.
  Splitting a condition onto the next line lets compaction drop the condition alone.
- Keeping it short is itself a safeguard.

## Writing rules

- Put only rules and facts that fit in one sentence.
- Separate dated state from current rules, and do not leave stale state looking current.
- When a rule changes, delete the old sentence and replace it with the new one.
- Do not put one-off work history or current-work state here.
  One-off work history and current-work state belong in `checkpoint.md` as defined in the Work-continuity checkpoint section of muse-local-setup-log/GenDocs/work-rules.md.
- Do not write unverified guesses as facts.
- When the same content sits in two places, keep one original and delete or link the rest.
- If a new item fails the criteria in the Inclusion criteria section of muse-local-setup-log/GenDocs/memory.md, put the new item in a document in the local folder being worked on instead of `~/MEMORY.md` in the Muse home folder.

## Work-continuity record

The original for checkpoint location, format, when to read, when to update, and when to delete is the [Work-continuity checkpoint section of muse-local-setup-log/GenDocs/work-rules.md](work-rules.md#work-continuity-checkpoint).
The checkpoint procedure is not copied into muse-local-setup-log/GenDocs/memory.md.
The code block for `~/MEMORY.md` in the Muse home folder does carry the table of absolute checkpoint file paths.
The checkpoint file must be findable even before the documents are read.
