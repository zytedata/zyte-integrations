---
type: Integration
title: "Codex CLI"
description: "Codex CLI integration: what ships and what has been verified."
tags: [integrations, codex]
sources:
  - id: codex
    resource: https://learn.chatgpt.com/docs/extend/mcp?surface=cli
    title: "Codex MCP docs"
generated: { by: "human:angel-mzurdo", at: "2026-11-30T18:00:00Z" }
stale_after: "2027-03-01"
---

| Field | Value |
|---|---|
| Ships | hosts/codex/config.toml (`[mcp_servers.zyte] url`), AGENTS.md |
| Source tag | `codex@0.1.0` |
| Verification | codex-cli 0.167.0, 2026-11-30: `codex mcp login` completed OAuth (client ID metadata document) and `user_info` returned without error. Codex cloud not tested. |
| Tickets | IOS-4, IOS-53, IOS-54 |
