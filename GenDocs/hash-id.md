# Hash ID Tool

[한국어](hash-id.ko.md)

> 이 프로젝트는 100% AI가 만들었습니다.

> Audience: this document is for agents.

A tool that points at sections and repeated strings in agent documents with a 6-character hash.
Its purpose is letting the agent read only the section it needs instead of a whole document, and catching Korean/English synchronization gaps mechanically.
The hash stays visible in the heading line so human reading cost does not grow.

## Notation [4d83f3]

- A section definition is written with single brackets at the end of the heading line.
  For example, a space and six hexadecimal characters in brackets after the title.
- A reference or string replacement is written as a hash in double brackets.
  Bracket count distinguishes definition from reference.
- A hash is a random value assigned once and never changed.
  It is not a content hash, so editing the text does not change the value.
- There are no separate order names.
  Section order is kept as a list of hashes in the registry file.
- User documents carry no hashes.
  User documents exist for humans to read, and the agent does not depend on them.

## Registry Files [e3a978]

Hash files live only in the muse-local-setup-log repository.
Folders are split per repository, then again into agent and user.

```text
hash-registry/
  config.json
  Windows-MCP/agent/registry.json
  Windows-MCP/user/registry.json
  rider-mcp-bridge/agent/registry.json
  rider-mcp-bridge/user/registry.json
  muse-local-setup-log/agent/registry.json
  muse-local-setup-log/user/registry.json
  Unreal-Notes/agent/registry.json
  Unreal-Notes/user/registry.json
```

- `config.json` is editable configuration mapping repository names to actual root paths.
  Paths are not baked into code; they come from this file.
  When a folder moves, only this file changes.
- The registry `define` table maps a hash to a string.
  Repeated long names are referenced by hash instead of copied as strings.
- The registry `section` table maps a hash to repository, document, line, line count, and character count.
  Repository name, document name, and section title are also written as `define` hashes, not raw strings.
- The registry `order` list holds section hashes in document order.
- Registry files are not edited by hand.
  When documents change, the tool regenerates them.

## Order of Use [8df298]

The tool source is `tools/hash_id/hash_id.py` and its tests are `tools/hash_id/test_hash_id.py`.
The tool's own help is the original for command details.

1. When a new hash is needed, the tool checks all existing `define` and `section` entries and picks a non-duplicate value.
2. For agent documents whose headings lack hashes, the tool attaches visible hashes.
3. After editing documents, the tool regenerates the registry files.
   Line and character counts update automatically then.
4. Before committing, the tool checks duplicate hashes, Korean/English synchronization gaps, unknown references, stale registries, and hashes in user documents.
5. The agent gives the tool one hash and receives the section body or defined string.
6. Converting strings to hashes and expanding hashes back to the original strings are both the tool's job.
   The same conversion turns agent documents into human-readable form.

## Scope [a69362]

- The documents carrying hashes now are this document and its Korean version.
- Other agent documents get hashes section by section when a reference is needed.
  They are not all converted at once.
- The Korean and English versions of one section share the same hash.
  A hash present on only one side is a synchronization gap.
- Sections without hashes do not enter the registry, so missing the tool never blocks reading documents.

## Verification [54dd18]

- Tests cover duplicate avoidance, registry generation, section lookup, define lookup, string substitution and expansion, synchronization-gap detection, user-document hash detection, duplicate detection, and heading hash assignment.
- Running registry generation and check against the real four repositories is the current state.
- Documents without an audience marker are skipped during check and their count is reported.
  Skipped documents are not hash targets.
