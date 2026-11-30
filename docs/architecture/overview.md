---
type: Architecture
title: "System overview"
description: "Integrations are thin clients of one hosted MCP server; all capability and state live server-side."
tags: [architecture]
generated: { by: "human:angel-mzurdo", at: "2026-11-30T18:00:00Z" }
---

# Layers

| Layer | What | Owner | Repo |
|---|---|---|---|
| Host | Agent or editor: Cursor, Codex, Claude Code, Copilot CLI, OpenCode, Windsurf, Antigravity, Docker | Vendor | - |
| Integration | Config, rules, skills, plugin manifest that point the host at the gateway | IOS squad | zyte-integrations; skills repos |
| Gateway | Auth, toolset filter, metrics, routing | MCP gateway owners | mcp-gateway |
| Tool providers | Scrapy Cloud and agentic tools | MCP gateway owners | zyte-mcp-tools |
| Products | Zyte API, Scrapy Cloud, dash | Product teams | various |

# Principles

1. **Thin clients.** An integration ships configuration and guidance, never business logic. Behaviour changes ship server-side, once, for every host.
2. **One endpoint.** Every integration uses `mcp.zyte.com/v1/mcp` with a `source` tag ([rule](../rules/mcp-url.md)).
3. **Failure stays local.** A broken integration affects only its host's users. Nothing in this repo runs on Zyte infrastructure.
4. **Machine-verified.** Every rule that can be checked is a required CI check ([merge gate](../code/check-integrations.md)).

# Data flow

Host -> HTTPS + OAuth bearer -> gateway (auth, `toolsets` filter, `ToolCallEvent` row) -> built-in Zyte API tools or provider (Scrapy Cloud, agentic) -> product APIs with the caller's credential.
