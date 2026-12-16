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
`expect` is a condition that checks whether a step result matches what was expected.
A string must be contained in the result.
A field condition requires the named field value to match.
A mismatch is treated as that step failing.
By default, the bundle stops at the first failure.
When an overall time limit is needed, use `timeout_seconds` in Windows-MCP `Batch` or `timeoutSeconds` in Rider `batch_call`.

## Starting work

- Follow the reading order in [Purpose and reading order in the agent rules](../AGENTS.md#purpose-and-reading-order).
- Check `git status` for the user's uncommitted changes.
- Do not overwrite or revert the user's changes.
- When changing a running server or plugin, first confirm which account, instance, and project will be touched.
- Do not rewrite a live config wholesale.
- Change only the items being changed and preserve everything else as is.
- Check a backup and the diff before saving.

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
