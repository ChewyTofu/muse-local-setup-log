<!-- h:0931de -->
# Hash ID Tool

[한국어](hash-id.ko.md)

> This project was built 100% by AI.

> Audience: this document is for agents.

A tool that points at sections and repeated strings in all managed documents with a 6-character hash.
Its purpose is letting the agent read only the section it needs instead of a whole document, and catching Korean/English synchronization gaps mechanically.
The original document is JSON.
It holds `order`, the list of section hashes in document order, and `sections`, section content keyed by hash; the markdown humans read and edit is rendered (output) from it.

<!-- h:4d83f3 -->
## Notation

- Sections are split by heading.
  Each heading line starts a new section, and the body up to the next heading belongs to that section.
  A # line inside a code block is not a heading, and content before the first heading becomes a section with no heading.
- A hash attaches to the whole section, not to the heading.
  The heading only represents that section.
- In the JSON original, a section hash is a key of `sections`.
  In markdown it is written as a `<!-- h:hash -->` comment on the line immediately before the heading.
  It is not attached to the heading text, so GitHub heading anchors stay clean, and editing the title keeps the hash.
  A heading-less first section uses the same standalone comment line.
  Convert strips this notation from title and body and keeps only the hash, so repeated round-trips never accumulate notation.
- String replacement (define) inside the body is written `[[h:hash]]` and stays visible as the hash in rendered markdown.
  The original string is not expanded into the markdown; look it up in the registry or with `get`/`expand`.
  The `h:` prefix avoids colliding with the common wiki-link `[[ ]]` notation.
  Notation inside code blocks and inline code is not notation.
- A hash is a random value assigned once and never changed.
  It is not a content hash, so editing the text does not change the value.
- There are no separate order names.
  Section order is kept as the hash list in the JSON original's `order`.
  Moving a section keeps its hash and changes only `order`.
- Every managed document, user documents included, carries section hashes.
  The copyable code blocks in the soul/memory templates are never polluted with hash notation.

<!-- h:e3a978 -->
## Registry Files

Hash files live only in the muse-local-setup-log repository.
Folders are split per repository, then again into agent and user.

```text
hash-registry/
  config.json
  WindowsMcpCs/agent/registry.json
  WindowsMcpCs/user/registry.json
  rider-mcp-bridge/agent/registry.json
  rider-mcp-bridge/user/registry.json
  muse-local-setup-log/agent/registry.json
  muse-local-setup-log/user/registry.json
  Unreal-Notes/agent/registry.json
  Unreal-Notes/user/registry.json
```

- `config.json` is editable configuration mapping repository names to actual root paths.
  Paths are not baked into code; they come from this file.
  When a folder moves, update the repository location table in muse-local-setup-log/AGENTS.md and this file together.
- A registry file caches the repository and file location corresponding to each existing hash value.
- The registry `section` table records, per hash, only the repository name and document file path (relative to that repository root) as plain values.
  Title and body live in the document itself and are not copied into the registry.
  The location is never an indirect `define` hash reference.
  `get` uses this cache to open the document and return the section title and body.
- The registry `define` table maps a hash to a body substitution string.
  Only symbolic values that are reused in many places and should change in one place, such as a repository location, qualify as defines.
  Ordinary document paths and titles are never defines; write them out in the body.
- Registry files are not edited by hand.
  When documents change, the tool regenerates them.

<!-- h:8df298 -->
## Order of Use

The tool original is the `src/HashId` module in the WindowsMcpCs repository, called as the server tool `HashId`.
The commands are `update`, `check`, `new-id`, `get`, `define`, `expand`, `substitute`, `assign`, `convert`, and `render`.
Read commands (`check`, `get`, `expand`, `new-id`, `render`) need no permission setting, and write commands follow the `FileSystem.write` authorization rule because they are a subset of filesystem writes.
`convert` turns markdown into the JSON original (`*.hash.json`), and `render` outputs markdown with heading hash comments from the JSON original.
`assign` is `convert` with fresh hashes for every section.
The registry location is set in `[hash_id] registry_root` in the config, and the `registry_root` call argument can override it.
The tool's own description is the original for command details.

1. When a new hash is needed, the tool checks all existing `define` and `section` entries and picks a non-duplicate value.
2. Converting markdown with `convert` produces the JSON original with a hash per section.
   Convert the Korean version first and pass its JSON with `--pair` when converting the English version, so the same section shares one hash.
   With `--substitute`, define strings are also replaced by `[[h:hash]]`.
3. After editing documents, the tool regenerates the registry files.
   File locations update automatically then.
4. Before committing, the tool checks duplicate hashes, empty sections with no body, Korean/English synchronization gaps, unknown hash references, markdown/JSON hash mismatches, and stale registries.
5. The agent gives the tool one hash and receives the section body or defined string.
6. Converting strings to hashes and expanding hashes back to the original strings are both the tool's job.
   Outputting markdown with heading hash comments from the JSON original is `render`.

<!-- h:a69362 -->
## Scope

- Every markdown document in the four managed repositories has been converted to a hash JSON original.
- Folder structure separates agent documents under `GenDocs/Agent/` from user documents under `GenDocs/User/`.
  Root `AGENTS` entry points and `README` locations stay in place.
- User documents are also `convert` targets.
- The Korean and English versions of one section share the same hash.
  A hash present on only one side is a synchronization gap.
- Sections without hashes do not enter the registry, so missing the tool never blocks reading documents.

<!-- h:54dd18 -->
## Verification

- Tests cover markdown-to-JSON-to-markdown round-trip identity, hash retention when a title changes, notation never entering title or body, Korean/English shared hashes via `--pair`, `[[h:hash]]` substitution and unknown-reference check, notation inside code being ignored, registry location cache, body return, unknown-hash error, registry regeneration, empty-section check, and user-document conversion.
- Running registry generation and check against the real four repositories is the current state.
- Documents without an audience marker are skipped during check and their count is reported.
  Skipped documents are not hash targets.
