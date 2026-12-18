<!-- h:7fdd37 -->
# Verification Checklist

[한국어](verification-checklist.ko.md)

> This project was built 100% by AI.

> Audience: this document is for agents.

This checklist applies to commits that change managed documents in the four local folders WindowsMcpCs, rider-mcp-bridge, muse-local-setup-log, and Unreal-Notes.
Repository-specific items are set additionally by that local folder's checklist.
For a code-only commit, do not apply the document items below; follow the secret, status-check, and explicit-add rules in the Git section of muse-local-setup-log/AGENTS.md.
Skip items that do not apply, and state them as not applicable in the completion report.
Check the following before a commit that changes managed documents.

- [ ] I edited the Korean document first and matched the English headings, sections, counts, and links to it.
- [ ] Every Markdown document starts with a title, the other-language link, and the exact AI note, separated by blank lines.
- [ ] Every managed document states its audience (users or agents) after the AI note, and it matches the document's primary audience.
- [ ] Line breaks come after sentences end, and no line contains two sentences.
- [ ] Table pipes align, and no table formatting warning remains.
- [ ] Every relative link and heading anchor points to a target that exists.
- [ ] No local absolute path such as `/opt/...` or `C:\...` is used as a link target.
- [ ] In a repository that has a README, the README links every `GenDocs/` document and AGENTS, with none missing.
  For WindowsMcpCs, rider-mcp-bridge, and muse-local-setup-log that README is the root `README.md`, and Unreal-Notes intentionally has no README, so this item does not apply there.
- [ ] If I added a new document, I also updated its README description and the AGENTS structure list.
- [ ] Every managed Markdown document is registered exactly once in the `.slnx`.
  Markdown that is not a managed document is outside this item whether registered or not.
- [ ] Each `.slnx` folder matches the actual path, and every registered path exists.
- [ ] No old filename, moved path, or deleted document name remains anywhere in the documents.
- [ ] The same content is written in only one source document, and other documents link to it.
- [ ] The intentionally copied checkpoint path table matches across work-rules and the memory code block, and the polling interval numbers match across the entry document, work-rules, and the memory code block.
- [ ] Root paths match across the repository location table in muse-local-setup-log/AGENTS.md as the source, the entry copy in the memory code block, and the machine-readable copies in `hash-registry/config.json` and `linked-solutions.txt`.
- [ ] Per-tool usage, call examples, and argument descriptions obtainable from MCP `tools/list` are not copied into documents, and only the minimum call form before a connection exists and value names needed for project-specific judgment remain as exceptions.
- [ ] The tools and connectors snapshot documents were not partially updated, and any stale marking was reflected in both Korean and English.
- [ ] The README contains only the introduction and document list, the checklist only pre-commit items, and troubleshooting only causes and workarounds.
- [ ] The dates, total counts, and per-group count sums in the tools and connectors documents match in Korean and English.
- [ ] No secret auth key, token, or password is present in the documents or logs.
- [ ] The paths in the local-path table actually exist on this PC.
- [ ] Paths, ports, and addresses are not hardcoded, and recorded actual values state their scope and how to verify them.
- [ ] Lists are not shortened with "etc.".
- [ ] If a Rider inspection was done, every document was opened in the account and instance where the target project is open, and the Problems window File tab pointed to each file.
- [ ] Rider Problems warnings were fixed, or the basis for treating one as a false positive is stated in the report.
- [ ] If no Rider inspection was done, that scope is reported as unverified.
- [ ] I verified with `git status` and the diff that user changes and unintended files are not in the commit.
- [ ] I added only the intended document files to the commit, explicitly, without `git add -A`.
- [ ] If a document carrying hashes changed, I regenerated the registry files with the hash tool and its check reports 0 problems.
- [ ] Open items that were decided are removed, the decision is recorded in its proper place, and no open-decision wording about it remains in other documents.
