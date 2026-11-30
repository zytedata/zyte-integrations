---
type: Integration
title: "Cursor"
description: "Cursor integration: what ships and what has been verified."
tags: [integrations, cursor]
sources:
  - id: cursor
    resource: https://cursor.com/docs/mcp
    title: "Cursor MCP docs"
  - id: cursorlink
    resource: https://cursor.com/docs/mcp/install-links
    title: "Cursor install links"
  - id: cursorrules
    resource: https://cursor.com/docs/context/rules
    title: "Cursor rules"
generated: { by: "human:angel-mzurdo", at: "2026-11-30T18:00:00Z" }
stale_after: "2027-03-01"
---

| Field | Value |
|---|---|
| Ships | hosts/cursor/mcp.json (url), install link, rules/zyte.mdc |
| Source tag | `cursor@0.1.0` |
| Verification | Docs only (Cursor not available to the tester). Install link payload matches Cursor's documented example (inner server object). Cursor documents OAuth with dynamic client registration. |
| Tickets | IOS-5, IOS-58, IOS-59, IOS-60 |
