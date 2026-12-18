<!-- h:a62423 -->
# Muse Local Setup Log

[한국어](README.ko.md)

> This project was built 100% by AI.

> Audience: this document is for users.

Logs and documents about collaborating with [Muse](https://muse.ai) (Meta's personal AI agent).
They cover how it was connected to a local Windows PC and development tools.

<!-- h:9ef647 -->
## At a glance

This repository holds the connections and rules that let Muse work on the user's Windows PC and Rider safely.
A new agent can start by reading only the [agent rules](AGENTS.md).

```mermaid
flowchart LR
    User["User"] --> Muse["Muse agent"]
    Muse -->|"Tailscale"| Win["Windows-MCP<br/>(limited account)"]
    Win --> PC["Windows PC"]
    Muse -->|"per-instance relay"| Rider["Rider + plugin"]
    Rider --> Proj["Projects"]
    Muse --> Rules["Common rules<br/>(this repository)"]
```

- Why a limited account: folder ACLs limit what the agent can reach.
- Why rules in one place: copies in each repository would drift apart.
- Why the user pushes: remote publication happens only after user review.

<!-- h:17f5f2 -->
## Documents

- For agents: [Connecting Muse to a Local PC](GenDocs/Agent/local-connection-log.md)
  It covers Tailscale, Windows MCP with a limited account, and Rider MCP running under that account.
- For users: [Muse Tools Log](GenDocs/User/muse-tools-log.md)
  A snapshot confirmed on 2026-12-15, listing the tool functions Muse can call in a conversation, grouped by namespace.
- For users: [Muse App Connector Catalog](GenDocs/User/muse-connectors-log.md)
  A snapshot confirmed on 2026-12-15, listing the registered app connectors with what each one does and whether it is free or paid.
- For agents: [Rider Troubleshooting](GenDocs/Agent/troubleshooting/rider-troubleshooting.md)
  It records causes and workarounds for verified Rider problems.
- For agents: [Work Rules](GenDocs/Agent/work-rules.md)
  The top-level work rules for agents.
- For agents: [What Belongs in SOUL.md](GenDocs/Agent/soul.md)
  What goes into the character and tone file, and what does not.
- For agents: [What Belongs in MEMORY.md](GenDocs/Agent/memory.md)
  The one-line rule template for the memory loaded into every conversation, and its writing rules.
- For users: [What SOUL and MEMORY Are](GenDocs/User/soul-and-memory.md)
  Why personality and rules are separate, and how templates and copies work.
- For agents: [Hash ID Tool](GenDocs/Agent/hash-id.md)
  A tool that points at agent-document sections by hash so only the needed section is read and Korean/English synchronization is checked.
- For agents: [Verification Checklist](GenDocs/Agent/verification-checklist.md)
  It records what to check before committing.
- For agents: [Agent Rules](AGENTS.md)
  The common documentation rules and the entry point for agents.
