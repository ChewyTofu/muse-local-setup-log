# Connecting Muse to a Local PC

[한국어](local-connection-log.ko.md)

> This project was built 100% by AI.

> Audience: this document is for agents.

A log of how [Muse](https://muse.ai) (Meta's personal AI agent) was connected to a local Windows PC for development collaboration.
The ports and executable names below are the current values confirmed on this PC.
On another PC or a later version, check the actual config and install paths first.

## Overview

Muse runs on its own VM. To let it work on a local PC, three connections were set up:

1. **Tailscale** — Muse's built-in Tailscale connector joins the VM to the user's tailnet.
   It can therefore reach services on the PC without exposing anything to the public internet.
2. **Windows MCP** — [Windows-MCP](https://github.com/ChewyTofu/Windows-MCP) runs on the PC and gives Muse desktop tools.
   It is exposed over HTTPS through Tailscale Serve.
3. **Rider MCP** — JetBrains Rider's built-in MCP Server is extended by [rider-mcp-bridge](https://github.com/ChewyTofu/rider-mcp-bridge).
   It provides build diagnostics and external relay.

## Windows MCP with limited permissions

Windows MCP can run arbitrary commands, so it does not run as the main user account.

A Windows account named `Muse`, without administrator rights, was created.
Add it under **Settings → Accounts → Other users** without a Microsoft account.

Folder ACLs control what the `Muse` account can access.

### Useful commands

Check accounts and group membership:

```cmd
net user
net user Muse
net localgroup Administrators
whoami
```

Open a terminal as the `Muse` account:

```cmd
runas /user:Muse cmd
```

Start Windows MCP:

```cmd
windows-mcp.exe serve
```

Note that GUI tools that directly manipulate the screen can also drive apps running as the main user.
That can exceed the intended permissions.

Relay the default Windows MCP port through Tailscale.
The 8000 below is the current default.
Verify the actual port in the server config and with `tailscale serve status`:

```cmd
tailscale serve --bg http://127.0.0.1:8000
tailscale serve status
```

Issue an auth key with the following command.
It is stored in `.windows-mcp\config.toml` under the user profile by default.
Reissue with `--force`, and after changing the key, update the agent-side connection key through the secure entry as well.
Never paste the key in chat.
The agent-side connection registers the Tailscale Serve HTTPS address as the host and sends the auth key as a bearer header.
Check the Serve address with `tailscale serve status`, and never write the key value in documents or chat.
After registering, verify the connection by listing the tools.

```cmd
windows-mcp auth
windows-mcp auth --force
```

The server defaults are `streamable-http`, host `0.0.0.0`, port 8000.
Quotes around the host make startup fail, and `localhost` can make Tailscale-relayed access fail the Host check.

As of the 2026-12-16 check, authorization uses `Tool.mode` leaf rules only.
Command execution is also `allow` in the `Development` active mode default, so verify the actual config's active mode and rules before working.
The source for the tool list, authorization model, file transfer, and terminal usage is the [Windows-MCP](https://github.com/ChewyTofu/Windows-MCP) repository documentation.
This document does not copy that feature list.
Follow [Troubleshooting](https://github.com/ChewyTofu/Windows-MCP/blob/main/.github/GenDocs/troubleshooting/windows-mcp.md) in the Windows-MCP repository for verified window-capture problems.

## Rider connection

The [rider-mcp-bridge](https://github.com/ChewyTofu/rider-mcp-bridge) plugin is used.

Rider runs as the `Muse` account:

```cmd
runas /user:Muse "rider64.exe"
```

The actual path of `rider64.exe` depends on where Rider is installed, so verify it before running.
Rider profiles are per-account, so plugin installation and related settings must be repeated under that account.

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

In the 2026-12-16 check, the connection was verified from the VM by sending MCP `initialize` to `http://pc:<relay port>/stream` with the tailnet host name `pc` and the relay port from the state file.
The host name is this PC's tailnet name, so verify the actual name from Tailscale status on another PC.
After `initialize`, send `notifications/initialized` and attach the session ID from the response to later request headers.
After connecting, verify that `tools/list` returns the tool list.
If the session expires and returns 404, start again from `initialize`.
The source for the plugin tool list and usage is the [rider-mcp-bridge](https://github.com/ChewyTofu/rider-mcp-bridge) repository documentation.
This document does not copy that feature list or version.
