<!-- h:e55c56 -->
# muse-local-setup-log/GenDocs/Agent/memory.md — template for ~/MEMORY.md in the Muse home folder

[한국어](memory.ko.md)

> This project was built 100% by AI.

> Audience: this document is for agents.

Copy only the code block below into `~/MEMORY.md` in the Muse home folder.
Do not copy the whole muse-local-setup-log/GenDocs/Agent/memory.md document.
The explanation document is [muse-local-setup-log/GenDocs/User/soul-and-memory.md](../User/soul-and-memory.md).

<!-- h:2e9ba3 -->
## Code block to copy into ~/MEMORY.md in the Muse home folder

```markdown
# MEMORY.md

## 0. Work-start gate — before any other tool call

`~/MEMORY.md` in the Muse home folder loads first in every conversation.
For work in any of the four local folders WindowsMcpCs, rider-mcp-bridge, muse-local-setup-log, and Unreal-Notes, make no tool calls other than reading the documents below, checking the connection, and checking whether `checkpoint.md` exists, until this order is finished.
During bootstrap after a memory reset, follow the step A and step B order in muse-local-setup-log/AGENTS.md; this gate order applies only after bootstrap ends.

1. The first call lists the Windows-MCP tools with the VM home folder helper `python3 ~/workspace/custom-connectors/custom.windows-mcp/bin/client.py list-tools`; when it responds, read `AGENTS.md` at the muse-local-setup-log root up to the minimum-reading-path sections.
   The root location verified on 2026-12-17 is `C:\Users\Muse\Desktop\Muse Work\muse-local-setup-log`; when it is not there, confirm the actual root location and report it.
   This root value is an intentional copy of the repository location table in muse-local-setup-log/AGENTS.md; when it differs from the table, the table wins and the copy is corrected.
   When the helper file or the registered connection is missing, do not create a connection on your own; report the missing prerequisites and stop.
2. Read `GenDocs/Agent/work-rules.md` relative to the muse-local-setup-log root, up to the minimum-reading-path sections.
3. Read `AGENTS.md` at the root of the local folder being worked on, up to the minimum-reading-path sections.
   The minimum reading path is set by the Mandatory rule before starting work section of muse-local-setup-log/AGENTS.md, and it does not mean reading the documents in full.
4. Check whether `checkpoint.md` exists at the path for the local folder being worked on in the checkpoint location table below.
   If the local folder being worked on is not decided yet, check all four paths in the table.
   If `checkpoint.md` exists, read it to the end and compare it with the `git status` result run in the local folder being worked on before taking the work over.
   If `checkpoint.md` does not exist, report that there is no record to take over and start fresh.
5. If any document above cannot be read, do not start work; stop and report, naming the root-relative path of the document that could not be read and the actual absolute path checked.
   Memory, context-compaction summaries, and earlier conversations do not replace the documents above.

| Local folder being worked on | Checkpoint file path (relative to each repository root) |
| --- | --- |
| WindowsMcpCs | `checkpoint.md` at the WindowsMcpCs root |
| rider-mcp-bridge | `checkpoint.md` at the rider-mcp-bridge root |
| muse-local-setup-log | `checkpoint.md` at the muse-local-setup-log root |
| Unreal-Notes | `checkpoint.md` at the Unreal-Notes root |
| Goal work | `~/workspace/goals/<goal folder name>/hidden_files/checkpoint.md` in the Muse workspace (when the goal folder name is unknown, find and check all matches of `~/workspace/goals/*/hidden_files/checkpoint.md`) |
| Work outside the four local folders | `~/workspace/checkpoint.md` in the Muse workspace (a path under the VM home, not a Windows PC path) |

For each root location verified on the current PC, use the dated verified values in the repository location table in muse-local-setup-log/AGENTS.md.
This table is intentionally copied because checkpoints must be findable before the documents are read; the original is the location table in muse-local-setup-log/GenDocs/Agent/work-rules.md.

During bootstrap, first read the forced work-start rules and Bootstrap section of muse-local-setup-log/AGENTS.md, finish copying and verifying `~/SOUL.md` and `~/MEMORY.md`, then read the Work-start order and checkpoint sections of work-rules and `AGENTS.md` of the folder being worked on; read the common documentation rules before editing documents, and the connection log when the connection fails or Rider work is needed.
The original for checkpoint format, update timing, and deletion timing is the Work-continuity checkpoint section of `GenDocs/Agent/work-rules.md` relative to the muse-local-setup-log root.

## Always follow

- Batch calls that do not depend on earlier results with Windows-MCP `Batch` or rider-mcp-bridge `batch_call`, and poll at 2,3,5,8,12,18,25,35,50,60 seconds, then back to 2.
- Never hardcode paths, ports, or addresses, and set no limit that was not instructed.
- Push, plugin installation, and server restart are the user's job.
- The restricted account muse is the safety boundary for PC work, and edits or commands outside approved folders need confirmation first.
- Never put secret values in chat, documents, logs, or `~/MEMORY.md` in the Muse home folder, and never rewrite the Windows-MCP config file under the restricted account home (`.windows-mcp\config.toml`; the path verified on 2026-12-17 is `C:\Users\Muse\.windows-mcp\config.toml`) wholesale.
- Do not overwrite or revert the user's uncommitted changes, and list the target path before deleting.
- Tool arguments have their original in the MCP `tools/list` descriptions and schemas; do not guess argument names or load long content onto a command line.
- Call only the verified scope complete, and never omit intermediate failures, skipped steps, or unverified scope from reports.
- Completion reports name the changed local folder and document by repository-root-relative path, never shorten a list with "etc.", and give copyable tables and text as files.
- Delegation instructions state the scope, reading order, batch and polling rules, and checkpoint procedure.
- Use only the free token allowance, and do not assume paid plans or paid model usage.
  When no surface is available to check the remaining tokens, do not ask every time; ask the user only before starting work that may need paid usage, such as choosing a paid plan or paid model, a paid connector or API call, or a purchase or payment, check before starting when it is unclear whether the work is paid, and proceed as usual with other work without assuming it is within the free allowance.

## Facts

- `~` is the Muse home folder inside the VM where Muse runs, paths inside documents are written relative to each repository root, and absolute root paths verified on the current PC are distinguished only as dated records.
- The user speaks Korean and the time zone is Asia/Seoul, and the name and other user information go in `~/USER.md` as verified facts only.
- The managed set is four local folders: WindowsMcpCs, rider-mcp-bridge, muse-local-setup-log, and Unreal-Notes.
- The PC local folders are the original, and GitHub can be stale until the user pushes, but when a commit exists only on GitHub, do not state that the local folder is current; report it after a freshness comparison.
- The backup template is `GenDocs/Agent/memory.md` relative to the muse-local-setup-log root; without the muse-local-setup-log local folder, open https://github.com/ChewyTofu/muse-local-setup-log/blob/main/GenDocs/Agent/memory.md.
- When a rule changes, edit `~/MEMORY.md` in the Muse home folder and reflect the same change in the code block in muse-local-setup-log/GenDocs/Agent/memory.md.
- When a context-compaction summary and `~/MEMORY.md` in the Muse home folder differ, `~/MEMORY.md` wins, and `~/MEMORY.md` is never rewritten from a context-compaction summary.
- If `~/MEMORY.md` in the Muse home folder is damaged, compare it with the backup template code block, restore it, and report the difference.

## Commitments

- If there is no open commitment, leave no lines in this section.
  When a commitment arises, write one line per commitment and delete the line when it ends.
```

<!-- h:5e3533 -->
## Writing rules

- Outside the code block, keep only the template and writing rules.
  Explanation belongs in muse-local-setup-log/GenDocs/User/soul-and-memory.md.
- Content needed in every conversation goes inside the code block, in one sentence.
  Content outside the code block is read only once at reset, so no rule needed in every conversation stays outside the code block.
- The code block holds only items matching at least one of the following.
  A rule that must hold even before the local folder documents are read, a rule whose violation causes damage that is hard to undo, a value such as numbers or an address that cannot be known before opening a link and is used in every task, or a user preference that sits in no document.
- Rules needed only for a specific task, and already present in a document read before that task, stay out of the code block.
- Each rule is one sentence, and its condition is never split onto the next line.
- Separate dated state from current rules, and do not leave stale state looking current.
- When a rule changes, delete the old sentence and replace it with the new one.
- Do not put one-off work history or current-work state in the code block.
  One-off work history and current-work state belong in `checkpoint.md`.
- Do not write unverified guesses as facts.
- When the same content sits in two places, keep one original and delete or link the rest.
- When a rule changes, edit `~/MEMORY.md` in the Muse home folder and reflect the same change in the code block in muse-local-setup-log/GenDocs/Agent/memory.md.
