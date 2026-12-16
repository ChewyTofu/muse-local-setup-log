# Rider Troubleshooting

[한국어](rider-troubleshooting.ko.md)

> This project was built 100% by AI.

## When to update this document

Update this document when any of the following is actually verified.

- Rider or an MCP tool behaves differently from what this document describes.
  This includes re-checking after a Rider version change or a plugin update.
- The cause of a Rider problem and a workaround for it are newly verified.
- An existing workaround is no longer needed, or the method has changed.
- Markdown inspection tool results change.
  For example, record it if `lint_files` stops returning empty results.
- A new caution is verified for window capture, accounts, or instance distinction.

Do not record one-off errors or unverified guesses.
Record only what was reproduced or directly verified, with the date and the scope that was checked.
Update the Korean document first, then match the English document to it.

## Markdown document inspection

To inspect a documentation-only folder in Rider, create an empty `.slnx` solution and explicitly register each Markdown
file.
Register each file under a folder matching its actual path.
For example, `GenDocs/` documents go under `/GenDocs/`, and repository-root documents go under `/Solution Items/`.
Putting every document under `/Solution Items/` makes Rider hide the actual folders and show only filenames, flattened.
When a new Markdown file is added, its path must also be added to the `.slnx`.
A `**/*.md` wildcard was tested, but Rider did not include the files in the solution.

Rider's bundled Markdown plugin checks links, heading anchors, tables, list numbering, and similar issues.
If a file is not included in the solution, `lint_files` returns
`File is not included in any project of the current solution`.

## MCP inspection results

In a test on 2026-12-16, a file contained broken links, heading anchors, link labels, a table, and list numbering.
It showed problems in Rider's Problems window.
However, `lint_files`, `get_file_problems`, and `get_project_problems` returned empty results.
The editor inspections work, but these MCP tools do not return the Markdown inspection results.

Instead, open the file in the editor and read `Problems View` with `rider_tool_window` to retrieve the Problems window
entries.
The window ID is `Problems View`, not `Problems`.
The file must be open, and the File tab in the Problems window must point to that file.

## Reformatting and reading the Problems window

Verified on 2026-12-16 in the Rider instance running as the `muse` account.

- The required argument of `reformat_file` is `files`, an array of strings, not `filePath`.
  Calling it with `filePath` fails because `files` is missing.
- Even with correct `files` and `rootFolder` values, the call fails with
  `Requested files are not part of the current solution or cannot be reformatted`
  when the document files do not belong to the current solution.
  The same error occurred with the `muse-local-setup-log` folder open.
  Do not report formatting as applied when this error occurs.
  Reformatting directly in the editor worked, but a successful MCP `reformat_file` call has not been verified yet.
- `rootFolder` must match a project that is currently open.
  If the open projects change, calls with the previous `rootFolder` fail to find the project.
  Check the `project=` lines in the state file before calling.
- Reading the Problems window immediately after opening a file can show only `loading…`.
  Wait for the inspection to finish, then read it again.
  In the 2026-12-16 check, waiting about 2.5 seconds after opening a file made the entries visible.
- When a call fails, do not leave it only in the log.
  State the failed tool and its error in the completion report.
  If work continued past a failed step, state that as well.

## Reading headings and sections

Heading lines can be found with `search_regex` using the pattern `^#{1,6} `.
To read a section, find its heading and the next heading, then read only that line range.
A separate section-extraction tool is not required.

## Conversion scope

Rider Markdown inspection does not provide PDF conversion.
Microsoft MarkItDown converts PDF and Office documents to Markdown.
Converting Markdown to PDF requires a separate tool.

## Window capture

When several Rider windows have the same title, do not select a capture target by title alone.
Specify both `window_hwnd` and `pid` for `Screenshot`.
The `OverflowError: int too long to convert` on large window handles was caused by missing Win32 pointer-sized type
declarations.
Declaring those types fixed it, and capture of a small-handle window was verified on the live server.
Handles above 2^31 were verified by unit tests only.
