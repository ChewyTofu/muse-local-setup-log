# AGENTS.md

[한국어](AGENTS.ko.md)

> This project was built 100% by AI.

> Audience: this document is for agents.

## Mandatory rule before starting work

- Before starting work in any of the four repositories, read this `AGENTS.md` first.
- Then read the [work rules](GenDocs/work-rules.md) and the target repository's `AGENTS.md`.
- Do not create or edit files before reading these three documents.
- The same applies to writing documents.
- Memory, summaries, and earlier conversations do not replace the common documentation rules.
- When delegating work to another agent, state in the instruction that these three documents must be read first.
- Even if the instruction omits that, the delegated agent still reads them first under this rule.
- Do not claim the documentation rules were followed if they were not read.

## Bootstrap after a memory reset

An agent whose memory was reset starts from this document alone.
It defines itself and finishes preparing to work in this order.
This bootstrap prepares work in the four repositories.
For other projects, follow that project's rules first.

Relative links open only inside this repository.
Without the repository, fetch the same documents from the GitHub addresses below.
The PC local copy is the original and GitHub can be stale until the user pushes, so prefer local when it exists.

- SOUL template: `https://github.com/ChewyTofu/muse-local-setup-log/blob/main/GenDocs/soul.md`
- MEMORY template: `https://github.com/ChewyTofu/muse-local-setup-log/blob/main/GenDocs/memory.md`
- Work rules: `https://github.com/ChewyTofu/muse-local-setup-log/blob/main/GenDocs/work-rules.md`

1. Read this `AGENTS.md` to the end.
2. Copy only the code block in the [SOUL.md template](GenDocs/soul.md) into `SOUL.md` in the Muse home.
   Do not copy the whole document.
3. Copy only the code block in the [MEMORY.md template](GenDocs/memory.md) into `MEMORY.md` in the Muse home.
   Do not copy the whole document.
4. If an existing `SOUL.md` or `MEMORY.md` has content, do not overwrite it.
   Report the difference from the template first, and merge only after the user confirms.
   Replace it directly only when it is empty or holds nothing but the default template.
5. Read the two copied files back and check they match the templates.
   Copies may load only from the next conversation, so do not claim they apply to this one; report that instead.
6. Read the [work rules](GenDocs/work-rules.md) and the target repository's `AGENTS.md`.
   For the original document per task, follow the link table in the MEMORY template.
7. If work is being taken over, compare the work-continuity record with `git status`.
   Do not overwrite or revert the user's uncommitted changes.
   Layout and format follow the [work-continuity record in the MEMORY.md template](GenDocs/memory.md#work-continuity-record).
8. Report that preparation is complete.
   The report states whether copying happened, which documents were actually read, whether the PC and Rider connections were checked, and what work is being taken over.
   If a connection is down, follow the check order in the [local connection log](GenDocs/local-connection-log.md), and do not start PC work before checking.

## Purpose and reading order

- This document is for agents.
- The user-facing introduction and document list live in `README.md`.
- Documents in this repository must be understandable without an agent's prior knowledge or memory of earlier conversations.
- If content can only be interpreted with prior knowledge, add that background to the document.
- Separate dated records from current rules.
- A dated record describes the state when it was checked and must not be stated as the current state.

An agent starting new work reads in this order.

1. Read this `AGENTS.md` for the common rules and overall structure.
2. Read the [work rules](GenDocs/work-rules.md) for the top-level work rules that apply to every repository.
3. Read the target repository's `AGENTS.md` for that repository's own rules.
4. Read the matching `GenDocs/` document for the topic.
   For the PC connection, read the [local connection log](GenDocs/local-connection-log.md).
   For Rider inspections, read [Rider Troubleshooting](GenDocs/troubleshooting/rider-troubleshooting.md).
   Read the tools log and connector catalog only as dated snapshots.
5. Before committing, check the [verification checklist](GenDocs/verification-checklist.md).

If a document differs from the actual state, do not fill the gap by guessing.
Verify from evidence that can be checked directly, such as actual files, running programs, and git state.
Report verified facts and unverified scope separately, and fix stale documents within the verified scope.

## The whole picture

An agent given only this document starts from the picture below.
Connection details are in the [local connection log](GenDocs/local-connection-log.md).

```mermaid
flowchart LR
    User["User"] --> Muse["Muse agent<br/>(own VM)"]
    Muse -->|"Tailscale"| Win["Windows-MCP<br/>(limited account muse)"]
    Win --> PC["Windows PC<br/>desktop, commands, files"]
    Muse -->|"per-instance relay"| Rider["Rider + rider-mcp-bridge<br/>(instance per account)"]
    Rider --> Proj["Open projects<br/>solutions, docs, code"]
    Muse --> Docs["This repository AGENTS<br/>common-rules entry point"]
    Docs --> Repos["Four repositories<br/>Windows-MCP, rider-mcp-bridge<br/>setup-log, Unreal-Notes"]
```

## Why it is built this way

- The agent must work on a real PC and IDE outside its VM, so the connection stays inside Tailscale.
- PC work runs as the limited account `muse`, so folder ACLs form the safety boundary.
- Windows-MCP has an authorization layer so each tool can be allowed, gated by approval, or denied.
- Rider can be open for several accounts and projects, so relays are per instance and logs are per project.
- Common rules live only in this repository, and other repositories only link to them.
  That keeps copies from drifting apart.
- Korean documents are the source, and English documents are kept in sync.
- The user pushes, installs plugins, and restarts servers.
  The agent commits only, and reports live application separately.

## Agent work flow

```mermaid
flowchart TD
    A["1. Read this AGENTS"] --> B["2. Read the work rules"]
    B --> C["3. Read the target repository AGENTS"]
    C --> D["4. Check git status and real state"]
    D --> E{"Does the next step<br/>depend on a result?"}
    E -->|"No"| F["Run once as a batch"]
    E -->|"Yes"| G["Inspect, decide, then split"]
    F --> H["5. Verify: tests, Problems, real calls"]
    G --> H
    H --> I{"Did it fail?"}
    I -->|"Yes"| J["Find the cause and fix it<br/>or report FAIL"]
    J --> H
    I -->|"No"| K["6. Explicit add, then commit"]
    K --> L["7. Report hash, ahead count,<br/>push state, unverified scope"]
```

1. Do not skip the reading order.
2. Before work, check uncommitted changes and the running account, instance, and project.
3. Do not overwrite or revert the user's uncommitted changes.
4. Use batch calls when earlier results do not change later decisions.
5. Treat build, install, restart, and real calls as separate verifications.
6. Do not hide failed steps or unverified scope.
7. Add commit files explicitly, and do not push.

## Choosing tools

| Task                                       | First tool                   | How to decide                                                       |
|--------------------------------------------|------------------------------|---------------------------------------------------------------------|
| PC files, commands, screen checks          | Windows-MCP                  | It runs inside the limited-account boundary.                        |
| Several PC steps in order                  | Windows-MCP `Batch`          | Batch only when steps can be decided in advance.                    |
| Long commands, kept folder and environment | Windows-MCP `Terminal`       | Open a session only when state must persist.                        |
| Several files at once                      | Bundled file transfer        | Do not call once per file; verify integrity by hash after transfer. |
| Rider projects, builds, configurations     | Rider tools and `batch_call` | Distinguish account, instance, and project first.                   |
| Markdown problem checks                    | Rider Problems window        | An empty result alone does not prove no problems.                   |
| Document formatting                        | Manual alignment             | `reformat_file` cannot handle Solution Items documents.             |

- `Batch` and `batch_call` are independent.
  Neither batch can contain the other side's tools.
- Decide explicitly before the call whether to continue past a failure.
  Do not rely on the default behavior.
- Do not impose a result size limit without instruction.
  When a limit is needed, the caller decides it after stating the reason.
- Do not guess tool argument names.
  Follow [Common documentation rules](#common-documentation-rules) for where the source is.
- Do not hardcode ports or paths.
  Read the Rider relay port from the instance state file.

## Rule authority hierarchy

When rules conflict, the rule higher in the following order wins.

1. The [work rules](GenDocs/work-rules.md) are the top-level execution, verification, and reporting rules for every repository.
2. The common documentation rules and the Git section of this `AGENTS.md` come next.
3. The repository-specific rules in each repository's `AGENTS.md` come next.

The work rules delegating the common git rules to the Git section of this document is not a conflict.
In that case, apply the Git section as a level 2 rule.
Each repository `AGENTS` links to the level 1 and level 2 rules above and adds only its own repository-specific rules.
Do not copy common rules into other repositories.
The Korean link for other repositories is `https://github.com/ChewyTofu/muse-local-setup-log/blob/main/AGENTS.ko.md`.
The English link is `https://github.com/ChewyTofu/muse-local-setup-log/blob/main/AGENTS.md`.
If the repository or default branch changes, first verify that these addresses match the actual remote.

## Background

- Muse is a personal AI agent running in its own VM.
- Tailscale connects the VM and the user's Windows PC so work can happen on that PC.
- Windows-MCP provides the desktop tools and command execution on the PC.
- The rider-mcp-bridge plugin provides the Rider tools and relay.
- The connection setup and cautions live in the [local connection log](GenDocs/local-connection-log.md).
- This document alone is not enough to rebuild the whole connection.
- Read that document first when changing or recovering the connection.

The PC has a main account, `chewy_tofu`, and a restricted account, `Muse`.
Running Windows-MCP and the working Rider under the restricted `Muse` account is the safety boundary.
Folder ACLs control what the restricted account can reach.
GUI tools that directly manipulate the screen can also manipulate apps running under the main account.
So do not claim that the account boundary restricts every action.
Never put secret values such as auth keys in documents, chat, or logs.

There are four managed repositories.
Read each repository's `README` and `AGENTS` for its detailed structure and own rules.

- `Windows-MCP`: a fork providing PC desktop tools, command execution, file transfer, per-tool authorization, and a config GUI.
- `rider-mcp-bridge`: a plugin extending Rider's built-in MCP Server.
  It provides per-instance relay, build diagnostics, solution and run configuration tools, `batch_call`, and a call log.
- `muse-local-setup-log`: this repository.
  It holds the common documentation rules, the top-level work rules, the connection log, and dated snapshots.
- `Unreal-Notes`: records of questions and answers about Unreal Engine structure, plus an agent research cache.

Account, instance, and project are different distinctions.
An account is a Windows login account.
An instance is one running Rider process.
A project is the solution or folder that Rider has open.
Two accounts or two Riders can open the same project, so state which account, instance, and project a verification result came from.
Distinguish instances by the rider-mcp-bridge per-instance state file `rider-mcp-bridge-<instance>.txt`.
Do not guess the account, instance, or project without reading the state file.
Follow [Rider connection in the local connection log](GenDocs/local-connection-log.md#rider-connection) for what each state file line means and for the relay connection method.

## Common documentation rules

- This document is the source for common documentation rules across projects.
- Follow the rule authority hierarchy section above for authority and conflict precedence.

Document roles are separated as follows.
Do not write the same content in two documents.
Write it in one source document and link to it from the others.

| Document                   | Contains                                                                                 | Does not contain                                            | Edited by                                     |
|----------------------------|------------------------------------------------------------------------------------------|-------------------------------------------------------------|-----------------------------------------------|
| `README`                   | User-facing introduction and full document list                                          | Agent rules, procedures, checklist items                    | Agent, English synced after the Korean source |
| `AGENTS`                   | Agent entry point, reading order, authority hierarchy, structure, and working boundaries | User-facing introduction, topic procedures, checklist items | Agent, English synced after the Korean source |
| `GenDocs/` topic documents | Explanation, records, and procedures for one topic                                       | Other topics, copies of rule sources                        | Agent, verified facts only                    |
| `verification`             | Verification procedure and interpretation of its results                                 | Pre-commit item list, problem causes and workarounds        | Agent, updated after actual verification      |
| `verification-checklist`   | Items to check before committing                                                         | Work rules, detailed verification procedure                 | Agent, English synced after the Korean source |
| `troubleshooting/`         | Causes and workarounds for verified problems                                             | General usage, update criteria, conversion scope            | Agent, reproduced or verified problems only   |
| `upstream-log`             | Whether upstream changes were adopted, and why                                           | Upstream code explanation, undecided adoption plans         | Agent, after the adoption decision            |
| `work-rules`               | Top-level execution, verification, and reporting rules for every repository              | User-facing introduction, repository-specific rules         | Agent, only when a top-level rule changes     |

- The table above separates roles for documents that exist.
- Not every repository has every kind of document.
- For example, this repository has no `verification` or `upstream-log`.
- Related Markdown documents include the note `> This project was built 100% by AI.`
- Every managed document states its audience right after the AI note.
- User-facing documents say `> Audience: this document is for users.` and agent-facing documents say `> Audience: this document is for agents.`
- The Korean edition says `> 대상: 사용자용 문서입니다.` or `> 대상: 에이전트용 문서입니다.`
- Each document picks one primary audience, users or agents.
- Content the other audience needs is linked to its source document, not copied.
- Do not copy MCP tool usage, call examples, or argument descriptions into documents.
  The tool descriptions and argument schemas from MCP `tools/list` are the source.
  Documents keep why something was built, boundaries, reading order, rule hierarchy, recovery steps, project-specific judgment, and verification steps.
- Korean documents are the source of truth.
- `AGENTS.ko.md` is the source and `AGENTS.md` is the English version.
- Always keep `AGENTS.ko.md` and `AGENTS.md` at the repository root.
- Even when a fork README lives in `.github/`, AGENTS stays at the root, not in `.github/`.
- Korean and English documents link to each other at the top.
- Keep blank lines between the title, the language link, and the AI note.
- Polish the Korean document first, then match the English document to it.
- Do not defer the English version to later.
- If the user is editing the Korean document themselves, do not write to the file.
- Put proposed wording in chat instead.
- Wrap lines only after a sentence ends.
- Split long sentences into separate sentences instead of breaking them in the middle.
- Do not put two sentences on one line.
- Pad table cells so the pipes align.
- Relative links and heading anchors must point to targets that exist.
- Do not hardcode paths, ports, addresses, or similar values.
- Fetch the actual value, or use a default the user can change.
- When recording an actual location or current default on this PC, state that scope and how to verify it.
- Deliver tables and text meant to be copied as a file, not as a chat table.
- When asked to list everything, do not shorten the list with "etc."
- In every project, put generated and topic documents under `GenDocs/`.
- In a fork with an upstream README, put them under `.github/GenDocs/`.
- Put troubleshooting documents under the matching `GenDocs/troubleshooting/`.
- Each project `AGENTS` states that project's actual `GenDocs` location.
- In a `.slnx`, register each document under a folder matching its actual path.
- For example, `GenDocs/` documents go under `/GenDocs/`, and `.github/GenDocs/` documents go under `/.github/GenDocs/`.
- Do not put every document under `/Solution Items/`.
- Rider then hides the actual folders and shows only filenames, flattened.
- Documents at the repository root may stay under `/Solution Items/`.
- Do not list verification checklist items in the `AGENTS` body.
- Keep the checklist in a separate document under `GenDocs/`, and put only a link to it in `AGENTS`.
- In a fork, the separated checklist also lives under `.github/GenDocs/`.
- When changing checklist items, edit the separated Korean document first, then match the English document.
- Common work rules, such as status polling intervals, live in this repository's `GenDocs/work-rules.ko.md` and `GenDocs/work-rules.md`.
- Other projects link to those rules instead of copying them.

## Repository locations

The local paths below were confirmed to exist on this PC on 2026-12-17.
Check the actual path on another PC.
Before using one, verify that the local path and its `AGENTS.ko.md` actually exist.
Only `Unreal-Notes` is under the main account folder, so the restricted `Muse` account may have different access to it.

| Repository           | Local path                                               | AGENTS.ko.md                                                                             | GitHub                                                                              |
|----------------------|----------------------------------------------------------|------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------|
| Windows-MCP          | `C:\Users\Muse\Desktop\Muse Work\Windows-MCP`            | [AGENTS.ko.md](https://github.com/ChewyTofu/Windows-MCP/blob/main/AGENTS.ko.md)          | [ChewyTofu/Windows-MCP](https://github.com/ChewyTofu/Windows-MCP)                   |
| rider-mcp-bridge     | `C:\Users\Muse\Desktop\Muse Work\Rider\rider-mcp-bridge` | [AGENTS.ko.md](https://github.com/ChewyTofu/rider-mcp-bridge/blob/main/AGENTS.ko.md)     | [ChewyTofu/rider-mcp-bridge](https://github.com/ChewyTofu/rider-mcp-bridge)         |
| muse-local-setup-log | `C:\Users\Muse\Desktop\Muse Work\muse-local-setup-log`   | [AGENTS.ko.md](https://github.com/ChewyTofu/muse-local-setup-log/blob/main/AGENTS.ko.md) | [ChewyTofu/muse-local-setup-log](https://github.com/ChewyTofu/muse-local-setup-log) |
| Unreal-Notes         | `C:\Users\chewy_tofu\Desktop\Unreal-Notes`               | [AGENTS.ko.md](https://github.com/ChewyTofu/Unreal-Notes/blob/main/AGENTS.ko.md)         | [ChewyTofu/Unreal-Notes](https://github.com/ChewyTofu/Unreal-Notes)                 |

## Structure

- Keep `README.ko.md` and `README.md` at the repository root.
- In a fork with an upstream README, put fork user documentation in `.github/README.ko.md` and `.github/README.md`.
- This repository is not a fork, so its README stays at the root.
- This repository's generated documents live under `GenDocs/`.
- When creating a new Markdown document, add its README link and register it in `muse-local-setup-log.slnx`.
- When moving or renaming a document, update the README, cross-links, and `.slnx` paths.
- Search all documents for stale filenames and links.

The current layout of this repository is as follows.

```text
AGENTS.ko.md / AGENTS.md
  The common documentation rules, plus this repository's structure and working boundaries.
README.ko.md / README.md
  The repository introduction and the full document index.
GenDocs/local-connection-log.ko.md / .md
  The Tailscale, restricted-account Windows MCP, and Rider MCP connection log.
GenDocs/muse-tools-log.ko.md / .md
  The Muse tool functions and namespaces confirmed on 2026-12-15.
GenDocs/muse-connectors-log.ko.md / .md
  The system app connectors and pricing classification confirmed on 2026-12-15.
  Custom connectors are not included in this list.
GenDocs/work-rules.ko.md / .md
  The top-level execution, verification, and reporting rules for agents.
GenDocs/soul.ko.md / .md
  The personality and tone template to copy into SOUL.md in the Muse home, with writing rules.
GenDocs/memory.ko.md / .md
  The one-line rule template to copy into MEMORY.md in the Muse home, with writing rules and the work-continuity record layout.
GenDocs/verification-checklist.ko.md / .md
  Only the items to check before committing.
GenDocs/troubleshooting/rider-troubleshooting.ko.md / .md
  Rider Markdown inspection and how MCP inspection results differ.
muse-local-setup-log.slnx
  The solution registration used to inspect the Markdown documents in Rider.
.gitignore
  Excludes `.idea/` and other Rider and .NET byproducts.
```

- `.idea/` is local configuration created by Rider and is not committed.
- The tools log and connector catalog are dated snapshots.
- Do not refresh only part of them with new values.
- When updating them, match the check date, total counts, per-group counts, and pricing criteria in Korean and English together.
- The tools log source is the tool list in the main conversation context at the time it was checked.
- The connector catalog source is the system connector documents folder at the time it was checked.
- If the source cannot be checked again, do not rewrite the date and counts as if they were current.

## Rider and MCP

- Do not judge Markdown inspections by empty results from `lint_files` and similar tools alone.
- Follow [Rider Troubleshooting](GenDocs/troubleshooting/rider-troubleshooting.md) for verified problem causes and workarounds.
- Update that document only when Rider or MCP tool behavior is verified to differ from its description, a cause and workaround are newly verified, or an existing workaround changes.
- Do not put one-off errors or unverified guesses in that document.
- Distinguish the actual account, instance, and project when verifying.
- Report the verified scope and the unverified scope separately.
- If Rider was not actually opened, do not claim that a Rider inspection was done.

## Verification, reporting, and failure reporting

The source for verification and reporting is [Verification and reporting in the work rules](GenDocs/work-rules.md#verification-and-reporting).
The rule against hiding failed tools and steps, skipped steps, and unverified scope is also in that section.
Pre-commit items live only in the [verification checklist](GenDocs/verification-checklist.md) and are not repeated here.
Verified Rider problem causes and workarounds live only in [Rider Troubleshooting](GenDocs/troubleshooting/rider-troubleshooting.md).

## Git

This section is the common git rules for every repository.
Follow the rule authority hierarchy section above for authority.

- Do not put secret values in documents, chat, or logs.
- Before committing, verify that relative links and `.slnx` paths exist.
- If the repository folder owner differs from the account running git, a `dubious ownership` error can occur.
- In that case, do not change the global config.
- Attach `git -c safe.directory=<repository path>` to each command instead.
- Before committing, verify that the author name and email are configured.
- If no identity is configured, do not change the global config; add `-c user.name=Muse -c user.email=muse@localhost` to the commit command only.
  Recent commits are authored by `Muse <muse@localhost>`.
- Do not change the global git config on your own.
- Amending a commit that is already on the remote makes the branch diverge and requires a force push.
- Amend only when instructed, and report that result.
- The user reviews and pushes themselves.
- Add files to a commit explicitly.
- Do not use `git add -A` for document commits.
- Before committing, verify with `git status` and the diff that unrelated work in progress is not included.
- After committing, check and report the hash, how many commits are ahead of or behind the remote, and whether it was pushed.
- Ahead/behind counts are values at the time they were checked.
- Check them again before giving push commands.
