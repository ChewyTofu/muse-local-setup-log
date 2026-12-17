# Hash ID Tool

[한국어](hash-id.ko.md)

> This project was built 100% by AI.

> Audience: this document is for agents.

A tool that points at sections and repeated strings in agent documents with a 6-character hash.
Its purpose is letting the agent read only the section it needs instead of a whole document, and catching Korean/English synchronization gaps mechanically.
The original document is the hash-substituted form, and the clean hash-free document humans read is output from it.

## Notation [4d83f3]

- A hash attaches to the whole section, not to the heading.
  The heading only represents that section.
- Writing the hash in single brackets at the end of the heading is not an original rule; it is only the current implementation's display method.
  How hashes are displayed in converted documents is not decided yet.
- References and string replacements currently use a hash in double brackets.
  However, `[[ ]]` notation is common and can collide with existing document notation.
  Whether to allow only this notation and how to avoid collisions is still undecided.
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
- The registry `define` table maps a hash to a string.
  Repeated long names are referenced by hash instead of copied as strings.
- The registry `section` table maps a hash to repository, document, line, line count, and character count.
  Repository name, document name, and section title are also written as `define` hashes, not raw strings.
- The registry `order` list holds section hashes in document order.
- Registry files are not edited by hand.
  When documents change, the tool regenerates them.

## Order of Use [8df298]

The tool original is the `src/HashId` module in the WindowsMcpCs repository, called as the server tool `HashId`.
The commands are `update`, `check`, `new-id`, `get`, `define`, `expand`, `substitute`, and `assign`.
Read commands (`check`, `get`, `expand`, `new-id`) need no permission setting, and write commands follow the `FileSystem.write` authorization rule because they are a subset of filesystem writes.
The registry location is set in `[hash_id] registry_root` in the config, and the `registry_root` call argument can override it.
The tool's own description is the original for command details.

1. When a new hash is needed, the tool checks all existing `define` and `section` entries and picks a non-duplicate value.
2. For sections without hashes, the tool attaches a hash. The display position is the current implementation method, not a rule.
3. After editing documents, the tool regenerates the registry files.
   Line and character counts update automatically then.
4. Before committing, the tool checks duplicate hashes, Korean/English synchronization gaps, unknown references, stale registries, and hashes in user documents.
5. The agent gives the tool one hash and receives the section body or defined string.
6. Converting strings to hashes and expanding hashes back to the original strings are both the tool's job.
   The same conversion outputs the clean hash-free document from the hash-substituted original.

## Scope [a69362]

- The documents carrying hashes now are this document and its Korean version.
- Other agent documents get hashes section by section when a reference is needed.
  They are not all converted at once.
- The Korean and English versions of one section share the same hash.
  A hash present on only one side is a synchronization gap.
- Sections without hashes do not enter the registry, so missing the tool never blocks reading documents.

## Verification [54dd18]

- Tests cover duplicate avoidance, registry generation, section lookup, define lookup, string substitution and expansion, synchronization-gap detection, user-document hash detection, duplicate detection, and section hash assignment.
- Running registry generation and check against the real four repositories is the current state.
- Documents without an audience marker are skipped during check and their count is reported.
  Skipped documents are not hash targets.
