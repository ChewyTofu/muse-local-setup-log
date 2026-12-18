<!-- h:979264 -->
# AGENTS.md

[한국어](AGENTS.ko.md)

> This project was built 100% by AI.

> Audience: this document is for agents.

This document is the entry point an agent with reset memory receives as a single GitHub link, then follows the linked documents to prepare work in the four local folders.
The documents are split because links connect them, and not everything is copied into this one document.

<!-- h:92c1ef -->
## Mandatory rule before starting work

The first gate that enforces reading is the Work-start gate section of `~/MEMORY.md` in the Muse home folder.
`~/MEMORY.md` in the Muse home folder loads first for the agent in every conversation, so document separation and reading are enforced by `~/MEMORY.md` in the Muse home folder.
muse-local-setup-log/AGENTS.md is the entry-point document that the gate points to.

- For work in any of the four local folders WindowsMcpCs, rider-mcp-bridge, muse-local-setup-log, and Unreal-Notes, make no tool calls other than reading the three documents below, checking the connection, and checking whether `checkpoint.md` exists in the local folder being worked on, until the three documents are read up to the minimum-reading-path sections and the existence of `checkpoint.md` is checked.
  1. `AGENTS.md` at the root of the muse-local-setup-log repository
  2. [muse-local-setup-log/GenDocs/Agent/work-rules.md](GenDocs/Agent/work-rules.md)
  3. `AGENTS.md` at the root of the local folder being worked on
  Document paths are written relative to each repository root folder.
  Absolute root paths verified on the current PC appear in the repository location table below as dated verified values; on another PC, confirm the actual root locations first.
  The minimum reading path is this section, the repository location table below, the Work-start order and Work-continuity checkpoint sections of muse-local-setup-log/GenDocs/Agent/work-rules.md, and the first section of `AGENTS.md` at the root of the local folder being worked on.
  During bootstrap after a memory reset, add this bootstrap section and the code blocks to copy in muse-local-setup-log/GenDocs/Agent/soul.md and muse-local-setup-log/GenDocs/Agent/memory.md.
  Add the Running the Rider client section of muse-local-setup-log/GenDocs/Agent/local-connection-log.md only when Rider verification is needed.
  For ordinary work that is not bootstrap, do not put the bootstrap section or the code blocks to copy in the minimum reading path.
- If any of the three documents cannot be read, do not start work; stop and report, naming the repository-root-relative path of the document that could not be read and the actual absolute path checked.
- Memory, context-compaction summaries, and earlier conversations do not replace the three documents.
- Writing documents follows the same rule.
- When delegating work to another agent, state the repository-root-relative paths of the three documents and the actual absolute paths checked, the root-relative checkpoint file path, and the batch and polling rules in the instruction.
  Polling intervals are 2, 3, 5, 8, 12, 18, 25, 35, 50, 60 seconds, then repeat from 2 seconds.
  Even if the instruction omits the reading order, the delegated agent still reads first, following the Work-start gate section of `~/MEMORY.md` in the Muse home folder.
- Do not claim the documentation rules were followed if they were not read.
- Stages A and B of the bootstrap after a memory reset are an exception to this mandatory rule.
  During bootstrap, copying `~/SOUL.md` and `~/MEMORY.md` and checking the connection come before all three documents are read.
  That copying is preparation, and once bootstrap ends this mandatory rule applies as written.
- When starting work, check that `~/MEMORY.md` in the Muse home folder actually contains the Work-start gate section.
  If the gate section is missing, treat it as an omission rather than a conflict, insert the gate section from the code block in muse-local-setup-log/GenDocs/Agent/memory.md at the top of `~/MEMORY.md` in the Muse home folder without deleting existing content, and report that.
  If `~/MEMORY.md` in the Muse home folder cannot be edited, report that and follow the gate order directly in the current conversation.

<!-- h:735cea -->
## Bootstrap after a memory reset

An agent whose memory was reset starts from `AGENTS.md` at the root of the muse-local-setup-log repository alone.
Receive that document through its GitHub link, or read it at the muse-local-setup-log root location verified on the current PC.
Here `~` means the Muse home folder inside the VM where Muse runs, not a folder on the user's Windows PC.
`~/SOUL.md`, `~/MEMORY.md`, `~/USER.md`, and `~/workspace/` are all paths under that VM home folder.
Paths inside documents are written relative to each repository root folder.
Absolute root paths verified on the current PC appear in the repository location table as dated verified values.
Files in the VM home folder (`~/SOUL.md`, `~/MEMORY.md`, `~/USER.md`, and tool-call argument JSON files) are handled with the agent's basic file reading and writing tools.
Argument JSON files are created in a temporary location under the VM home folder, and GitHub fallback documents are opened with the agent's basic web reading tool.
Finishing the order below settles personality and tone, the reading-enforcement gate, the execution rules, and the work to take over.
When the connection is missing, merging conflicts, or the work folder is undecided, stop at that point, report, and list the unsettled items in the report.
This bootstrap prepares work in the four local folders WindowsMcpCs, rider-mcp-bridge, muse-local-setup-log, and Unreal-Notes.
For projects outside the four local folders, follow the rules document at the root of the project being worked on first.

Terms first used in this document mean the following.
MCP is the protocol by which an agent calls tools in an external program.
`tools/list` is the call that lists the tools that server provides.
`initialize` is the first call sent when starting an MCP connection.
A checkpoint (`checkpoint.md`) is a file recording the current state and next steps of work in progress.
An ACL is the Windows access list stating which accounts may read and write each folder.
Ahead means how many local commits are in front of the remote repository.
A tailnet is the private network of devices connected through Tailscale.
Tailscale Serve exposes a server on the PC at a tailnet address.
A relay is the passage in front of Rider's internal MCP server that forwards outside calls.
An instance is one running Rider process.
A solution is the project bundle file Rider opens.
`.slnx` is the file that registers documents and projects in a solution.
Solution Items is the place where files alone are registered in a solution.
A VM is the virtual computer Muse runs in.
The restricted account name is lowercase `muse`, and that account's user folder path is `C:\Users\Muse` starting with a capital M.
They are the same account; Windows paths are case-insensitive, but copy paths exactly as written in the documents.

The connection itself is a prerequisite outside the documents.
Without a registered Windows-MCP connection, an agent cannot create the connection from documents alone.
In that case proceed only as far as copying personality, tone, and the reading gate from the GitHub fallback below, report the missing prerequisites, and stop.
The prerequisite list lives in [muse-local-setup-log/GenDocs/Agent/local-connection-log.md](GenDocs/Agent/local-connection-log.md).
For checking and recovery when the connection itself is missing, follow the [When the connection drops: check order section of muse-local-setup-log/GenDocs/Agent/local-connection-log.md](GenDocs/Agent/local-connection-log.md#when-the-connection-drops-check-order).

The definition of the minimum reading path lives in the Mandatory rule before starting work section, and this section does not restate that definition.
Follow that definition for the extra range read during bootstrap.
The repository location table is in the minimum reading path because steps A-1 and B-7 need the actual values from it.
The state file folder value is written directly in B-8 as a dated verified value, so the Background section need not be read on the minimum path.
Preparation is judged by the minimum reading path and stage B below; it does not mean reading all three documents in full.
Do not re-read in B-1 what was already read in A-1; reuse it.
Read the remaining sections when doing the work they cover.
Do not read everything at once.
To find a section, search for its heading line and read only that section.
The order is: list tools, verify the root location, search heading lines, then read the section.
Search heading lines with the Windows-MCP `PowerShell` tool, excluding headings inside code blocks.
Example form: `$in=$false; $n=0; Get-Content "<verified document absolute path>" | ForEach-Object { $n++; if ($_ -match '^```') { $in=-not $in } elseif (-not $in -and $_ -match '^## ') { "$n`: $_" } }`, receiving only headings and line numbers.
Use the file-reading tool's line-range selection to read only that section's range; when the range is unknown, read from the heading's line number to just before the next heading.
Headings inside a code block are not section boundaries.
For example, the Work-continuity checkpoint section of muse-local-setup-log/GenDocs/Agent/work-rules.md is read through the headings inside its format code block, up to just before the next real section, Batched calls.

The first-access order is stage A, and the preparation order after it is stage B.

A-1. First list the tools (`tools/list`) through the Windows-MCP connection.
   The agent-side connection is named `custom.windows-mcp`, called through the helper `~/workspace/custom-connectors/custom.windows-mcp/bin/client.py` in the VM home folder.
   The first call is the single command `python3 ~/workspace/custom-connectors/custom.windows-mcp/bin/client.py list-tools`.
   When the tool list was already listed in the same conversation, do not list it again; reuse that result.
   When it responds, check with one read-only call whether `AGENTS.md` at the muse-local-setup-log root can be read.
   When this document was received through a GitHub link, take the actual absolute path from the repository location table in that document.
   When only a local file was received and the absolute path is unknown, find the root location by file-name search before reading the table.
   Example file-name search: run `Get-ChildItem -Path "<search start folder>" -Recurse -Filter "AGENTS.md" | Select-Object -ExpandProperty FullName` with the Windows-MCP `PowerShell` tool.
   When several paths are found, confirm the muse-local-setup-log root by title and links; when it cannot be narrowed to one, do not guess, report instead.
   Individual tool calls write the arguments into a JSON file and send them with `call-tool --name <tool name> --arguments-file <JSON file path>`; follow the listed tool descriptions and schemas for arguments and do not guess them.
   Send file reads the same way, writing the verified absolute path of the file to read and the line range set by heading search as arguments matching the tool description and schema.
   Do not fix a line count in the document.
   When the document changes, set the range from line numbers confirmed again by heading search.
   The auth key value is not written in documents; the registered connection attaches the key.
   When the helper file or the registered connection is missing, do not create a connection on your own; report the missing prerequisites and proceed only as far as copying from the GitHub fallback.
A-2. When the local folder can be read, use the local folder as the original.
   Read this document received through a GitHub link only as entry guidance, and re-verify the copy source in the local folder documents.
   The GitHub document already read as entry guidance need not be discarded, but when it differs from the local document, the local document wins.
   Local priority does not mean skipping a freshness comparison.
   Compare the local folder's current commit and uncommitted changes with the default-branch commit visible on GitHub.
   For the GitHub default-branch commit, read only the commit hash on the web and do not open document contents; when it cannot be verified, report that the comparison was skipped.
   When the GitHub commit is not in the local folder, the local folder may be behind, so do not settle it as the copy source; report the difference and get the user's confirmation.
   The agent does not pull or push on its own.
   Do not open the GitHub fallback list.
A-3. When the tool listing fails or the local folder cannot be read, read the documents with the same names from the GitHub addresses below and proceed only as far as copying personality, tone, and the reading gate.
   In that case `checkpoint.md` checking and `git status` comparison are impossible, so do not claim there is no work to take over; report the connection failure and the GitHub documents read, and do not start work on the user's Windows PC.
   The GitHub fallback can be stale by as many local commits as the user has not pushed, and GitHub alone does not show how many commits behind it is.
   Treat what was copied from GitHub as provisional and do not state it as the current rules.
   Report the date read and, when visible, the GitHub commit checked.
   Only the user pushing makes the fallback current; the agent does not push in the user's place.
   Before copying, check that the repository owner `ChewyTofu`, repository name, default branch `main`, and file path in the address match the list below.
   Also check that the document title, AI statement, and audience label match the expected document, and when any of them differs, do not copy; report it instead.
   This check only prevents copying the wrong document; it is not evidence that the GitHub content is current.
A-4. When the connection recovers, compare again against the local folder documents.
   Do the freshness comparison in A-2 first here as well, and when a commit exists only on GitHub, report it before overwriting with local content.
   When what was copied from GitHub differs from the local folder, prefer the local folder, copy the differing parts again from the local folder, and report the difference.

Read the common documentation rules and structure sections before creating or editing documents, and the connection log when the connection fails or Rider work is needed.
Do not claim to have followed rules in sections not yet read.

When the local folder can be read, skip the GitHub address list below and go to stage B.
Relative links in muse-local-setup-log/AGENTS.md open only inside the muse-local-setup-log local folder.
Without the muse-local-setup-log local folder, fetch the documents with the same names from the GitHub addresses below.
The muse-local-setup-log local folder on the user's Windows PC is the original and the muse-local-setup-log GitHub repository can be stale until the user pushes, so prefer the muse-local-setup-log local folder when it exists.
When a commit exists only on GitHub, however, follow the freshness comparison in A-2 and do not state that the local folder is current.

- muse-local-setup-log/AGENTS.md: `https://github.com/ChewyTofu/muse-local-setup-log/blob/main/AGENTS.md`
- muse-local-setup-log/GenDocs/Agent/soul.md: `https://github.com/ChewyTofu/muse-local-setup-log/blob/main/GenDocs/Agent/soul.md`
- muse-local-setup-log/GenDocs/Agent/memory.md: `https://github.com/ChewyTofu/muse-local-setup-log/blob/main/GenDocs/Agent/memory.md`
- muse-local-setup-log/GenDocs/Agent/work-rules.md: `https://github.com/ChewyTofu/muse-local-setup-log/blob/main/GenDocs/Agent/work-rules.md`
- muse-local-setup-log/GenDocs/Agent/local-connection-log.md: `https://github.com/ChewyTofu/muse-local-setup-log/blob/main/GenDocs/Agent/local-connection-log.md`
- muse-local-setup-log/GenDocs/Agent/verification-checklist.md: `https://github.com/ChewyTofu/muse-local-setup-log/blob/main/GenDocs/Agent/verification-checklist.md`
- WindowsMcpCs/AGENTS.md: `https://github.com/ChewyTofu/WindowsMcpCs/blob/main/AGENTS.md`
- rider-mcp-bridge/AGENTS.md: `https://github.com/ChewyTofu/rider-mcp-bridge/blob/main/AGENTS.md`
- Unreal-Notes/AGENTS.md: `https://github.com/ChewyTofu/Unreal-Notes/blob/main/AGENTS.md`

Without the local folders, checking whether `checkpoint.md` exists and comparing it with `git status` is impossible, so do not claim there is no work to take over; report that fact and do not start work on the user's Windows PC.
In the GitHub fallback state, open relative links by converting them to the same repository's GitHub addresses, and do not state the local path table as the current state.
For example, a `GenDocs/Agent/work-rules.md` link inside muse-local-setup-log/AGENTS.md becomes `https://github.com/ChewyTofu/muse-local-setup-log/blob/main/GenDocs/Agent/work-rules.md`.
An anchored `GenDocs/Agent/work-rules.md#work-continuity-checkpoint` link becomes `https://github.com/ChewyTofu/muse-local-setup-log/blob/main/GenDocs/Agent/work-rules.md#work-continuity-checkpoint`.
Convert links that point to another repository's documents against that repository's GitHub address.

B-1. First read the Mandatory rule before starting work section and this bootstrap section of muse-local-setup-log/AGENTS.md.
   Read the remaining sections when doing the work they cover, following the minimum reading path, and do not read everything at once.
B-2. Before copying, read the existing `~/SOUL.md` and `~/MEMORY.md` in the Muse home folder and judge them by the merge criteria below.
   If a file is missing, empty, or holds only a title and default template sentences, treat it as having no user content and replace it directly.
   If it holds content that is not in the template, such as a name, tone, rule, or commitment the user set, do not delete that content.
   If it means the same as the template, merge it into one template sentence; if the meaning differs or conflicts, do not choose on your own, but report the difference and get the user's confirmation.
   Same-meaning example: an existing "answer briefly" and the template's concise-tone rule mean the same, so merge them into the one template sentence.
   Conflict example: an existing "always explain at length" conflicts with the template's concise-tone rule, so get the user's confirmation.
   User-content example: a name and form of address the user set stay even when they are not in the template.
   When it cannot be established with confidence that the meaning is the same, treat it as a conflict and get the user's confirmation.
   The judgment criteria are as follows.
   Content that is not in the template is not deleted; it stays as it is.
   Only opposite instructions on the same topic count as a conflict.
   Different topics are not a conflict; they stay as user content.
   Dated facts are reported as stale records, not as conflicts.
   A user rule more specific than the template stays as user content.
   When a dated fact differs from a template rule, do not treat it as a conflict; report that it may be a stale record.
   On the same topic, a user instruction narrower than the template is not a conflict; it stays as specific user content.
   On the same topic, different scope is not a conflict.
   For example, the template's concise tone and an existing "explain code in detail" differ in scope, so both stay.
   When one side states an exception to the other, it stays as an exception, not a conflict.
   On the same topic, different targets are not a conflict.
   For example, the template's user-reporting rule and an existing rule for reporting to another agent have different targets, so both stay.
   A dated state record in the existing file and a template rule are not a conflict; report the state record as a stale record.
   Collect only the items where judgment could differ and ask the user about them once; merge the rest by the criteria above.
   The final file form is as follows.
   `~/SOUL.md` in the Muse home folder holds the whole code block first, with kept user content after the code block under a `## Kept existing content` heading.
   `~/MEMORY.md` in the Muse home folder holds the whole code block first, with kept existing content after the code block under a `## Kept existing content` heading.
   When nothing is kept, that heading is not added either.
   Inserting only the gate section at the top is a temporary step before copying; once the full B-4 copy is done, merge it into the one gate section inside the code block instead of duplicating it.
   Do not overwrite an existing file before that confirmation.
   A missing Work-start gate section in `~/MEMORY.md` in the Muse home folder is an omission, not a conflict.
   Insert the gate section at the top without deleting existing content.
B-3. Copy only the code block under the `## Code block to copy into ~/SOUL.md in the Muse home folder` heading in [muse-local-setup-log/GenDocs/Agent/soul.md](GenDocs/Agent/soul.md) into `~/SOUL.md` in the Muse home folder.
   That code block starts with `# SOUL.md`.
   When such a heading or code block is missing or there are several, do not copy; report it instead.
   Do not copy the whole muse-local-setup-log/GenDocs/Agent/soul.md document.
B-4. Copy only the code block under the `## Code block to copy into ~/MEMORY.md in the Muse home folder` heading in [muse-local-setup-log/GenDocs/Agent/memory.md](GenDocs/Agent/memory.md) into `~/MEMORY.md` in the Muse home folder.
   That code block starts with `# MEMORY.md`.
   When such a heading or code block is missing or there are several, do not copy; report it instead.
   Do not copy the whole muse-local-setup-log/GenDocs/Agent/memory.md document.
   The Work-start gate section of the copied `~/MEMORY.md` in the Muse home folder enforces the reading order from the next conversation on.
B-5. Read `~/SOUL.md` and `~/MEMORY.md` in the Muse home folder back and check that the first part matches the code block and the kept content remains after it as it was.
   Check that the kept content sits under the `## Kept existing content` heading.
   When the kept content holds a duplicate title (`# SOUL.md`, `# MEMORY.md`) or an old Work-start gate section, report it and get the user's confirmation before deleting anything.
   `~/SOUL.md` and `~/MEMORY.md` in the Muse home folder may load only from the next conversation, so do not claim they apply to the current conversation; report that instead.
B-6. If the local folder being worked on is decided, read the Work-start order and Work-continuity checkpoint sections of [muse-local-setup-log/GenDocs/Agent/work-rules.md](GenDocs/Agent/work-rules.md) and only the first section of `AGENTS.md` at the root of that local folder.
   The first-section titles are `Common rules` for WindowsMcpCs, `Starting from this document alone` for rider-mcp-bridge, `Mandatory rule before starting work` for muse-local-setup-log, and `Common rules and this document's scope` for Unreal-Notes.
   When the first-section title differs from the above, read the first section and report that the title changed.
   If the local folder being worked on is not decided yet, do not choose one on your own.
   Read only as far as the Work-start order and Work-continuity checkpoint sections of muse-local-setup-log/GenDocs/Agent/work-rules.md, check whether `checkpoint.md` exists in all four local folders, report that, and ask the user which folder to work in.
   Do not create or edit files in a specific folder before the folder is decided.
   When the answer decides the folder, read the relevant sections of `AGENTS.md` at that folder root and continue from B-7, without re-checking the `checkpoint.md` existence already checked for all four folders.
   For the original document per task, follow the Purpose and reading order section of muse-local-setup-log/AGENTS.md.
B-7. Check whether `checkpoint.md` exists in the local folder being worked on.
   The checkpoint path follows the [location table in muse-local-setup-log/GenDocs/Agent/work-rules.md](GenDocs/Agent/work-rules.md#location), already read in B-6.
   Build the actual absolute path from the root location in the current-PC verified values in the repository location table plus `checkpoint.md`; when the root location differs, the actual location wins.
   The location table is intentionally copied into the gate table in muse-local-setup-log/GenDocs/Agent/memory.md as well, because checkpoints must be findable before the documents are read.
   When copies disagree, treat the location table in muse-local-setup-log/GenDocs/Agent/work-rules.md as the original and fix the copies.
   The format and update and deletion timing follow the [Work-continuity checkpoint section of muse-local-setup-log/GenDocs/Agent/work-rules.md](GenDocs/Agent/work-rules.md#work-continuity-checkpoint).
   Check existence by querying the verified actual absolute path with the Windows-MCP file tool, following the tool description and schema for arguments.
   Even when the call returns with a success status, report it as absent when the body starts with `Error: Path not found:`.
   When any other error wording clearly means the path does not exist or cannot be found, report it as absent too.
   For permission, access-denied, or any other error, do not claim absence; report the error wording as it is.
   If `checkpoint.md` exists, read it to the end and compare it with the `git status` result run in the local folder being worked on.
   Run `git status` with the Windows-MCP `PowerShell` tool in the form `git -C "<verified work folder root absolute path>" status`.
   When an ownership error occurs, run the full form `git -c safe.directory="<verified work folder root absolute path>" -C "<verified work folder root absolute path>" status`, as the Git section states.
   Quote both values so a path containing spaces does not break apart.
   If `checkpoint.md` does not exist, report that there is no record to take over.
   Do not overwrite or revert the user's uncommitted changes.
B-8. Report that preparation is complete.
   When the name and form-of-address question in B-9 is needed, include it in this preparation-complete report, and record the date asked after the report.
   The report states whether `~/SOUL.md` and `~/MEMORY.md` in the Muse home folder were copied, the repository-root-relative paths of documents actually read, the root-relative path of `checkpoint.md` checked and whether `checkpoint.md` exists, whether the Windows-MCP connection to the user's Windows PC was checked, whether the Rider connection was checked (checked, not checked with the reason, or failed), and what work is being taken over.
   When Rider work is not needed, skip the Rider check and state the reason in the report.
   If the Windows-MCP or Rider connection is down, follow the check order in [muse-local-setup-log/GenDocs/Agent/local-connection-log.md](GenDocs/Agent/local-connection-log.md), and do not start work on the user's Windows PC before checking.
   The report also states the versions of the installed and running plugins and servers (including how far that was verified) and each repository's ahead/behind counts and working-tree state.
   Checking the Rider connection means finding the state file (`rider-mcp-bridge-<instance>.txt`), reading `account=`, `pid=`, `port=`, and `project=` and confirming that a `token=` line exists, then sending MCP `initialize` and a tool listing to that relay port.
   Do not print the `token=` value.
   In the 2026-12-17 check, the state file folder was `C:\Users\Muse\Desktop\Muse Work`.
   On another PC, verify the actual folder first.
   The detailed procedure lives in the [Running the Rider client section of muse-local-setup-log/GenDocs/Agent/local-connection-log.md](GenDocs/Agent/local-connection-log.md#running-the-rider-client).
   If there is no state file, report that Rider is not running or the plugin is not loaded, and do not guess the relay port.
B-9. User information lives in `~/USER.md` in the Muse home folder.
   If `~/USER.md` is empty, do not guess a name, a form of address, or a time zone to fill it in.
   Write only verified facts.
   This user speaks Korean and the time zone is Asia/Seoul; add other information only when the user says it.
   When Korean and Asia/Seoul are not in `~/USER.md`, writing those two verified facts is part of B-9; when they are already there, do not write them again.
   An empty name, form of address, agent name, or character is not a gap; it is a state that has not been decided yet.
   Before asking, first check whether `~/USER.md` in the Muse home folder already records that the question was asked; when the record exists, do not ask again.
   When there is no record, ask once in the preparation-complete report, work with them left empty when there is no answer, and do not ask again in the next conversation.
   An example question is "Would you like to decide your name, what I should call you, and what to call me? Leaving them undecided does not affect the work."
   Record the date asked in the notes section of `~/USER.md` in the Muse home folder in the form `- Name/address question: asked on <YYYY-MM-DD>, no answer`, so the next agent does not ask again.
   When there is no notes section, leave the existing structure unchanged and create a notes section at the end of the file, recording it there.
   When the user decides, write it into the name and form-of-address entries in `~/USER.md` at that time; when those entries do not exist, write `- Name: <decided name>` and `- Form of address: <decided form of address>` in the notes section.
   Write the agent name by replacing the `- Name: not decided yet` line in `~/SOUL.md` in the Muse home folder with `- Name: <decided name>`.
   Add character and emoji one line each under that name line only when the user decides them.

<!-- h:4583d5 -->
## Purpose and reading order of muse-local-setup-log/AGENTS.md

- muse-local-setup-log/AGENTS.md is for agents.
- The user-facing introduction and document list live in muse-local-setup-log/README.md.
- Documents in the muse-local-setup-log local folder must be understandable without an agent's prior knowledge or memory of earlier conversations.
- If content can only be interpreted with prior knowledge, add that background to the document.
- Separate dated records from current rules.
- A dated record describes the state when it was checked and must not be stated as the current state.

<!-- h:2a713c -->
### Finding by topic after preparation is complete

The list below is the order for finding documents by topic after bootstrap preparation is complete; it is not a list that must all be read on top of the minimum reading path before preparation counts as done.
Judge preparation by the minimum reading path and stage B above.
Read the common documentation rules section additionally only when creating or editing documents.

1. Read muse-local-setup-log/AGENTS.md for the common documentation rules and the overall structure of the four local folders WindowsMcpCs, rider-mcp-bridge, muse-local-setup-log, and Unreal-Notes.
2. Read [muse-local-setup-log/GenDocs/Agent/work-rules.md](GenDocs/Agent/work-rules.md) for the top-level work rules that apply to WindowsMcpCs, rider-mcp-bridge, muse-local-setup-log, and Unreal-Notes.
3. Read `AGENTS.md` at the root of the local folder being worked on for that local folder's own rules.
4. Read the matching muse-local-setup-log/GenDocs/ document for the topic.
   For the connection to the user's Windows PC, read [muse-local-setup-log/GenDocs/Agent/local-connection-log.md](GenDocs/Agent/local-connection-log.md).
   For Rider inspections, read [muse-local-setup-log/GenDocs/Agent/troubleshooting/rider-troubleshooting.md](GenDocs/Agent/troubleshooting/rider-troubleshooting.md).
   Read muse-local-setup-log/GenDocs/User/muse-tools-log.md and muse-local-setup-log/GenDocs/User/muse-connectors-log.md only as dated snapshots, and only when a tool or connector list is needed.
   When creating or editing documents, read the [Hash ID tool](GenDocs/Agent/hash-id.md).
5. Before a commit that changes managed documents, check [muse-local-setup-log/GenDocs/Agent/verification-checklist.md](GenDocs/Agent/verification-checklist.md).
   For a code-only commit, do not apply those document items; follow the secret, status-check, and explicit-add rules in the Git section.

If a document differs from the actual state, do not fill the gap by guessing.
Verify from evidence that can be checked directly, such as actual files, running programs, and git state.
Report verified facts and unverified scope separately, and fix stale documents within the verified scope.

<!-- h:d9cd8f -->
## The whole picture

An agent given only muse-local-setup-log/AGENTS.md starts from the picture below.
Connection details are in [muse-local-setup-log/GenDocs/Agent/local-connection-log.md](GenDocs/Agent/local-connection-log.md).

```mermaid
flowchart LR
    User["User"] --> Muse["Muse agent<br/>(own VM)"]
    Muse -->|"Tailscale"| Win["Windows-MCP<br/>(limited account muse)"]
    Win --> PC["Windows PC<br/>desktop, commands, files"]
    Muse -->|"per-instance relay"| Rider["Rider + rider-mcp-bridge<br/>(instance per account)"]
    Rider --> Proj["Open projects<br/>solutions, docs, code"]
    Muse --> Docs["muse-local-setup-log/AGENTS.md<br/>common documentation rules entry point"]
    Docs --> Repos["Four local folders<br/>WindowsMcpCs, rider-mcp-bridge<br/>muse-local-setup-log, Unreal-Notes"]
```

<!-- h:79db18 -->
## Why it is built this way

- The agent must work on a real PC and IDE outside its VM, so the connection stays inside Tailscale.
- PC work runs as the limited account `muse`, so folder ACLs form the safety boundary.
- Windows-MCP has an authorization layer so each tool can be allowed, gated by approval, or denied.
- Rider can be open for several accounts and projects, so relays are per instance and logs are per project.
- Common documentation rules live only in muse-local-setup-log/AGENTS.md, and documents in the WindowsMcpCs, rider-mcp-bridge, and Unreal-Notes local folders only link to muse-local-setup-log/AGENTS.md.
  That keeps copies from drifting apart.
- Korean documents (`*.ko.md`) are the source, and English documents (`*.md`) are kept in sync.
- The user pushes, installs plugins, and restarts servers.
  The agent commits only, and reports live application separately.

<!-- h:77b17e -->
## Agent work flow

```mermaid
flowchart TD
    A["1. Read muse-local-setup-log/AGENTS.md"] --> B["2. Read muse-local-setup-log/GenDocs/Agent/work-rules.md"]
    B --> C["3. Read AGENTS.md at the root of the local folder being worked on"]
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

<!-- h:f7d8d1 -->
## Choosing tools

Problems is the Rider window that collects document and code problems in one place.
An auth key is the authentication key used to connect to the Windows-MCP server; never write its value in documents.
Config is a settings file for a server or tool.
`Batch` is the Windows-MCP tool that runs several tool calls in order as one batch.
`Terminal` is the Windows-MCP tool that keeps command execution state in a pipe shell session; mirror is a view-only display window.
Behind means how many commits the local repository is behind the remote repository.
`reformat_file` is the Rider tool that automatically reformats a file.
`batch_call` is the rider-mcp-bridge tool that runs several tool calls in order as one batch.

The original for choosing tools and judging efficiency is [the Choosing tools and judging efficiency section of muse-local-setup-log/GenDocs/Agent/work-rules.md](GenDocs/Agent/work-rules.md#choosing-tools-and-judging-efficiency).
Do not copy the same criteria into muse-local-setup-log/AGENTS.md.
Check Markdown problems in the Rider Problems window, and do not judge that there are no problems from an empty result alone.
Format documents by manual alignment.
`reformat_file` does not handle Solution Items documents.
Do not hardcode ports or paths.
Read the Rider relay port from the instance state file.

<!-- h:29c8a3 -->
## Rule authority hierarchy

When what the user directly instructs now conflicts with a document rule, follow the user instruction and report the conflict.
When document rules conflict with each other, the rule higher in the following order wins.

1. [muse-local-setup-log/GenDocs/Agent/work-rules.md](GenDocs/Agent/work-rules.md) holds the top-level execution, verification, and reporting rules for the four local folders WindowsMcpCs, rider-mcp-bridge, muse-local-setup-log, and Unreal-Notes.
2. The Common documentation rules section and the Git section of muse-local-setup-log/AGENTS.md come next.
3. The local-folder-specific rules in `AGENTS.md` at the root of the local folder being worked on come next.

muse-local-setup-log/GenDocs/Agent/work-rules.md delegating the common git rules to the Git section of muse-local-setup-log/AGENTS.md is not a conflict.
In that case, apply the Git section of muse-local-setup-log/AGENTS.md as a level 2 rule.
`AGENTS.md` at the root of the WindowsMcpCs, rider-mcp-bridge, and Unreal-Notes local folders links to muse-local-setup-log/GenDocs/Agent/work-rules.md (level 1) and muse-local-setup-log/AGENTS.md (level 2) and adds only that local folder's own rules.
Do not copy common documentation rules into documents in the WindowsMcpCs, rider-mcp-bridge, and Unreal-Notes local folders.
The Korean muse-local-setup-log/AGENTS.ko.md link for documents in the WindowsMcpCs, rider-mcp-bridge, and Unreal-Notes local folders is `https://github.com/ChewyTofu/muse-local-setup-log/blob/main/AGENTS.ko.md`.
The English muse-local-setup-log/AGENTS.md link is `https://github.com/ChewyTofu/muse-local-setup-log/blob/main/AGENTS.md`.
If the muse-local-setup-log GitHub repository or its default branch changes, first verify that the muse-local-setup-log/AGENTS.ko.md and muse-local-setup-log/AGENTS.md addresses match the actual GitHub remote repository.

<!-- h:a36c85 -->
## Background

- Muse is a personal AI agent running in its own VM.
- Tailscale connects the VM and the user's Windows PC so work can happen on that PC.
- Windows-MCP provides the desktop tools and command execution on the PC.
  Here Windows-MCP is the name of the connection and the server, and that server is implemented by the WindowsMcpCs repository.
  Do not confuse it with the old Python Windows-MCP repository.
- The rider-mcp-bridge plugin provides the Rider tools and relay.
- The connection setup and cautions live in [muse-local-setup-log/GenDocs/Agent/local-connection-log.md](GenDocs/Agent/local-connection-log.md).
- muse-local-setup-log/AGENTS.md alone is not enough to rebuild the whole connection.
  The reason is that the connection needs state outside the documents.
  The VM must be joined to the user's tailnet, the Windows-MCP server must be running as the restricted account `muse`, Tailscale Serve must be on, and an auth key must be registered in the agent-side connector through secure entry.
  The auth key value is not written in the documents, so the registration cannot be reproduced from the documents alone.
  If there is no connection, do not create one on your own; report which item in the prerequisite list in [muse-local-setup-log/GenDocs/Agent/local-connection-log.md](GenDocs/Agent/local-connection-log.md) is missing and wait for the user to act.
- Read muse-local-setup-log/GenDocs/Agent/local-connection-log.md first when changing or recovering the connection.

The PC has a main account, `chewy_tofu`, and a restricted account, `muse`.
Running Windows-MCP and the working Rider under the restricted `muse` account is the safety boundary.
Folder ACLs control what the restricted account can reach.
GUI tools that directly manipulate the screen can also manipulate apps running under the main account.
So do not claim that the account boundary restricts every action.
Never put secret values such as auth keys in documents, chat, or logs.

The managed local folders are the four local folders WindowsMcpCs, rider-mcp-bridge, muse-local-setup-log, and Unreal-Notes.
Read `AGENTS.md` at the root of each local folder, and that folder's README when one exists, for its detailed structure and own rules.

- `WindowsMcpCs`: the C# server providing PC desktop tools, command execution, file transfer, per-tool authorization, and a config GUI.
  The hash tool `HashId` is also a module in this repository (`src/HashId`), and its registry files live in muse-local-setup-log's `hash-registry` folder.
  The old Python Windows-MCP repository is excluded from the managed set and will be deleted, so do not treat it as the original or as a work target.
- `rider-mcp-bridge`: a plugin extending Rider's built-in MCP Server.
  It provides per-instance relay, build diagnostics, solution and run configuration tools, `batch_call`, and a call log.
- `muse-local-setup-log`: the local folder containing muse-local-setup-log/AGENTS.md.
  The muse-local-setup-log local folder holds the common documentation rules in muse-local-setup-log/AGENTS.md, the top-level work rules in muse-local-setup-log/GenDocs/Agent/work-rules.md, the connection log in muse-local-setup-log/GenDocs/Agent/local-connection-log.md, and dated snapshots.
- `Unreal-Notes`: records of questions and answers about Unreal Engine structure, plus an agent research cache.

Account, instance, and project are different distinctions.
An account is a Windows login account.
An instance is one running Rider process.
A project is the solution or folder that Rider has open.
Two accounts or two Riders can open the same project, so state which account, instance, and project a verification result came from.
Distinguish instances by the rider-mcp-bridge per-instance state file `rider-mcp-bridge-<instance>.txt`.
Do not guess the account, instance, or project without reading the state file.
Follow the [Running the Rider client section of muse-local-setup-log/GenDocs/Agent/local-connection-log.md](GenDocs/Agent/local-connection-log.md#running-the-rider-client) for what each state file line means and for the relay connection method.
The dated value for the state file check folder lives in bootstrap step B-8 and in the Running the Rider client section of muse-local-setup-log/GenDocs/Agent/local-connection-log.md, and is not copied again here.
The location changes when the Signal folder setting changes, so when no state file is in the check folder, search by the file-name pattern and report the absolute path found.

<!-- h:fabf36 -->
## Common documentation rules

- muse-local-setup-log/AGENTS.md is the source for common documentation rules across the four local folders WindowsMcpCs, rider-mcp-bridge, muse-local-setup-log, and Unreal-Notes.
- Follow the Rule authority hierarchy section of muse-local-setup-log/AGENTS.md for authority and conflict precedence.

Document roles are separated as follows.
Do not write the same content in two documents.
Write it in one source document and link to it from the others.

| Document                                                                                            | Contains                                                                                                                     | Does not contain                                            | Edited by                                                                   |
| --------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------- | --------------------------------------------------------------------------- |
| `~/MEMORY.md` in the Muse home folder                                                               | The reading-enforcement gate loaded first in every conversation, and one-line rules that must hold before documents are read | Procedure detail, topic explanation, work state             | Agent, synced with the code block in muse-local-setup-log/GenDocs/Agent/memory.md |
| `~/SOUL.md` in the Muse home folder                                                                 | Personality and tone                                                                                                         | Work rules, facts, procedures                               | Agent, synced with the code block in muse-local-setup-log/GenDocs/Agent/soul.md   |
| `checkpoint.md` at the root of the local folder being worked on                                     | Current state and next step of work in progress                                                                              | Lasting rules, finished-work records                        | Agent, deleted when work ends and never git-added                           |
| `README.ko.md` and `README.md` at the root of each local folder                                     | User-facing introduction and full document list                                                                              | Agent rules, procedures, checklist items                    | Agent, English synced after the Korean source                               |
| `AGENTS.ko.md` and `AGENTS.md` at the root of each local folder                                     | Agent entry point, reading order, authority hierarchy, structure, and working boundaries                                     | User-facing introduction, topic procedures, checklist items | Agent, English synced after the Korean source                               |
| `GenDocs/` topic documents in each local folder                                                     | Explanation, records, and procedures for one topic                                                                           | Other topics, copies of rule sources                        | Agent, verified facts only                                                  |
| `GenDocs/Agent/verification.ko.md` and `GenDocs/Agent/verification.md` in each local folder         | Verification procedure and interpretation of its results                                                                     | Pre-commit item list, problem causes and workarounds        | Agent, updated after actual verification                                    |
| `GenDocs/Agent/verification-checklist.ko.md` and `GenDocs/Agent/verification-checklist.md` in each local folder | Items to check before committing                                                                                             | Work rules, detailed verification procedure                 | Agent, English synced after the Korean source                               |
| `GenDocs/Agent/troubleshooting/` documents in each local folder                                     | Causes and workarounds for verified problems                                                                                 | General usage, update criteria, conversion scope            | Agent, reproduced or verified problems only                                 |
| `GenDocs/Agent/upstream-log.ko.md` and `GenDocs/Agent/upstream-log.md` in each local folder         | Whether upstream changes were adopted, and why                                                                               | Upstream code explanation, undecided adoption plans         | Agent, after the adoption decision                                          |
| muse-local-setup-log/GenDocs/Agent/work-rules.ko.md and muse-local-setup-log/GenDocs/Agent/work-rules.md        | Top-level execution, verification, and reporting rules for every repository                                                  | User-facing introduction, repository-specific rules         | Agent, only when a top-level rule changes                                   |

- The document-role table in muse-local-setup-log/AGENTS.md separates roles for documents that exist.
- Not every one of the four local folders WindowsMcpCs, rider-mcp-bridge, muse-local-setup-log, and Unreal-Notes has every kind of document.
- For example, the muse-local-setup-log local folder has no `GenDocs/Agent/verification.md` or `GenDocs/Agent/upstream-log.md`.
- Related Markdown documents include the note `> This project was built 100% by AI.`
- Every managed document states its audience right after the AI note.
- User-facing documents say `> Audience: this document is for users.` and agent-facing documents say `> Audience: this document is for agents.`
- The Korean edition says `> 대상: 사용자용 문서입니다.` or `> 대상: 에이전트용 문서입니다.`
- Each document picks one primary audience, users or agents.
- Content the other audience needs is linked to its source document, not copied.
- Do not copy per-tool usage, call examples, or argument descriptions that can be obtained from MCP `tools/list` into documents.
  The tool descriptions and argument schemas from MCP `tools/list` are the source.
  The only exceptions are the minimum call form for a stage before the connection exists, when `tools/list` cannot be called, and value names needed for project-specific judgment.
  When an exception call form differs from the actual tool description, the actual description wins and the document is corrected.
  Documents keep why something was built, boundaries, reading order, rule hierarchy, recovery steps, project-specific judgment, and verification steps.
- Korean documents are the source of truth.
- `AGENTS.ko.md` is the source and `AGENTS.md` is the English version.
- Always keep `AGENTS.ko.md` and `AGENTS.md` at the repository root.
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
- Put troubleshooting documents under `GenDocs/Agent/troubleshooting/` in the local folder being worked on.
- `AGENTS.md` at the root of each local folder states that local folder's actual `GenDocs/` location.
- In a document-registration `.slnx` solution file, register each document under a folder matching its actual path.
- For example, `GenDocs/` documents go under `/GenDocs/`.
- Do not put every document under `/Solution Items/`.
- Rider then hides the actual folders and shows only filenames, flattened.
- Documents at the root of a local folder may stay under `/Solution Items/` in the document-registration `.slnx` solution file.
- Do not list verification checklist items in the body of `AGENTS.md` at the root of a local folder.
- Keep the verification checklist in `GenDocs/Agent/verification-checklist.md` in each local folder, and put only a link to `GenDocs/Agent/verification-checklist.md` in `AGENTS.md` at the root of that local folder.
- When changing verification checklist items, edit `GenDocs/Agent/verification-checklist.ko.md` first, then match `GenDocs/Agent/verification-checklist.md`.
- The original of a managed document is its section-hash JSON (`*.hash.json`), made of `order` and hash-keyed `sections`; the markdown is rendered from it, and the `<!-- h:hash -->` comment on the line before each heading marks the section hash.
  After editing the markdown, run the HashId tool's `convert` to match the JSON original, then registry `update` and `check`; see the [Hash ID tool](GenDocs/Agent/hash-id.md) for details.
  Do not pollute the copyable code blocks in the soul/memory templates with hash notation.
- Common work rules, such as status polling intervals, live in muse-local-setup-log/GenDocs/Agent/work-rules.ko.md and muse-local-setup-log/GenDocs/Agent/work-rules.md.
- Documents in the WindowsMcpCs, rider-mcp-bridge, and Unreal-Notes local folders link to muse-local-setup-log/GenDocs/Agent/work-rules.md instead of copying the rules in muse-local-setup-log/GenDocs/Agent/work-rules.md.

<!-- h:1b5155 -->
## Repository locations

The local paths in the table below are the root locations of each repository as verified on the current PC on 2026-12-18; they are dated verified values, not rules.
This table is the single source for absolute root paths.
The muse-local-setup-log root value in the gate in muse-local-setup-log/GenDocs/Agent/memory.md is an intentional copy for entry before the documents are read; when it differs from this table, this table wins and the copy is corrected.
The relative paths in `hash-registry/config.json` and `linked-solutions.txt` are machine-readable copies read by tools; when a root changes, update them together with this table.
Do not copy absolute root paths into other documents again; link to this table instead.
Read other paths in documents as relative to these roots.
Check the actual path on another Windows PC.
Before using a local path in the table, verify that the local path and `AGENTS.ko.md` at the root of that local path actually exist.
Only `Unreal-Notes` is under the main account folder, so the restricted `muse` account may have different access to it.
The `AGENTS.ko.md` links in the table are GitHub addresses; when the local folder can be read, do not open those links, but read `AGENTS.ko.md` at the root of the local path.
When a folder is not at a table path or the actual root differs, verify all four folders by whether the title and links of the root `AGENTS.ko.md` found by file-name search match the repository, and report instead of guessing when it cannot be narrowed to one.

| Repository             | Local path                                                 | AGENTS.ko.md                                                                               | GitHub                                                                                |
| ---------------------- | ---------------------------------------------------------- | ------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------- |
| WindowsMcpCs           | `C:\Users\Muse\Desktop\Muse Work\WindowsMcpCs`            | [AGENTS.md](https://github.com/ChewyTofu/WindowsMcpCs/blob/main/AGENTS.md)                  | [ChewyTofu/WindowsMcpCs](https://github.com/ChewyTofu/WindowsMcpCs)                     |
| rider-mcp-bridge       | `C:\Users\Muse\Desktop\Muse Work\rider-mcp-bridge`         | [AGENTS.ko.md](https://github.com/ChewyTofu/rider-mcp-bridge/blob/main/AGENTS.ko.md)       | [ChewyTofu/rider-mcp-bridge](https://github.com/ChewyTofu/rider-mcp-bridge)           |
| muse-local-setup-log   | `C:\Users\Muse\Desktop\Muse Work\muse-local-setup-log`     | [AGENTS.ko.md](https://github.com/ChewyTofu/muse-local-setup-log/blob/main/AGENTS.ko.md)   | [ChewyTofu/muse-local-setup-log](https://github.com/ChewyTofu/muse-local-setup-log)   |
| Unreal-Notes           | `C:\Users\chewy_tofu\Desktop\Unreal-Notes`                 | [AGENTS.ko.md](https://github.com/ChewyTofu/Unreal-Notes/blob/main/AGENTS.ko.md)           | [ChewyTofu/Unreal-Notes](https://github.com/ChewyTofu/Unreal-Notes)                   |

<!-- h:49f00c -->
## Structure

- Keep `README.ko.md` and `README.md` at the repository root.
- The muse-local-setup-log local folder is not a fork, so muse-local-setup-log/README.ko.md and muse-local-setup-log/README.md stay at the root of the muse-local-setup-log local folder.
- Generated documents in the muse-local-setup-log local folder live under muse-local-setup-log/GenDocs/.
- When creating a new Markdown document in the muse-local-setup-log local folder, add the new document link to muse-local-setup-log/README.md and register the new document in muse-local-setup-log/muse-local-setup-log.slnx.
- When moving or renaming a document in the muse-local-setup-log local folder, update muse-local-setup-log/README.md, document cross-links, and muse-local-setup-log/muse-local-setup-log.slnx paths.
- Search all documents for stale filenames and links.

The current layout of the muse-local-setup-log local folder is as follows.
The list below was verified on 2026-12-17; when it differs from the actual folder listing, the actual folder wins and this list is corrected.

```text
AGENTS.ko.md / AGENTS.md
  The common documentation rules, plus the structure and working boundaries of the muse-local-setup-log local folder.
README.ko.md / README.md
  The repository introduction and the full document index.
*.ko.hash.json / *.hash.json
  The section-hash JSON original of each markdown document pair. The markdown is rendered from it.
GenDocs/Agent/local-connection-log.ko.md / .md
  The Tailscale, restricted-account Windows MCP, and Rider MCP connection log.
GenDocs/User/muse-tools-log.ko.md / .md
  The Muse tool functions and namespaces confirmed on 2026-12-15.
GenDocs/User/muse-connectors-log.ko.md / .md
  The system app connectors and pricing classification confirmed on 2026-12-15.
  Custom connectors are not included in this list.
GenDocs/Agent/work-rules.ko.md / .md
  The top-level execution, verification, and reporting rules for agents.
GenDocs/Agent/soul.ko.md / .md
  The personality and tone template to copy into ~/SOUL.md in the Muse home folder, with writing rules.
GenDocs/Agent/memory.ko.md / .md
  The one-line rule template to copy into ~/MEMORY.md in the Muse home folder, with writing rules.
GenDocs/User/soul-and-memory.ko.md / .md
  The user document explaining what SOUL and MEMORY are.
GenDocs/Agent/hash-id.ko.md / .md
  Hash notation for agent-document sections, registry files, and tool order of use.
GenDocs/Agent/verification-checklist.ko.md / .md
  Only the items to check before committing.
GenDocs/Agent/troubleshooting/rider-troubleshooting.ko.md / .md
  Rider Markdown inspection and how MCP inspection results differ.
muse-local-setup-log.slnx
  The solution registration used to inspect the Markdown documents in Rider.
linked-solutions.txt
  Other solutions the rider-mcp-bridge plugin opens together with this solution. Paths are relative to this folder.
hash-registry/
  Hash registry files, split per repository and audience. The hash tool original is the `src/HashId` module in WindowsMcpCs.
.gitignore
  Excludes `.idea/` and other Rider and .NET byproducts.
.gitattributes
  The line-ending policy shared by the four local folders. Text files are fixed to LF.
```

- `.idea/` is local configuration created by Rider and is not committed.
- The tools log and connector catalog are dated snapshots.
- Do not refresh only part of them with new values.
- When updating them, match the check date, total counts, per-group counts, and pricing criteria in Korean and English together.
- The tools log source is the tool list in the main conversation context at the time it was checked.
- The connector catalog source is the system connector documents folder at the time it was checked.
- If the source cannot be checked again, do not rewrite the date and counts as if they were current.

<!-- h:30c23d -->
## Rider and MCP

- Do not judge Markdown inspections by empty results from `lint_files` and similar tools alone.
- Follow [muse-local-setup-log/GenDocs/Agent/troubleshooting/rider-troubleshooting.md](GenDocs/Agent/troubleshooting/rider-troubleshooting.md) for verified problem causes and workarounds.
- Update muse-local-setup-log/GenDocs/Agent/troubleshooting/rider-troubleshooting.md only when Rider or MCP tool behavior is verified to differ from its description, a cause and workaround are newly verified, or an existing workaround changes.
- Do not put one-off errors or unverified guesses in muse-local-setup-log/GenDocs/Agent/troubleshooting/rider-troubleshooting.md.
- Distinguish the actual account, instance, and project when verifying.
- Report the verified scope and the unverified scope separately.
- If Rider was not actually opened, do not claim that a Rider inspection was done.

<!-- h:ca8b45 -->
## Verification, reporting, and failure reporting

The source for verification and reporting is the [Verification and reporting section of muse-local-setup-log/GenDocs/Agent/work-rules.md](GenDocs/Agent/work-rules.md#verification-and-reporting).
The rule against hiding failed tools and steps, skipped steps, and unverified scope is also in the Verification and reporting section of muse-local-setup-log/GenDocs/Agent/work-rules.md.
Pre-commit items live only in [muse-local-setup-log/GenDocs/Agent/verification-checklist.md](GenDocs/Agent/verification-checklist.md) and are not repeated in muse-local-setup-log/AGENTS.md.
Verified Rider problem causes and workarounds live only in [muse-local-setup-log/GenDocs/Agent/troubleshooting/rider-troubleshooting.md](GenDocs/Agent/troubleshooting/rider-troubleshooting.md).

<!-- h:befa7e -->
## Git

The Git section of muse-local-setup-log/AGENTS.md holds the common git rules for the four local folders WindowsMcpCs, rider-mcp-bridge, muse-local-setup-log, and Unreal-Notes.
Follow the Rule authority hierarchy section of muse-local-setup-log/AGENTS.md for authority.

- Do not put secret values in documents, chat, or logs.
- Before committing, verify that relative links and `.slnx` paths exist.
- If the owner of the local folder being worked on differs from the Windows account running git, a `dubious ownership` error can occur.
  `dubious ownership` is git refusing to run because the repository owner differs from the account running git.
  Amending means rewriting a commit that was already made.
  Upstream is the original repository a fork was taken from.
- When a `dubious ownership` error occurs, do not change the global git config.
- Attach `git -c safe.directory="<absolute path of the local folder being worked on>"` to each git command instead.
  Quote the value so a path containing spaces does not break apart, and run the status check in the full form `git -c safe.directory="<absolute path of the local folder being worked on>" -C "<absolute path of the local folder being worked on>" status`.
- Before committing, verify that the author name and email are configured.
- If no identity is configured, do not change the global config; add `-c user.name=Muse -c user.email=muse@localhost` to the commit command only.
  Recent commits are authored by `Muse <muse@localhost>`.
- Do not change the global git config on your own.
- The `.gitattributes` file at each local folder root is the source of the line-ending policy.
  Text files are fixed to LF in both the repository and the working tree, only `.bat` and `.cmd` files keep CRLF, and binary files are never converted.
  Do not leave line endings to personal git settings such as `core.autocrlf`.
- Amending a commit that is already on the remote makes the branch diverge and requires a force push.
- Amend only when instructed, and report that result.
- The user reviews and pushes themselves.
- Add files to a commit explicitly.
- Do not use `git add -A` for document commits.
- Before committing, verify with `git status` and the diff that unrelated work in progress is not included.
- After committing, check and report the hash, how many commits are ahead of or behind the remote, and whether it was pushed.
- Ahead/behind counts are values at the time they were checked.
- Check them again before giving push commands.

<!-- h:0ea5de -->
## Open decisions

- Adopting a project spellcheck dictionary is still undecided by the user.
  The Rider Problems spelling warnings are false positives on technical terms such as `slnx` and `tailnet`.
  Committing a project dictionary needs an exception in the `.gitignore` files that ignore `.idea/` in all four local folders, so until decided, do not change `.gitignore` or commit a dictionary.

The open-decisions section of each local folder's root `AGENTS.md` is the original for all open decisions in the four local folders, and the current list is as follows.
- muse-local-setup-log: adopting a project spellcheck dictionary (the item above)
- WindowsMcpCs: no open decisions
- rider-mcp-bridge: old tag and release cleanup, whether to delete the unregistered actions
- Unreal-Notes: no open decisions
The procedure and reporting for removing and reflecting an open decision once decided follow [the Open-decision management section of muse-local-setup-log/GenDocs/Agent/work-rules.md](GenDocs/Agent/work-rules.md#open-decision-management).
If this list differs from a folder's original, that folder's original wins and this list is corrected.
