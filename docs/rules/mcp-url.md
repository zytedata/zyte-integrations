---
type: Rule
title: "MCP URL"
description: "Exact form of every hosted-MCP URL in the repo."
tags: [rules, attribution]
generated: { by: "human:angel-mzurdo", at: "2026-11-30T18:00:00Z" }
---

# Rule

`https` + `mcp.zyte.com/v1/mcp` + exactly one query parameter `source=<name>@<major>.<minor>.<patch>`.

- `<name>` is the integration directory name; version is `integration.json` `version`.
- No `toolsets`, no other parameter, no fragment.
- Outside an integration directory, the form is enforced but name and version are not.
- In prose, write the endpoint without a scheme (`mcp.zyte.com/v1/mcp`) when no tag applies.
- Cursor install links are decoded and checked too.

# Why

Attribution needs the tag; a pinned toolset breaks on rename; a malformed query string fails every call.

Enforced by `scripts/check_integrations.py`.
