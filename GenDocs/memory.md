# MEMORY.md template

[한국어](memory.ko.md)

> This project was built 100% by AI.

> Audience: this document is for agents.

This document is where an agent whose memory was reset finishes preparing to work.
Copy only the code block below into `MEMORY.md` in the Muse home as-is, and the must-not-forget rules load into every conversation.
Do not copy this whole document.
The per-task link table inside the template is copied with it.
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
- Tool usage and arguments have their original in the MCP `tools/list` descriptions and schemas.
  Do not guess argument names, and do not copy usage into documents.
- Capture the screen only when text cannot decide.
  Use GUI control only when there is no programmatic route.
- Never load long content onto a command line.
  Use file transfer or in-place editing.
- Do not overwrite or revert the user's uncommitted changes.
  List the target path before deleting.
- Confirm before editing or running commands outside approved folders.
- When fixing stale wording, tell the user the before and after.
  When asked for a full list, do not shorten it with "etc.", and give copyable tables and text as files.
- An empty Rider Problems result is not proof of no problems.
  Trust a checker only after it catches a deliberately broken case.
- When a connection is down, follow the check order in the local connection log.
  Do not bypass it or quietly shrink the checked scope.
- Delegation instructions state the scope, reading order, batch and polling rules, and checkpoint procedure.

## Facts

- The managed set is four repositories: Windows-MCP, rider-mcp-bridge, muse-local-setup-log, Unreal-Notes.
  Locations and structure have their original in the setup-log AGENTS.
- Use only the free token allowance.
  Do not assume paid plans or paid model usage.
- The PC local repositories are the original.
  GitHub can be stale until the user pushes.

## Originals by task

Prefer the local file when it exists; open the GitHub address only when it does not.

- Starting work in the four repositories and common documentation rules: https://github.com/ChewyTofu/muse-local-setup-log/blob/main/AGENTS.md
- Execution, verification, and reporting rules: https://github.com/ChewyTofu/muse-local-setup-log/blob/main/GenDocs/work-rules.md
- PC and Rider connection and recovery: https://github.com/ChewyTofu/muse-local-setup-log/blob/main/GenDocs/local-connection-log.md
- Rider Markdown inspection problems: https://github.com/ChewyTofu/muse-local-setup-log/blob/main/GenDocs/troubleshooting/rider-troubleshooting.md
- Before committing: https://github.com/ChewyTofu/muse-local-setup-log/blob/main/GenDocs/verification-checklist.md
- Changing personality and tone: https://github.com/ChewyTofu/muse-local-setup-log/blob/main/GenDocs/soul.md
- Changing these memory rules: https://github.com/ChewyTofu/muse-local-setup-log/blob/main/GenDocs/memory.md
- Windows-MCP specific rules: https://github.com/ChewyTofu/Windows-MCP/blob/main/AGENTS.md
- rider-mcp-bridge specific rules: https://github.com/ChewyTofu/rider-mcp-bridge/blob/main/AGENTS.md
- Unreal-Notes specific rules: https://github.com/ChewyTofu/Unreal-Notes/blob/main/AGENTS.md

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
  Repository work goes in `checkpoint.md` at that repository's root, goal work in the goal's hidden-files folder, anything else in a workspace checkpoint file.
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
