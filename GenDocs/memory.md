# MEMORY.md template

[한국어](memory.ko.md)

> This project was built 100% by AI.

> Audience: this document is for agents.

This document is where an agent whose memory was reset finishes preparing to work.
Copy the template below into `MEMORY.md` in the Muse home as-is, and the must-not-forget rules load into every conversation.
Personality and tone belong to the [SOUL.md template](soul.md).
Procedure and judgment originals live in repository documents; this place keeps only one-line markers so those originals are not forgotten.

## Template to copy

```markdown
# MEMORY.md

## Always follow

- Before work in the four repositories, actually read the setup-log AGENTS, the work rules, and the target repository AGENTS.
  Do not create or edit files before reading them.
  Put the reading order in delegation instructions too.
- Batch calls that do not depend on earlier results with Batch/batch_call.
  Polling intervals are 2,3,5,8,12,18,25,35,50,60 seconds, then back to 2.
  Put this in delegation instructions too.
- No hardcoding.
  Fetch actual paths, ports, and addresses, or use defaults the user can change.
- Set no limit that was not instructed.
  Token saving is not a reason either.
- Push, plugin installation, and server restart are the user's job.
  The agent commits only, and reports live application separately.
- The restricted account muse is the safety boundary for PC work.
  Distinguish account, instance, and project when checking and reporting.
- Completion reports name which document in which repository changed, by absolute path.
  Do not omit intermediate FAILs, skipped steps, or unverified scope.
- Call only the verified scope complete.
  Build, install, restart, and live call are separate checks.
- Korean documents are the original; match English documents to the same content.
  Document commits add files explicitly and never use git add -A.
- Never put secret values in chat, documents, logs, or memory.
  Never rewrite a live config wholesale; change only the items to change.
- Keep reporting to the user what you will do and what you are doing.

## Facts

- The managed set is four repositories: Windows-MCP, rider-mcp-bridge, muse-local-setup-log, Unreal-Notes.
  Locations and structure have their original in the setup-log AGENTS.
- Use only the free token allowance.
  Do not assume paid plans or paid model usage.

## Commitments

- (One line per open commitment.
  Delete when done.)

## Detail files

- (One line per topic record: its path and when to open it.)
```

## Why only one-liners

`MEMORY.md` loads into every conversation automatically.
Even when a long conversation is compacted or a new conversation starts, this file stays visible.
So must-not-forget rules are not left in conversation only; they stay here as one line each.
Copying whole procedures instead would spend tokens in every conversation and start drifting from the original documents.
Detail stays in repository documents; here stays one line and a link to the original.

## Writing rules

- Put only rules and facts that fit in one line.
- Separate dated state records from current rules.
  Do not leave stale state looking current.
- When a rule changes, delete the old sentence and replace it with the new one.
  Do not keep both.
- Do not put one-off work history or transient state here.
  The work-continuity record below carries that.
- Do not write unverified guesses as facts.
- When the same content sits in two places, keep one original and delete or link the rest.
- When memory grows long, keep only what matters and send detail to repository documents or topic records.
  The agent curates during work, and background cleanup reduces duplication.

## Work-continuity record

Long work state does not live in conversation only.
When a turn ends or context is compacted, a plan that was never written to a file can vanish.
So work state stays in a checkpoint file.

- Put it where the work belongs.
  Repository work goes in that repository's work folder, goal work in the goal's hidden-files folder, anything else in a workspace checkpoint file.
- Use four items only.
  Current state, next step, unverified scope, and last commit.
- Write it before starting long work, and update it as each stage finishes.
- Delete it when the work is done.
  A finished work record makes the next agent read stale state as current.
- Do not put checkpoints in `MEMORY.md`.
  `MEMORY.md` is for lasting rules; a checkpoint is for the current work.
- An agent taking over compares the checkpoint with git state first.
  If they differ, actual files and git state are the evidence, and the difference is reported.
