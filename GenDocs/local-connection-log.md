# Connecting Muse to a Local PC

[한국어](local-connection-log.ko.md)

> This project was built 100% by AI.

A log of how [Muse](https://muse.ai) (Meta's personal AI agent) was connected to a local Windows PC for development collaboration.
The ports and executable names below are the current values confirmed on this PC.
On another PC or a later version, check the actual config and install paths first.
For usage of the connected repositories, refer to each local repository's documents first.
Before a push, or while local is ahead, the GitHub documents may be stale.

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

```cmd
windows-mcp auth
windows-mcp auth --force
```

The server defaults are `streamable-http`, host `0.0.0.0`, port 8000.
Quotes around the host make startup fail, and `localhost` can make Tailscale-relayed access fail the Host check.

Authorization now uses `Tool.mode` leaf rules only.
A fresh config contains the safe `Default` preset.
It also contains an active `Development` mode extending that preset, with every `FileSystem.*` leaf allowed.
Command execution uses one unified permission.
`Terminal.start` and `Terminal.send` follow the `PowerShell` rule.
`Terminal.read`, `Terminal.status`, `Terminal.list`, and `Terminal.close` follow separate leaf rules.
In the `Development` default, command execution is also allowed.
An actual config file may still contain old `Terminal.start` and `Terminal.send` rules.
Those rules are merged when the config is saved in the config GUI.

As of 2026-12-16, the following features have been added.

- `Batch` runs several tool calls in order.
  By default it stops at the first failure, and `expect` can check a result.
  `timeout_seconds` bounds the whole batch.
  Authorization applies to each sub-call separately.
- `Terminal` is a persistent terminal where the server holds a cmd or PowerShell session.
  It is operated with `start`, `send`, `read`, `status`, `list`, and `close`.
  The working folder and environment variables persist between calls.
- Binary files are transferred through `/files` on the same server and port.
  No separate transfer server is needed.
- Server console tools and a file log expose the server-side records.
- `Screenshot` can capture a specified window alone even while it is covered.
  A minimized window is logged to the server console and returns an error.
  The `OverflowError` on large window handles was fixed by declaring Win32 pointer-sized types.
  Capture of a small-handle window was verified on the live server.
  Handles above 2^31 were verified by unit tests only.

For later use, see [Windows-MCP](https://github.com/ChewyTofu/Windows-MCP).

## Rider connection

The [rider-mcp-bridge](https://github.com/ChewyTofu/rider-mcp-bridge) plugin is used.

Rider runs as the `Muse` account:

```cmd
runas /user:Muse "rider64.exe"
```

The actual path of `rider64.exe` depends on where Rider is installed, so verify it before running.
Rider profiles are per-account, so plugin installation and related settings must be repeated under that account.

As of 2026-12-16, the plugin has reached 0.3.1.
It can report build diagnostics per project.
It can list solution configurations and target platforms, and switch the active dropdown.
The built-in `build_solution_start` has no configuration argument, so the configuration is switched before building.
`batch_call` calls built-in tools in order and stops at the first failure by default.
It also supports `expect` checks and an overall timeout.
Two Rider instances are distinguished by per-instance state files.
The internal MCP endpoint is fetched from Rider instead of being hardcoded.
For details, see [rider-mcp-bridge](https://github.com/ChewyTofu/rider-mcp-bridge).
