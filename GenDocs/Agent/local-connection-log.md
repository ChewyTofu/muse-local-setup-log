<!-- h:7f9346 -->
# Connecting Muse to a Local PC

[한국어](local-connection-log.ko.md)

> This project was built 100% by AI.

> Audience: this document is for agents.

This is the connection [Muse](https://muse.ai) (Meta's personal AI agent)
uses to work on a local Windows PC, and how to run the two clients that call it.
Confirm the host, port, and state-file location from actual values on every run.
Do not use this document's placeholders as-is, and do not hardcode values.

The connection has three parts.

1. **Tailscale** — the Muse VM joins the user's tailnet and reaches services on
   the PC without exposing anything to the public internet.
2. **Windows MCP** — the [WindowsMcpCs](https://github.com/ChewyTofu/WindowsMcpCs)
   server runs under the restricted Windows account `muse` and provides desktop
   tools. Tailscale Serve relays its port over HTTPS.
3. **Rider MCP** — [rider-mcp-bridge](https://github.com/ChewyTofu/rider-mcp-bridge)
   extends Rider's built-in MCP Server, and its relay proxy forwards external
   requests to Rider's local endpoint.

There are two distinct calling paths.
The approved path for the VM-side agent is the registered connection
`custom.windows-mcp` with the VM helper
`~/workspace/custom-connectors/custom.windows-mcp/bin/client.py`.
Its entry order is bootstrap A-1 in
[muse-local-setup-log/AGENTS.md](../../AGENTS.md).
The two C# clients below are a separate path, built and run from each repository.
The default `WindowsMcpClient` credential path is the token in its client
config file, and setting it is the user's job. Inside Muse, an additional
mode receives a connector surrogate instead. Never extract the key from the
server config to feed this client.
The source for per-tool arguments and calling examples is the tool descriptions
and `inputSchema` from the VM helper's and each client's `list-tools`; they are
not copied here.

<!-- h:77eefd -->
## Prerequisites

If any of this state is missing, the agent does not create it on its own; it
reports what is missing and waits for the user.

1. The Muse VM has joined the user's tailnet.
2. The Windows-MCP server is running under the restricted account `muse`, and
   Tailscale Serve relays its port over HTTPS.
   Starting or restarting the server and configuring Serve are the user's job.
3. The Serve address and auth key are registered on the agent side through
   secure entry. Never write the key value in a document, chat, or file.
4. For Rider work, Rider is running under the restricted account `muse`, the
   rider-mcp-bridge plugin is installed, and a project is open.
   Installing the plugin and restarting Rider are the user's job.

Windows MCP can run arbitrary commands, so it never runs under the main user
account. Folder ACLs on the `muse` account are the outer boundary.
The config is `.windows-mcp\config.toml` under the restricted account's home;
the path verified on 2026-12-18 is `C:\Users\Muse\.windows-mcp\config.toml`.
On another PC or account, check the actual home folder first.
The server and `windows-mcp-cs auth` must run in a restricted-account terminal
to read and write that config.
Run from the main account, they see a different config in the main account's
folder.

<!-- h:19f02e -->
## Building the clients

Both clients target `net10.0` and are platform-independent.
Building needs a .NET SDK that can target `net10.0` (10 or newer), and running needs the .NET 10 runtime.
Build from each repository root.

```cmd
dotnet build client\WindowsMcpClient.csproj -c Release
dotnet build client\RiderMcpClient.csproj -c Release
```

The executable lands in each repository's `client\bin\Release\net10.0\`.
The run examples below call it by that path from each repository root.
Do not call it by bare name, since its folder is not assumed to be on PATH.
Off Windows, run the `.dll` in the same folder with `dotnet`.
Both clients default to a 300-second timeout per request; change it with
`--timeout-seconds <seconds>`.

<!-- h:01793c -->
## Running the Windows MCP client

Give the endpoint with `--endpoint`, the `WINDOWS_MCP_ENDPOINT` environment
variable, or a `--config <file>` JSON object (`endpoint`, `token`, `tokenEnv`,
`timeoutSeconds`, `credentialSource`, `museConnectorName`, `museAuthdSocket`,
`proxy`). Without `--config`, `~/.windows-mcp/client.json` is read when it exists.
Remotely it is the Tailscale Serve HTTPS address with `/mcp` appended; on the
same PC it is `http://127.0.0.1:<port from config>/mcp`.
Confirm the actual address and port from the config and `tailscale serve status`.

The default credential path mirrors the server reading `auth_key` from its
config file: the `token` entry of the client config file.
Priority is config-file token first, then the environment token
(default `WINDOWS_MCP_TOKEN`, changed with `--token-env <name>`).
Explicit `--credential-source env` reads only the environment.
Never commit a config file holding a token.
With no token, or a mismatched one, the server returns HTTP 401.
A 401 alone does not mean the server is down.
The additional `--credential-source muse-connector` path works only inside
Muse. It fetches a surrogate from the connector auth socket fresh on every
run and sends it as the Bearer header; the client never sees the real key
and never caches or logs the surrogate.
On 2026-12-18 the client (`net10.0`) was built in the Muse VM with SDK
11.0.101 and verified in this mode against the running server: 22 tools from
`list-tools`, `batch`, and file transfer sha256 match.
Where the VM needs a proxy, pass the Tailscale proxy address with `--proxy <url>`.
The verification record for all authenticated commands, and its scope, is in
the [WindowsMcpCs README client section](https://github.com/ChewyTofu/WindowsMcpCs/blob/main/README.md#client).

```cmd
client\bin\Release\net10.0\WindowsMcpClient.exe --endpoint https://<host>/mcp list-tools
client\bin\Release\net10.0\WindowsMcpClient.exe --endpoint https://<host>/mcp call-tool --name <tool> --arguments-file <arguments.json>
client\bin\Release\net10.0\WindowsMcpClient.exe --endpoint https://<host>/mcp batch --calls-file <calls.json>
client\bin\Release\net10.0\WindowsMcpClient.exe --endpoint https://<host>/mcp upload --local-path <file> --remote-path <path> [--overwrite]
client\bin\Release\net10.0\WindowsMcpClient.exe --endpoint https://<host>/mcp download --remote-path <path> --local-path <file>
client\bin\Release\net10.0\WindowsMcpClient.exe --endpoint https://<host>/mcp upload-many --manifest-file <manifest.json> [--overwrite]
client\bin\Release\net10.0\WindowsMcpClient.exe --endpoint https://<host>/mcp download-many --manifest-file <manifest.json>
```

`batch` calls the server's `Batch` tool; the calls file is a calls array or a
`Batch` arguments object.
Bundle calls that do not depend on earlier results into `batch`.
A bundle-transfer manifest is `[{"local_path": "...", "remote_path": "..."}]`.
Confirm the connection with `list-tools`, then one read-only call.

<!-- h:a09628 -->
## Running the Rider client

First find the state file, `rider-mcp-bridge-<instance>.txt`.
It appears in the Signal folder set in the MCP Bridge tool window; if it is not
there, search under the work folder for the same file-name pattern and report
the absolute path found.
Read the `account=`, `pid=`, `port=`, and `project=` lines, confirm that a
`token=` line exists, and pick the instance whose account and project match
the work.
Do not print the `token=` value.
If the `pid=` process is dead, treat the file as stale and do not use it.
`port=stopped` means the relay is off, so do not attempt a connection.
If there is no state file at all, Rider is off, the plugin is not installed or
activated, or no project is open.
Installing the plugin, starting Rider, and opening a project are the user's
job, so do not guess a port; report what is missing.
If the state file exists but says `port=stopped`, Rider is up and only the
relay is off.
Create the signal file named by the state file's `startSignal=` line in the
same folder as the state file, or press Start in the **MCP Bridge** tool window.
After about 2 seconds, re-read the same state file and check that `port=` is
now a number.
The source for the signal-file procedure is the
[rider-mcp-bridge README usage section](https://github.com/ChewyTofu/rider-mcp-bridge/blob/main/README.md#usage).
If `--project` is not among the `project=` lines, that project is not open in
that instance.
Check another instance's state file, switch to one of the open projects, or ask
the user to open the project.

Give the host with `--host` or the `RIDER_MCP_HOST` environment variable.
On the same PC that is `127.0.0.1`; from another machine it is the actual host
name of the machine running Rider.
Do not guess the host name; confirm it from Tailscale status or the registered
connection information.

```cmd
client\bin\Release\net10.0\RiderMcpClient.exe --state-file <state file> --host <host> --project <project path> list-tools
client\bin\Release\net10.0\RiderMcpClient.exe --state-file <state file> --host <host> --project <project path> call-tool --name <tool> --arguments-file <arguments.json>
client\bin\Release\net10.0\RiderMcpClient.exe --state-file <state file> --host <host> --project <project path> batch-call --calls-file <calls.json>
```

The client reads the relay port, open projects, and auth token from the state
file.
If `--project` is not among the `project=` lines, it stops with an error before
calling.
Instead of a state file, `--port <n>` or `--endpoint <url>` can name the relay
directly.
`batch-call` calls the `batch_call` tool; the calls file is a calls array or a
`batch_call` arguments object.
Bundle calls that do not depend on earlier results into `batch-call`.
The `--project` value fills in `targetProjectPath` when the arguments do not
carry one.
With several projects open, built-in tools may also require `rootFolder` in the
arguments.

The relay requires token authentication.
Each time the proxy starts, it creates a new token and writes it to the
`token=` line of the state file, and the client reads that token from the
state file and sends it automatically as an `Authorization: Bearer` header.
When the token is missing or wrong, the proxy rejects the request with
`401`.
Do not print the token value or write it in documents or logs.
Even so, keep the port and the state file reachable only inside a trusted
network and limit their range with a firewall.

<!-- h:c62ba6 -->
## When the connection drops: check order

1. Run `list-tools` with the client and classify the result.
   If it answers, confirm with one read-only call.
   An auth error points first at a mismatched key; no response points first at
   a stopped server or relay.
   Do not settle the cause from a single lookup.
2. On the PC, check that the Windows-MCP server is up under the restricted
   account `muse`. If it is not, it needs a restart, and restarting is the
   user's job.
3. In a main-account terminal, run `tailscale serve status` and check that
   Serve is on and its proxy target port matches the config port.
   A 401 from running it under the restricted account is not evidence that
   Serve is off.
4. In the config under the restricted account's home (`.windows-mcp\config.toml`),
   check only the transport, host, port, excluded tools, active mode, and
   whether an auth key
   exists. Do not print the key value, and do not rewrite the whole config.
5. On the Rider side, check in order: the state file exists, `port=` is not
   `stopped`, the `pid=` process is alive, and which account Rider runs under.
6. Only if auth errors persist, reissue the key in a restricted-account
   terminal and update the agent-side registration through secure entry.
   After recovery, confirm with `list-tools` and one read-only call, and report
   the checked scope together with any failed step.
