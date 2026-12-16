# Verification Checklist

[한국어](verification-checklist.ko.md)

> This project was built 100% by AI.

Check the following before starting to write documents and before committing.

- [ ] Before starting, I read `AGENTS.md` in `muse-local-setup-log`, the work rules, and the target repository's `AGENTS`.
- [ ] I did not let memory or a summary replace the common documentation rules.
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
- [ ] If I added a new document, I also updated its README description and the AGENTS structure list.
- [ ] Checklist items are written only in the separated document, and AGENTS only links to it.
- [ ] Line breaks come after sentences end, and long sentences are split into separate sentences.
- [ ] The same content is written in only one source document, and other documents link to it.
- [ ] Paths, ports, and addresses are not hardcoded, and recorded actual values state their scope and how to verify them.
- [ ] Lists are not shortened with "etc.".
- [ ] If the user is editing a Korean document directly, I proposed wording in chat instead of writing to the file.
- [ ] I added only document files to the commit, explicitly, without `git add -A`.
- [ ] After committing, I checked and reported the hash, ahead/behind state, and whether it was pushed.
