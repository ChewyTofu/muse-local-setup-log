# Hash ID Tool

[한국어](hash-id.ko.md)

> This project was built 100% by AI.

> Audience: this document is for agents.

A tool that points at sections and repeated strings in agent documents with a 6-character hash.
Its purpose is letting the agent read only the section it needs instead of a whole document, and catching Korean/English synchronization gaps mechanically.
The original document is JSON.
It holds `order`, the list of section hashes in document order, and `sections`, section content keyed by hash; the clean hash-free markdown humans read is rendered (output) from it.

## Notation [4d83f3]

- A hash attaches to the whole section, not to the heading.
  The heading only represents that section.
- In the JSON original, a section hash is a key of `sections`.
  There is no hash written at the end of a heading.
  The legacy markdown heading-end `[hash]` is accepted as conversion input only and never produced.
- String replacement (define) inside the body is written `[[h:hash]]`.
  The `h:` prefix avoids colliding with the common wiki-link `[[ ]]` notation.
  The legacy `[[hash]]` form is also accepted as input only and never produced.
- A hash is a random value assigned once and never changed.
  It is not a content hash, so editing the text does not change the value.
- There are no separate order names.
  Section order is kept as the hash list in the JSON original's `order`.
  Moving a section keeps its hash and changes only `order`.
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
- The registry `section` table maps a hash to repository, document, format (`json` or legacy `markdown`), line, line count, and character count.
  For a JSON document, the line is the position inside `order`.
  Repository name, document name, and section title are also written as `define` hashes, not raw strings.
- The registry `order` list holds section hashes in document order.
- Registry files are not edited by hand.
  When documents change, the tool regenerates them.

## Order of Use [8df298]

The tool original is the `src/HashId` module in the WindowsMcpCs repository, called as the server tool `HashId`.
The commands are `update`, `check`, `new-id`, `get`, `define`, `expand`, `substitute`, `assign`, `convert`, and `render`.
Read commands (`check`, `get`, `expand`, `new-id`, `render`) need no permission setting, and write commands follow the `FileSystem.write` authorization rule because they are a subset of filesystem writes.
`convert` turns markdown into the JSON original (`*.hash.json`), and `render` outputs clean hash-free markdown from the JSON original.
`assign` is `convert` with fresh hashes for every section.
The registry location is set in `[hash_id] registry_root` in the config, and the `registry_root` call argument can override it.
The tool's own description is the original for command details.

1. When a new hash is needed, the tool checks all existing `define` and `section` entries and picks a non-duplicate value.
2. Converting markdown with `convert` produces the JSON original with a hash per section.
   Convert the Korean version first and pass its JSON with `--pair` when converting the English version, so the same section shares one hash.
   With `--substitute`, define strings are also replaced by `[[h:hash]]`.
3. After editing documents, the tool regenerates the registry files.
   Line and character counts update automatically then.
4. Before committing, the tool checks duplicate hashes, Korean/English synchronization gaps, unknown references, stale registries, and hashes in user documents.
5. The agent gives the tool one hash and receives the section body or defined string.
6. Converting strings to hashes and expanding hashes back to the original strings are both the tool's job.
   Outputting clean hash-free markdown from the JSON original is `render`.

## Scope [a69362]

- The documents carrying hashes now are this document and its Korean version, in the legacy markdown form.
- Real documents have not been converted to JSON yet.
  Conversion happens in the stage after push.
- `convert` refuses user documents.
- The Korean and English versions of one section share the same hash.
  A hash present on only one side is a synchronization gap.
- Sections without hashes do not enter the registry, so missing the tool never blocks reading documents.

## Verification [54dd18]

- Tests cover markdown-to-JSON-to-markdown round-trip identity, Korean/English shared hashes via `--pair`, `[[h:hash]]` substitution and expansion, registry generation, check, and section lookup over JSON documents, and user-document conversion refusal.
- Running registry generation and check against the real four repositories is the current state.
- Documents without an audience marker are skipped during check and their count is reported.
  Skipped documents are not hash targets.
