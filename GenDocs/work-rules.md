# Work Rules

[한국어](work-rules.ko.md)

> This project was built 100% by AI.

This document is the top-level work rules for every repository.
Each repository follows these rules and may separately add its own repository-specific rules in its own `AGENTS`.
If its own rule conflicts with this document, this document wins.
The common git rules are the Git section of `AGENTS.md` in this same repository.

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
