# Connecting Muse to a Local PC

[한국어](local-connection-log.ko.md)

> This project was built 100% by AI.

> Audience: this document is for agents.

A log of how [Muse](https://muse.ai) (Meta's personal AI agent) was connected to a local Windows PC for development collaboration.
The ports and executable names below are the current values confirmed on this PC.
On another PC or a later version, check the actual config and install paths first.
A sentence with a date is a record from when it was checked, not the current procedure.
Commands and procedures without a date are the current procedure, and when they differ from a dated record, the side verified against the actual config and running state wins.

## Overview

Muse runs on its own VM.
To let it work on a local PC, three connections were set up:

1. **Tailscale** — Muse's built-in Tailscale connector joins the VM to the user's tailnet.
   It can therefore reach services on the PC without exposing anything to the public internet.
2. **Windows MCP** — the [WindowsMcpCs](https://github.com/ChewyTofu/WindowsMcpCs) server runs on the PC and gives Muse desktop tools.
   Windows-MCP is the name of the connection and the server, and the implementation repository is WindowsMcpCs.
   It is exposed over HTTPS through Tailscale Serve.
3. **Rider MCP** — JetBrains Rider's built-in MCP Server is extended by [rider-mcp-bridge](https://github.com/ChewyTofu/rider-mcp-bridge).
   It provides build diagnostics and external relay.

## Connection prerequisites

The connection cannot be reproduced from the documents alone.
All of the state below must exist; if any item is missing, the agent does not create it on its own, but reports what is missing and waits for the user to act.

1. The Muse VM is joined to the user's tailnet.
   Joining uses Muse's built-in Tailscale connector, and the agent cannot join on its own from the documents alone.
2. The Windows-MCP server is running as the restricted account `muse`.
   Starting and restarting the server is the user's job.
3. Tailscale Serve relays the Windows-MCP port over HTTPS.
   Serve settings are changed from a main-account terminal.
4. The Serve address and auth key are registered in the agent-side connector through secure entry.
   The auth key value is not written in the documents, so a missing or mismatched key must be registered again through secure entry.
5. If Rider work is needed, Rider is running as the restricted account `muse` and the rider-mcp-bridge plugin is installed.
   Installing the plugin is the user's job.

Once those prerequisites exist, follow the sections below for checks and recovery.

## When the connection itself is missing

When the connection itself is missing, the agent cannot check the PC-side state in the user's place.
Classify first which stage is blocked, and do not state PC-side state that was not checked as if it had been checked.

1. Without the VM home folder helper or a registered connection, the agent cannot create the connection from documents alone.
   Report the missing prerequisites, and the user registers the Serve address and auth key through secure entry.
   Before registration, proceed only as far as copying personality, tone, and the reading gate from the GitHub fallback, and do not start PC work.
2. When tailnet joining or Tailscale Serve is off, the PC cannot be reached, so checking from the main account is the user's job.
   The agent reports only that it could not reach the PC and which stage is blocked.
3. When the Windows-MCP server is off, restarting it as the restricted account `muse` is the user's job.
   The agent does not start or restart the server on its own.
4. An authentication error can mean a mismatched key, and reissuing it and updating the secure entry are the user's job.
   Never write the key value in chat or in a file.
5. After recovery, verify with a tool listing and one read-only call.
   Before settling the local documents as the copy source, do the freshness comparison in A-2 of muse-local-setup-log/AGENTS.md.

## Windows MCP with limited permissions

Windows MCP can run arbitrary commands, so it does not run as the main user account.

A Windows account named `muse`, without administrator rights, was created.
Add it under **Settings → Accounts → Other users** without a Microsoft account.

Folder ACLs control what the `muse` account can access.

### Useful commands

Check accounts and group membership:

```cmd
net user
net user muse
net localgroup Administrators
whoami
```

Open a terminal as the `muse` account:

```cmd
runas /user:muse cmd
```

Start Windows MCP:

```cmd
windows-mcp-cs serve
```

Run this command in a terminal of the restricted `muse` account.
Running it from the main account makes the server run with main-account permissions and breaks the safety boundary.
In the 2026-12-18 check, the server running as the restricted `muse` account was up as `windows-mcp-cs serve`.
The executable resolves to `windows-mcp-cs.exe` in the WindowsMcpCs Release build folder registered on the `muse` account PATH.
If that folder is not on PATH, the command is not found, so verify the actual path with `where windows-mcp-cs` before running.
Once the server is up, it listens on the port from the config.
In the 2026-12-18 check, it was listening on `0.0.0.0:8000`.

Note that GUI tools that directly manipulate the screen can also drive apps running as the main user.
That can exceed the intended permissions.

Relay the default Windows MCP port through Tailscale.
The 8000 below is the current default.
Verify the actual port in the server config and with `tailscale serve status`:

```cmd
tailscale serve --bg http://127.0.0.1:8000
tailscale serve status
```

Tailscale runs as the main account `chewy_tofu`, so configure Serve and check its status from a main-account terminal.
In the 2026-12-17 check, running `tailscale serve status` as the restricted `muse` account failed with a 401 error saying the main account was already using it.
Do not conclude from that error alone that Serve is off.

Issue an auth key and match it to the agent-side connection through the secure entry.
The agent-side connection registers the Tailscale Serve HTTPS address as the host and sends the auth key as a bearer header.
Check the Serve address with `tailscale serve status`, and never write the key value in documents or chat.
After registering, verify the connection by listing the tools.
The config is `C:\Users\Muse\.windows-mcp\config.toml` in the restricted account's folder.
`windows-mcp-cs auth` saves to `.windows-mcp\config.toml` under the profile of the account that runs it, so run it in a terminal of the restricted `muse` account to write this config.
Running it from the main account saves a separate file in the main account's folder, which does not match the config the server reads.
Run `windows-mcp-cs serve` from the restricted account for the same reason.
Its default config location is also relative to the running account's profile.
Reissue with `--force`, and after changing the key, update the agent-side connection key through the secure entry as well.
Never paste the key in chat.

```cmd
windows-mcp-cs auth
windows-mcp-cs auth --force
```

The server defaults are `streamable-http`, host `0.0.0.0`, port 8000.
Quotes around the host make startup fail, and `localhost` can make Tailscale-relayed access fail the Host check.

As of the 2026-12-16 check, authorization uses `Tool.mode` leaf rules only.
Command execution is also `allow` in the `Development` active mode default, so verify the actual config's active mode and rules before working.
The source for tool usage, call examples, and argument descriptions is the tool descriptions and argument schemas from MCP `tools/list`.
The [WindowsMcpCs](https://github.com/ChewyTofu/WindowsMcpCs) repository documentation is the source for the authorization model, the file-transfer boundary, and why they are built that way.
This document does not copy that feature list.
Follow [Troubleshooting](https://github.com/ChewyTofu/WindowsMcpCs/blob/main/GenDocs/troubleshooting/windows-mcp.md) in the WindowsMcpCs repository for verified window-capture problems.

### When the connection drops: check order

Tool usage and call examples come from the tool descriptions and argument schemas returned by MCP `tools/list`.
This section only records what to check, and in what order, when the connection drops.
Items 2 through 5 below are checked by the user on the PC, and when the connection itself is missing the agent cannot check them in the user's place.

1. List the tools (`tools/list`) from the agent side and classify the result.
   The first-call example is that single tool listing; when it responds, check with one read-only call whether the local folder documents can be read.
   Follow the listed tool descriptions and schemas for arguments and do not guess them.
   When the local folder can be read, use it as the original after a freshness comparison; when it fails, proceed only as far as copying from the GitHub fallback and do not start PC work.
   No response points first to the server or the relay being off, and an authentication error points first to a mismatched key.
   Do not settle the cause from a single lookup.
2. Check on the PC whether the Windows-MCP server window is up.
   The server runs as the restricted `muse` account, and the last line of its console log is a clue.
   If there is no server window, a restart is needed.
   Restarting the server is the user's job, so the agent reports that a restart is needed and the evidence for it, and does not restart it on its own.
3. Run `tailscale serve status` in a main-account terminal to check that Serve is on.
   Also check that the proxy target port matches the port in the config.
   A 401 error from running it as the restricted account is not evidence that Serve is off.
4. The config is `C:\Users\Muse\.windows-mcp\config.toml` in the restricted account's folder.
   Check only transport, host, port, excluded tools, the active mode, and whether an auth key is present, and never print the key value.
   Do not rewrite the whole config.
5. Only when authentication errors persist, reissue the key from a restricted-account terminal and update the agent-side connection through the secure entry.
   Never write the key in chat or in a file.
6. After recovery, verify with a tool listing and one read-only call.
   Report the verified scope together with any failed steps.

## Rider connection

The [rider-mcp-bridge](https://github.com/ChewyTofu/rider-mcp-bridge) plugin is used.

Rider runs as the `muse` account:

```cmd
runas /user:muse "rider64.exe"
```

The actual path of `rider64.exe` depends on where Rider is installed, so verify it before running.
Rider profiles are per-account, so plugin installation and related settings must be repeated under that account.

The Rider connection procedure is as follows.

1. Find the state file.
   An example search runs `Get-ChildItem -Path "<verified folder from the dated record below>" -Filter "rider-mcp-bridge-*.txt" | Select-Object -ExpandProperty FullName` with the Windows-MCP `PowerShell` tool.
   When no file is in that folder, search under the work folder with the same file-name pattern again and report the absolute path found.
   The file name is `rider-mcp-bridge-<instance>.txt`, where the `<instance>` part is replaced by the actual value that distinguishes the account and profile.
   For example, a restricted-account instance file looks like `rider-mcp-bridge-muse-<8-character hash>.txt`.
2. Read the `account=`, `pid=`, `port=`, and `project=` lines in the state file.
   Choose the instance whose account and project match the work.
   If `port=stopped`, the relay is off, so do not attempt to connect and report that instead.
3. Verify that the process in the `pid=` line is actually alive.
   Treat a state file whose process is dead as stale and do not use it to connect.
4. Send MCP `initialize` to `http://<tailnet host name>:<relay port>/stream` using the tailnet host name and the `port=` value.
   Ordinary VM networking does not reach the tailnet directly, so from the VM send through the runtime HTTP proxy.
   Proxy port `3130` is the tunnel port set by the Muse runtime, not a value set by the PC or Rider.
   Take the proxy host from the VM environment variable `HTTPS_PROXY` and change only the port to `3130`.
   When `HTTPS_PROXY` is empty or not in `host:port` form, do not invent one; report the proxy as unverified scope.
   The complete `initialize` command is as follows.
   `tunnel_proxy="${HTTPS_PROXY%:*}:3130"; curl --proxy "$tunnel_proxy" --fail-with-body -i -X POST -H "Content-Type: application/json" -H "Accept: application/json, text/event-stream" --data '{"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-03-26","capabilities":{},"clientInfo":{"name":"muse","version":"1.0"}}}' "http://<tailnet host name>:<relay port>/stream"`
   The first request to an address may wait for approval.
   The approval-waiting sign is the command stopped with no response while a user approval request is showing.
   In that state, do not claim a timeout or send the same command again; wait until the user approves or declines.
   Approval waiting has no arbitrarily set time limit, so do not give up or retry merely because it takes long.
   When approval finishes, judge from the response of the stopped command; when it is declined or the response ends in failure, report that result.
   Replace `<tailnet host name>` and `<relay port>` with the actual values.
   Read the host name by running `tailscale status` in the VM terminal.
   Device lines have the form `<name>\t<IP>`.
   The PC device line is the one whose device name matches the first name part of the registered Windows-MCP connection host.
   Confirm the registered connection host from the `api_hosts` value in `~/workspace/custom-connectors/custom.windows-mcp/CONNECTOR.md` in the VM home folder.
   When that file or value is missing, report all device lines from `tailscale status` and do not guess.
   For example, when the connection host has the form `<name>.tail<...>.ts.net`, pick the device line with the same `<name>`.
   When no such line exists or several do, report the names with their IPs and do not guess.
   Verify the relay port from the state file, and hardcode neither.
   When that command cannot be used in the VM, do not guess the host name; report it as unverified scope.
   The request is an HTTP POST with headers `Content-Type: application/json` and `Accept: application/json, text/event-stream`.
   An example body is `{"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {"protocolVersion": "2025-03-26", "capabilities": {}, "clientInfo": {"name": "muse", "version": "1.0"}}}`.
   When the response headers carry a session identifier (`Mcp-Session-Id`), attach it unchanged to later request headers.
   Then send the body `{"jsonrpc": "2.0", "method": "notifications/initialized"}` to the same address.
5. If `initialize` succeeds, list the tools at the same address to verify it actually responds.
   An example tool-listing body is `{"jsonrpc": "2.0", "id": 2, "method": "tools/list", "params": {}}`.
   If the session expires or fails, do not reuse the old session; connect again from step 4.
6. If the connection fails, check in order whether the state file exists, whether the relay is on, and which account Rider runs as, and report that.
   Installing the plugin and restarting Rider are the user's job, so the agent does not do them on its own.

Two Rider instances are distinguished by the per-instance state file `rider-mcp-bridge-<instance>.txt`.
The state file is created in the Signal folder set in the MCP Bridge tool window.
In the 2026-12-16 check, both instances' state files were in `C:\Users\Muse\Desktop\Muse Work`.
If the Signal folder setting changes, the location changes too, so search that setting and the work folder by filename pattern when no file is found.
Use the state file's `account=` line to distinguish the main account from the restricted account.
Verify that the process in the `pid=` line is actually alive.
The `project=` lines list the projects open in that instance.
The `port=` line is the relay port, and `port=stopped` means the relay is off.
The relay port can change between runs, so fetch the actual value from the state file instead of hardcoding it.
The internal MCP endpoint is also fetched from Rider by the plugin instead of being hardcoded.

### Dated live-check records

The records below are the state at check time, not the current procedure.

In the 2026-12-16 check, the connection was verified from the VM by sending MCP `initialize` with the tailnet host name confirmed from Tailscale status and the relay port from the state file.
In the 2026-12-17 live check, the new Windows-MCP tool descriptions were reflected in `tools/list` and `Batch` worked.
Desktop control was released as soon as the outer call ended.
rider-mcp-bridge 1.0.1 also returned 133 tools live and `batch_call` worked.
The Windows-MCP `Terminal` visible window was also checked live the same day.
`window_mode` `mirror` is a one-way display window, while `interactive` is the real cmd.exe window, so the person can type directly and agent commands, output, and errors appear in both the window and the session buffer.
`whoami` in the session confirmed it runs as the restricted `muse` account.
Permissions were also checked for a start folder of `C:\Windows\System32`.
That account has read and execute only, so creating a file was denied and it cannot modify or delete existing system files.

### Read as current procedure

The host name is this PC's tailnet name, so verify the actual name from Tailscale status on another PC.
After connecting, verify with a tool list lookup that it actually responds.
If the session expires, do not reuse the old session and connect again from the start.
The source for plugin tool usage, call examples, and argument descriptions is the tool descriptions and argument schemas from MCP `tools/list`.
The [rider-mcp-bridge](https://github.com/ChewyTofu/rider-mcp-bridge) repository documentation is the source for why the plugin was built, its boundaries, and its recovery steps.
The dated live checks above record that the connection worked; each repository's documentation is the source for its feature list.
