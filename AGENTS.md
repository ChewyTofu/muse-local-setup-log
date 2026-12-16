# AGENTS.md

[한국어](AGENTS.ko.md)

> This project was built 100% by AI.

## Common documentation rules

- This document is the source for common documentation rules across projects.
- Other projects link here from `AGENTS.ko.md` and `AGENTS.md` and keep only project-specific rules.
- Do not copy common rules into other projects.
- The Korean link for other projects is `https://github.com/ChewyTofu/muse-local-setup-log/blob/main/AGENTS.ko.md`.
- The English link is `https://github.com/ChewyTofu/muse-local-setup-log/blob/main/AGENTS.md`.
- If the repository or default branch changes, first verify that these addresses match the actual remote.

- Related Markdown documents include the note `> This project was built 100% by AI.`
- Korean documents are the source of truth.
- `AGENTS.ko.md` is the source and `AGENTS.md` is the English version.
- Always keep `AGENTS.ko.md` and `AGENTS.md` at the repository root.
- Even when a fork README lives in `.github/`, AGENTS stays at the root, not in `.github/`.
- Korean and English documents link to each other at the top.
- Keep blank lines between the title, the language link, and the AI note.
- Polish the Korean document first, then match the English document to it.
- Do not defer the English version to later.
- If the user is editing the Korean document themself, do not write to the file.
- Put proposed wording in chat instead.
- Wrap lines only after a sentence ends.
- Split long sentences into separate sentences instead of breaking them in the middle.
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

## Repository locations

The local paths below are their locations on this PC.
Check the actual path on another PC.
Only `Unreal-Notes` is under the main account folder, so the restricted `Muse` account may have different access to it.

| Repository | Local path | GitHub |
| --- | --- | --- |
| Windows-MCP | `C:\Users\Muse\Desktop\Muse Work\Windows-MCP` | [ChewyTofu/Windows-MCP](https://github.com/ChewyTofu/Windows-MCP) |
| rider-mcp-bridge | `C:\Users\Muse\Desktop\Muse Work\Rider\rider-mcp-bridge` | [ChewyTofu/rider-mcp-bridge](https://github.com/ChewyTofu/rider-mcp-bridge) |
| muse-local-setup-log | `C:\Users\Muse\Desktop\Muse Work\muse-local-setup-log` | [ChewyTofu/muse-local-setup-log](https://github.com/ChewyTofu/muse-local-setup-log) |
| Unreal-Notes | `C:\Users\chewy_tofu\Desktop\Unreal-Notes` | [ChewyTofu/Unreal-Notes](https://github.com/ChewyTofu/Unreal-Notes) |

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
  The common documentation rules, plus this repository's structure and verification rules.
README.ko.md / README.md
  The repository introduction and the full document index.
GenDocs/local-connection-log.ko.md / .md
  The Tailscale, restricted-account Windows MCP, and Rider MCP connection log.
GenDocs/muse-tools-log.ko.md / .md
  The Muse tool functions and namespaces confirmed on 2026-12-15.
GenDocs/muse-connectors-log.ko.md / .md
  The system app connectors and pricing classification confirmed on 2026-12-15.
  Custom connectors are not included in this list.
GenDocs/troubleshooting/rider-troubleshooting.ko.md / .md
  Rider Markdown inspection, how MCP inspection results differ, and window-capture cautions.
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
- Follow [Rider Troubleshooting](GenDocs/troubleshooting/rider-troubleshooting.md) for diagnosis and procedure.
- Distinguish the actual account, instance, and project when verifying.
- Report the verified scope and the unverified scope separately.
- If Rider was not actually opened, do not claim that a Rider inspection was done.

## Verification checklist

Check the following before changing documents or committing.

- [ ] I checked `git status` for the user's uncommitted changes before starting.
- [ ] I did not overwrite or revert the user's changes.
- [ ] I edited the Korean document first and matched the English headings, sections, counts, and links to it.
- [ ] Every Markdown document starts with a title, the other-language link, and the exact AI note, separated by blank lines.
- [ ] Every relative link points to a file that exists.
- [ ] No local absolute path such as `/opt/...` or `C:\...` is used as a link target.
- [ ] The README links every `GenDocs/` document and AGENTS, with none missing.
- [ ] Every Markdown document is registered exactly once in the `.slnx`.
- [ ] Each `.slnx` folder matches the actual path, and every registered path exists.
- [ ] No old filename, moved path, or deleted document name remains anywhere in the documents.
- [ ] The dates, total counts, and per-group count sums in the tools and connectors documents match in Korean and English.
- [ ] No secret auth key, token, or password is present in the documents or logs.
- [ ] The paths in the local-path table actually exist on this PC.
- [ ] If a Rider inspection was done, the file was open and the Problems window File tab pointed to that file.
- [ ] If no Rider inspection was done, that scope is reported as unverified.
- [ ] After committing, I checked and reported the hash, ahead/behind state, and whether it was pushed.

## Git

- Do not put secret values in documents, chat, or logs.
- Before committing, verify that relative links and `.slnx` paths exist.
- If the repository folder owner differs from the account running git, a `dubious ownership` error can occur.
- In that case, do not change the global config.
- Attach `git -c safe.directory=<repository path>` to each command instead.
- Before committing, verify that the author name and email are configured.
- Do not change the global git config on your own.
- Amending a commit that is already on the remote makes the branch diverge and requires a force push.
- Amend only when instructed, and report that result.
- The user reviews and pushes themself.
