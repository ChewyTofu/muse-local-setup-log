# MEMORY.md template

[한국어](memory.ko.md)

> This project was built 100% by AI.

> Audience: this document is for agents.

This document is where an agent whose memory was reset finishes preparing to work.
Copy only the code block below into `MEMORY.md` in the Muse home as-is.
Do not copy this whole document.
Personality and tone belong to the [SOUL.md template](soul.md).
Procedure and judgment originals live in documents inside the PC local folder `C:\Users\Muse\Desktop\Muse Work\muse-local-setup-log`; this place keeps only what must load into every conversation.

## Template to copy

```markdown
# MEMORY.md

The original is the `GenDocs\memory.md` document inside the PC local folder `C:\Users\Muse\Desktop\Muse Work\muse-local-setup-log`.
Here, repository means that local folder, not GitHub.
Without a local copy, open https://github.com/ChewyTofu/muse-local-setup-log/blob/main/GenDocs/memory.md.
This `MEMORY.md` in the home is a copy of that original document.
To change a rule, fix the original in that local folder and commit it in that folder first, then copy the changed content into this file again.
When a context-compaction summary and this file differ, the original file wins.
Never rewrite this file from a summary.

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

## What goes in and what stays out

`MEMORY.md` loads into every conversation automatically, so every item repeats its token cost every time.
An item goes in only when at least one of these holds.

- A rule that must hold even before the local folder documents are read
- A rule whose violation causes damage that is hard to undo
- A value such as numbers or an address that cannot be known before opening a link and is used in every task
- A user preference that sits in no document and cannot be guessed

Rules needed only for a specific task, and already present in a document read before that task, stay out.
For example, Korean-original with English synchronization and explicit add in document commits live in the common documentation rules and the Git section, capture and GUI judgment lives in the work rules, and Rider Problems interpretation lives in the troubleshooting document.
The reading-order rule alone reaches all of these, so they were removed from the template.
Per-task links are the same.
The setup-log AGENTS alone carries the reading order and links to topic documents, so only its entry address stays instead of a copied link table.

## When compaction damages it

Long conversations turn into a compaction summary.
A summary can shrink or alter a rule's numbers and conditions, so never judge a rule from the summary alone.
Damage is prevented and recovered as follows.

- The original is the template in this document, and `MEMORY.md` in the Muse home is a copy.
- The template header states where the original lives, so the recovery path survives even if the copy is damaged.
- To change a rule, fix the original document inside the PC local folder `C:\Users\Muse\Desktop\Muse Work\muse-local-setup-log` and commit it in that folder first, then copy the changed content into the home copy again.
  Here, repository means that local folder, not GitHub, and the commit records the document change in that folder; it does not commit the home `MEMORY.md` itself.
  Editing only the copy vanishes at the next copy and drifts from the original meanwhile.
- When a summary and the copy differ, re-read the original file and compare.
  On a difference, replace the copy wholesale from the original and report the difference.
- Each rule is one sentence.
  Splitting a condition onto the next line lets compaction drop the condition alone.
- Keeping the template short is itself a safeguard.
  Fewer items leave less room for a summary to drop or mix them.

## Writing rules

- Put only rules and facts that fit in one sentence.
- Separate dated state records from current rules.
  Do not leave stale state looking current.
- When a rule changes, delete the old sentence and replace it with the new one.
  Do not keep both.
- Do not put one-off work history or transient state here.
  The work-continuity record below carries that.
- Do not write unverified guesses as facts.
- When the same content sits in two places, keep one original and delete or link the rest.
- Before adding an item, check it against the inclusion criteria above.
  If it does not qualify, put it in a document inside the PC local folder `C:\Users\Muse\Desktop\Muse Work\muse-local-setup-log` instead.

## Work-continuity record

Long work state does not live in conversation only.
When a turn ends or context is compacted, a plan that was never written to a file can vanish.
So work state stays in a checkpoint file.

- Put it where the work belongs.
  Local-folder work goes in `checkpoint.md` at that folder's root, goal work in the goal's hidden-files folder, anything else in a workspace checkpoint file.
  Never git-add the checkpoint file.
- Use four items only.
  Current state (with update time), next step (including the user's part), unverified scope, and last commit.
- Write it before starting long work, and update it as each stage finishes.
- Delete it when the work is done.
  A finished work record makes the next agent read stale state as current.
- Do not put checkpoints in `MEMORY.md`.
  `MEMORY.md` is for lasting rules; a checkpoint is for the current work.
- An agent taking over compares the checkpoint with git state first.
  If they differ, actual files and git state are the evidence, and the difference is reported.
