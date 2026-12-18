<!-- h:73c22e -->
# Work Rules

[한국어](work-rules.ko.md)

> This project was built 100% by AI.

> Audience: this document is for agents.

muse-local-setup-log/GenDocs/Agent/work-rules.md is the original for the top-level execution, verification, and reporting rules for the four local folders WindowsMcpCs, rider-mcp-bridge, muse-local-setup-log, and Unreal-Notes.
Follow the [Rule authority hierarchy section of muse-local-setup-log/AGENTS.md](../../AGENTS.md#rule-authority-hierarchy) for authority and conflict precedence.
The first gate that enforces reading is the Work-start gate section of `~/MEMORY.md` in the Muse home folder, and muse-local-setup-log/GenDocs/Agent/work-rules.md is the execution rules read next.

<!-- h:8447b8 -->
## Work-start order

1. Read muse-local-setup-log/AGENTS.md, muse-local-setup-log/GenDocs/Agent/work-rules.md, and `AGENTS.md` at the root of the local folder being worked on, up to the minimum-reading-path sections, following the Work-start gate section of `~/MEMORY.md` in the Muse home folder.
   The minimum reading path is set by the Mandatory rule before starting work section of muse-local-setup-log/AGENTS.md, and it does not mean reading all three documents in full.
   The extra range read during bootstrap follows that definition as well.
   If `~/MEMORY.md` in the Muse home folder has no Work-start gate section, insert the gate section first and report that, following the Mandatory rule before starting work section of muse-local-setup-log/AGENTS.md.
2. Check whether `checkpoint.md` exists in the local folder being worked on.
   If it exists, read and compare it following the Work-continuity checkpoint section of muse-local-setup-log/GenDocs/Agent/work-rules.md.
3. Run `git status` in the local folder being worked on and check for the user's uncommitted changes.
   Do not overwrite or revert the user's uncommitted changes.
4. When changing a running server or plugin, first confirm which Windows account, which Rider instance, and which project will be touched.
5. Do not rewrite a live config file wholesale.
   Change only the items being changed, preserve everything else as is, and check a backup and the diff before saving.

<!-- h:ab8982 -->
## Work-continuity checkpoint

Do not keep long-running work state only in the conversation.
When a turn ends or the context is compacted, a plan that was not written to a file can disappear.
The checkpoint file name is fixed as `checkpoint.md` for every kind of work.

<!-- h:5af263 -->
### Location

| Work | Checkpoint file path (relative to each repository root) |
| --- | --- |
| WindowsMcpCs local folder work | `checkpoint.md` at the WindowsMcpCs root |
| rider-mcp-bridge local folder work | `checkpoint.md` at the rider-mcp-bridge root |
| muse-local-setup-log local folder work | `checkpoint.md` at the muse-local-setup-log root |
| Unreal-Notes local folder work | `checkpoint.md` at the Unreal-Notes root |
| Goal work | `~/workspace/goals/<goal folder name>/hidden_files/checkpoint.md` in the Muse workspace (when the goal folder name is unknown, find and check all matches of `~/workspace/goals/*/hidden_files/checkpoint.md`) |
| Work outside the four local folders | `~/workspace/checkpoint.md` in the Muse workspace (a path under the VM home, not a Windows PC path) |

For the absolute root paths verified on the current PC, use the dated verified values in the repository location table in muse-local-setup-log/AGENTS.md.
This table lists relative paths only, so it is not the source for absolute root paths; that repository location table is the source.
This table is intentionally copied into the gate in muse-local-setup-log/GenDocs/Agent/memory.md as well.
That is because checkpoints must be findable before the documents are read; when copies disagree, treat this table as the original and fix the copies.

- Never add `checkpoint.md` to git and never commit `checkpoint.md`.
  Put `checkpoint.md` in the `.gitignore` of the four local folders so it is not added by mistake.
  Replace the angle-bracket parts in the format below, such as `<task name>` and `<YYYY-MM-DD HH:MM KST>`, with the actual values, and do not leave the angle brackets in place.
- Never create a checkpoint under a different name.
  A different name means the next agent cannot find the checkpoint.

<!-- h:9ce964 -->
### Format

Use the headings and order below as-is.
Write `none` instead of leaving an item empty.

```markdown
# checkpoint.md — <work name>

- Updated at: <YYYY-MM-DD HH:MM KST>
- Work folder: <work folder root-relative name and verified actual absolute path>
- Last commit: <commit hash or none>

## Current state

- <finished steps and the point reached now>

## Next steps

- <what to run next, in order>

## Unverified scope

- <what was not verified and why>

## User's job

- <push, installation, restart, or other work the user must do, or none>
```

<!-- h:a23a9e -->
### When to read

- When starting work, first check whether `checkpoint.md` exists in the local folder being worked on.
  If the local folder being worked on is not decided yet, check all four root-relative paths in the location table.
- If `checkpoint.md` exists, read it to the end and compare it with the `git status` result run in the local folder being worked on and with the actual file state.
  If `checkpoint.md` and the actual state differ, take the actual files and the `git status` result as the evidence, report the difference, and then correct `checkpoint.md` to the actual state.
- If `checkpoint.md` does not exist, report that there is no record to take over, and create `checkpoint.md` before starting long work.
- When delegating work to another agent, state the repository-root-relative path and the verified absolute path of the checkpoint file in the instruction.
  The delegated agent reads `checkpoint.md` at that path when starting work and updates `checkpoint.md` whenever a step finishes.

<!-- h:5f9c30 -->
### When to update

- Create `checkpoint.md` before starting long work.
- Whenever a step finishes or the direction changes, update the current state, next steps, unverified scope, user's job, updated-at time, and last commit.
- Update `checkpoint.md` one last time before ending a turn and before handing work to another agent.
- Do not put checkpoint content into `~/MEMORY.md` in the Muse home folder.
  `~/MEMORY.md` in the Muse home folder is the place for long-lived rules, and `checkpoint.md` is the place for the work in progress.

<!-- h:9740c3 -->
### When to delete

- Delete `checkpoint.md` after the work is finished and the completion report is done.
- Leaving a finished `checkpoint.md` behind makes the next agent read stale state as current state.
- Do not delete `checkpoint.md` while the work is unfinished.
  In the `checkpoint.md` of stopped work, write the reason for stopping and the condition for resuming under Current state.

<!-- h:bc4c30 -->
## Batched calls

If the next call can be decided without seeing the previous call's result, do not call them one by one.
Bundle them into one call, such as Windows-MCP `Batch`, Rider `batch_call`, or a multi-file transfer.

Split calls only when an earlier result changes what to do next.
For example, if a lookup result decides what to edit, do not put the lookup and the edit in the same bundle.

Windows-MCP `Batch` and Rider `batch_call` are independent batched calls.
Tools from one cannot be placed inside the other's bundle.
Multi-file transfer is also a separate transfer method.
Decide explicitly before the call whether to continue past a failure and whether an overall time limit is needed.
Do not copy detailed usage such as step-result checks, stopping behavior, or limit arguments into documents, per [Common documentation rules](../../AGENTS.md#common-documentation-rules).


<!-- h:93010a -->
## Polling for status

When there is no direct completion signal and status must be checked repeatedly, increase the interval between checks in this order: 2, 3, 5, 8, 12, 18, 25, 35, 50, and 60 seconds.
After 60 seconds, repeat the same sequence again from 2 seconds.
Starting with a long wait makes a job that finishes in a few seconds look slow.

<!-- h:a93964 -->
## Choosing tools and judging efficiency

Choose a tool by token saving, speed, and performance together.
Token saving means reducing how much is read in and how long the returned result is.
Speed means reducing the number of calls and the waiting time.
Performance means finding the needed evidence accurately without missing it.
When the three conflict, do not save tokens by breaking performance.
For example, widen the read range when a ranged read does not give enough context.
Conversely, do not do a full read or a capture that contributes nothing to accuracy.
Before calling, decide whether the target is inside an open project or outside it, whether text can settle the question, whether the whole thing is needed, and whether the call depends on an earlier result.

<!-- h:0be49c -->
### Code and documents inside a project

For code and documents inside an open Rider project, the default is to find the location with Rider search, read only the needed range, edit in place, and check with Problems.
Inside a project, using what Rider has already indexed beats fetching whole files on both tokens and speed.
After an edit, check the changed file and its affected scope first, and widen the check only when the affected scope cannot be determined.
Do not conclude there is no problem just because the Problems result is empty.
If it cannot be confirmed that the target was actually checked, report that scope as unverified.

Switch to checking the file directly with Windows-MCP in these cases.

- Rider is not connected, or the target project is not open.
- Indexing has not finished, or search returns nothing while the file seems likely to exist.
- The file can fall outside Rider search, such as a generated file, a document registered only as a solution item, or a file matched by ignore rules.
- Text search cannot settle the question, such as a binary file or an encoding problem.

Before switching, first confirm that the miss is not caused by picking the wrong account, instance, or project.
When search does not find it, check whether the search term and scope are right and whether the file is outside the project, then move to a direct check.
Even in a direct check, narrow down the file and range instead of fetching everything.

<!-- h:6bacf3 -->
### Outside the project and the running environment

Files outside the project, git status and commits, process and server state, captures, and multi-file transfer default to Windows-MCP.
Judge git and process state from text lookups, and do not substitute a screen capture.
When several files move at once, use the multi-file transfer instead of calling once per file, and verify integrity with a hash after the transfer.
If Windows-MCP is not connected, do only what Rider can do and report the rest as a connection problem.
Do not quietly shrink the checked scope because of a connection failure, and do not widen the scope through another tool as a workaround.

<!-- h:fb06e8 -->
### When to keep a Terminal session open

In effect, once the server starts, the agent starts a Windows-MCP `Terminal` session and begins work there.
This is the default behavior, so the user does not have to say it each time.
When running the first PC command after the server has newly started, check `list` for an already open session and open one if there is none.
A session keeps the current folder and environment variables, so folder changes and environment setup are not repeated for every command.
Open a session by default in these cases as well.

- Commands continue in the same local folder, such as `git status`, edits, tests, `git diff`, and a commit
- Output from a long-running command, such as a build or a test run, must be read while it runs
- An interactive program or a command that needs input is involved
- State must persist between commands, such as environment variables, an activated virtual environment, or the current folder
- A failed command may be fixed and rerun in the same folder and environment

Name the session after the work, and before opening a new one, check `list` for an existing session for the same work and reuse it.
Do not close a session unless there is a reason to close it; reuse it instead.
Do not close it merely because the work ended.
Close it only when the session is broken, a different folder or environment is needed, or the user says to close it.

Once a session is confirmed open, later work reuses that session.
That saves the cost of connecting and preparing again, and the current folder (cwd) and environment stay as they are.
Open a new session for the same work only when no session is open, the session has closed, or a different folder or environment is needed.

Use a one-shot Windows-MCP `PowerShell` call in these cases.

- One command finishes the job and no folder or environment state needs to persist
- Independent lookup commands are bundled into one `Batch` call
- PowerShell syntax itself is required

If one-shot calls keep repeating the same folder change and the same environment setup, switch to a `Terminal` session at that point.
Even if one command finished the job, leave the session open and reuse it for later work.

When a problem occurs in a session, do not look for the cause only inside the session.
Run the same command or a status check through the original one-shot `PowerShell` call, and separate whether the problem comes from the session state or from the command itself.

A session is a pipe shell, opened with a visible mirror window by default.
A mirror window is only a display, not the session itself, and the user cannot type into it.
Whether a window is visible and whether a session is open are checked separately.
Open without a window only when the user says so.
The interactive mode that shared a real console was removed, so do not use it.
If the server needs a restart, tell the user; the user restarts it.

Run commands with `run` and receive the completed result in one call.
Do not call `result` directly in the normal flow.
`result` is only for client-internal recovery and segment renewal.
If a lost connection drops a `run` response, do not re-run the command; recover it with `result` using the command ID chosen before the run.
Run one client, execute only independent requests in parallel inside it, and keep result order as submission order.
When subagents work in parallel, assign sessions separately per agent.
Close a subagent session when its work ends, leaving only the main session.

<!-- h:7bf661 -->
### How much to read

The default order is to narrow the location by search, then read only the needed range.
Read a whole file only in these cases.

- The file is small enough that reading it whole differs nothing from a ranged read.
- The file is being replaced or rewritten as a whole.
- The Korean original and the English version are being compared for synchronization.
- The judgment needs the whole, such as document structure, duplication, or conflicts.
- Repeated ranged reads still do not give enough context.

Do not download a whole large file or rewrite it whole to fix one place in it.
Pin down the location, edit only that part, and re-check only the edited part and its surroundings.
Verification that must mechanically check the whole, such as links and anchors, table alignment, duplication, encoding, and line endings, is an exception.
Even then, do not load the whole into context; receive only the problem locations and a summary of the check result.
Reuse what was already read instead of reading it again, and re-check only what changed.
Re-check anyway when another agent or the user may have edited it in between, or when post-edit verification is needed.
Reduce result size by narrowing the read range.
Do not impose a size limit the caller did not decide on for a stated reason and truncate the result.

<!-- h:3028af -->
### Bundling and captures

Whether to bundle or split follows the Batched calls section above and is not decided again here.
At the tool-choosing stage, order the work so calls unrelated to earlier results can be gathered and bundled at once.
Capture only when text cannot settle the question.
Layout breakage, overlapping elements, color and rendering, and the actual screen state are cases that must be seen.
Check file contents, logs, git status, process state, and setting values as text, and do not capture them.
Capture is allowed when the text lookup and the actual screen are suspected to differ.
It is also allowed when the text lookup is empty and only the screen can confirm it.
The same applies when the user asks for a screen check or when visual verification is needed after an edit.
When capturing, narrowing to the target window and area is the default.
Capture widely only when the window cannot be identified, and narrow down and re-check once it is identified.

<!-- h:77c37b -->
### When the judgment is unclear

When unclear, check first with a small range or a cheap call, and widen only when that is not enough.
But when the check call itself costs more, such as with a small file or when the whole is already known to be needed, read the needed range directly.
When switching from the default tool to another, leave in the report why the original tool did not work and how the verified scope changed after the switch.

<!-- h:0d1767 -->
## Verification and reporting

- Lead a completion report with the status and conclusion in plain language.
- When using a number, state its source and the scope that was checked.
- Separate the verified scope from the unverified scope.
- A successful build, installation, server restart, and successful live call are different checks.
- If only a build was done, do not claim that it works live.
- If installation or restart is the user's part, state that as remaining work.
- Do not omit deferred items from a completion report; list them as remaining.
- State failed tools and steps, a summary of the error, skipped steps, and workarounds in the completion report.
- Separate the scope that could not be verified because of a failure from the verified scope.
- Do not report a failed step as if it succeeded.
- If a document differs from reality, verify from actual evidence, then fix the document.
- Do not write unverified content into documents as a guess.

<!-- h:3650f4 -->
## Open-decision management

Items the user has not decided yet go in the open-decisions section of that local folder's root `AGENTS.md`.
Each open item states what is to be decided, the current state, and what not to do before the decision.
When a decision is made, remove the open item in the same task and record the decision in its proper place in the relevant rule or document.
After recording a decision, search the documents to confirm no open-decision wording about it remains.
When no open items remain, remove the open-decisions section itself.
Do not report an undecided item as done, and list remaining open items in the completion report.
