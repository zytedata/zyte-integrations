---
type: Integration
title: "OpenCode"
description: "OpenCode integration: what ships and what has been verified."
tags: [integrations, opencode]
sources:
  - id: opencode
    resource: https://opencode.ai/docs/mcp-servers/
    title: "OpenCode MCP docs"
generated: { by: "human:angel-mzurdo", at: "2026-11-30T18:00:00Z" }
stale_after: "2027-03-01"
---

| Field | Value |
|---|---|
| Ships | hosts/opencode/opencode.json (`mcp.zyte`, `type: remote`) |
| Source tag | `opencode@0.1.0` |
| Verification | opencode 1.17.1 loaded the config and asked for authentication; sign-in not completed. 1.17.1 rejects the nested `mcp.servers` form shown in current docs. |
| Tickets | IOS-19 |
