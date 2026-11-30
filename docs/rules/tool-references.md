---
type: Rule
title: "Tool references"
description: "Shipped text may name only tools in the default toolsets."
tags: [rules, tools]
generated: { by: "human:angel-mzurdo", at: "2026-11-30T18:00:00Z" }
---

# Rule

Every backticked snake_case word in a `.md`, `.mdc` or `.toml` file inside an integration must be a tool in `tools/snapshot.json` or be listed in that integration's `identifiers`.

# Why

- Agentic tools are opt-in; naming them in shipped guidance makes agents call tools they do not have.
- Renamed tools are caught when the snapshot is refreshed and CI re-runs.

# Limits

The snapshot reflects git main of the gateway and tool repos, not what production serves (promotion happens in the schema registry). Refresh after every tool release.
