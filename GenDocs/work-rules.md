# Work Rules

[한국어](work-rules.ko.md)

> This project was built 100% by AI.

> Audience: this document is for agents.

This document is for agents.
It is not a user-facing introduction, and its README link is only a document-list link.
This document is the top-level work rules for every repository.
Follow [Rule authority hierarchy in the agent rules](../AGENTS.md#rule-authority-hierarchy) for authority and conflict precedence.

## Polling for status

When there is no direct completion signal and a file or build status must be checked repeatedly, do not start with a long wait.
Increase the interval between checks in this order: 2, 3, 5, 8, 12, 18, 25, 35, 50, and 60 seconds.
After 60 seconds, repeat the same sequence again from 2 seconds.

This avoids making a job that finishes in a few seconds look slow, while reducing the number of checks for a long-running job.

## Batched calls

If the next call can be decided without seeing the previous call's result, do not call them one by one.
Bundle them into one call, such as Windows-MCP `Batch`, Rider `batch_call`, or a multi-file transfer.

Split calls only when an earlier result changes what to do next.
For example, if a lookup result decides what to edit, do not put the lookup and the edit in the same bundle.

Windows-MCP `Batch` and Rider `batch_call` are independent batched calls.
Tools from one cannot be placed inside the other's bundle.
Multi-file transfer is also a separate transfer method.
Decide explicitly before the call whether to continue past a failure and whether an overall time limit is needed.
Do not copy detailed usage such as step-result checks, stopping behavior, or limit arguments into documents, per [Common documentation rules](../AGENTS.md#common-documentation-rules).

## Starting work

- Follow the reading order in [Purpose and reading order in the agent rules](../AGENTS.md#purpose-and-reading-order).
- Check `git status` for the user's uncommitted changes.
- Do not overwrite or revert the user's changes.
- When changing a running server or plugin, first confirm which account, instance, and project will be touched.
- Do not rewrite a live config wholesale.
- Change only the items being changed and preserve everything else as is.
- Check a backup and the diff before saving.

## Choosing tools and judging efficiency

Choose a tool by token saving, speed, and performance together.
Token saving means reducing how much is read in and how long the returned result is.
Speed means reducing the number of calls and the waiting time.
Performance means finding the needed evidence accurately without missing it.
When the three conflict, do not save tokens by breaking performance.
For example, widen the read range when a ranged read does not give enough context.
Conversely, do not do a full read or a capture that contributes nothing to accuracy.
Before calling, decide whether the target is inside an open project or outside it, whether text can settle the question, whether the whole thing is needed, and whether the call depends on an earlier result.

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

### Outside the project and the running environment

Files outside the project, git status and commits, process and server state, captures, and multi-file transfer default to Windows-MCP.
Judge git and process state from text lookups, and do not substitute a screen capture.
When several files move at once, use the multi-file transfer instead of calling once per file, and verify integrity with a hash after the transfer.
If Windows-MCP is not connected, do only what Rider can do and report the rest as a connection problem.
Do not quietly shrink the checked scope because of a connection failure, and do not widen the scope through another tool as a workaround.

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

### When the judgment is unclear

When unclear, check first with a small range or a cheap call, and widen only when that is not enough.
But when the check call itself costs more, such as with a small file or when the whole is already known to be needed, read the needed range directly.
When switching from the default tool to another, leave in the report why the original tool did not work and how the verified scope changed after the switch.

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
