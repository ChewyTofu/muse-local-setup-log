<!-- h:377383 -->
# Rider Troubleshooting

[한국어](rider-troubleshooting.ko.md)

> This project was built 100% by AI.

> Audience: this document is for agents.

This document contains only causes and workarounds for verified problems.
Follow [Rider and MCP in the agent rules](../../../AGENTS.md#rider-and-mcp) for the update criteria.

<!-- h:5843e1 -->
## Markdown document inspection

To inspect a documentation-only folder in Rider, create an empty `.slnx` solution and explicitly register each Markdown file.
Follow [Common documentation rules in the agent rules](../../../AGENTS.md#common-documentation-rules) for the registration folder rule.
The `**/*.md` wildcard was tested, but Rider did not include the files in the solution.

Rider's bundled Markdown plugin checks links, heading anchors, tables, list numbering, and similar issues.
If a file is not included in the solution, `lint_files` returns `File is not included in any project of the current solution`.

<!-- h:f6a134 -->
## MCP inspection results

In a test on 2026-12-16, a file contained broken links, heading anchors, link labels, a table, and list numbering.
It showed problems in Rider's Problems window.
However, `lint_files`, `get_file_problems`, and `get_project_problems` returned empty results.
The editor inspections work, but these MCP tools do not return the Markdown inspection results.

Instead, open the file in the editor and read `Problems View` with `rider_tool_window` to retrieve the Problems window entries.
The window ID is `Problems View`, not `Problems`.
The file must be open, and the File tab in the Problems window must point to that file.

<!-- h:9e9388 -->
## Reformatting and reading the Problems window

Verified on 2026-12-16 in the Rider instance running as the `muse` account.

- The required argument of `reformat_file` is `files`, an array of strings, not `filePath`.
  Calling it with `filePath` fails because `files` is missing.
- Even with correct `files` and `rootFolder` values, the call fails with `Requested files are not part of the current solution or cannot be reformatted` when the document files do not belong to the current solution.
  The same error occurred with the `muse-local-setup-log` folder open.
  Do not report formatting as applied when this error occurs.
  Reformatting directly in the editor worked, but a successful MCP `reformat_file` call has not been verified yet.
- `rootFolder` must match a project that is currently open.
  If the open projects change, calls with the previous `rootFolder` fail to find the project.
  Check the `project=` lines in the state file before calling.
- Reading the Problems window immediately after opening a file can show only `loading…`.
  Wait for the inspection to finish, then read it again.
  In the 2026-12-16 check, waiting about 2.5 seconds after opening a file made the entries visible.
- Opening a file with `open_file_in_editor` alone may not start the Problems window inspection.
  In the 2026-12-16 check, a broken link and a misaligned table were added to the registered Windows-MCP and muse-local-setup-log checklists, and the File tab of the Problems window stayed empty after `open_file_in_editor`.
  Opening the same files with `open_at_line`, waiting, and then reading showed `Cannot resolve file` and `Table is not correctly formatted`.
  `open_at_line` is a tool from this plugin, so when several projects are open, pass both `rootFolder` and `targetProjectPath`.
  `rootFolder` is the argument the built-in MCP routing uses to determine the target project, and `targetProjectPath` is the argument the plugin uses to pick the target project inside it.
  Passing only one of them returns an error response asking to specify the project.
  On 2026-12-16, `list_solution_configurations` was confirmed to need both the same way.
  Before treating an empty result as no problems, first check that a control file with a broken link is actually caught.
- Follow [Verification and reporting in the work rules](../work-rules.md#verification-and-reporting) for failure reporting.
