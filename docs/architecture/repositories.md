---
type: Reference
title: "Repositories"
description: "Every repository involved, its owner and our access."
tags: [architecture, access]
generated: { by: "human:angel-mzurdo", at: "2026-11-30T18:00:00Z" }
stale_after: "2027-03-01"
---

| Repo | Role | Visibility | Our access |
|---|---|---|---|
| zytedata/zyte-integrations | This repo: config-only integrations, docs, merge gate | public, Apache-2.0 | admin |
| zytedata/mcp-gateway | Hosted MCP gateway | private | read |
| zytedata/zyte-mcp-tools | Tool providers and fragments | private | read |
| zytedata/scraping-agent-skills | Source of the four plugin repos | private | read |
| zytedata/claude-skills, codex-skills, copilot-skills, skills | Built plugin output | public, EULA | read |
| zytedata/web-scraping-copilot | VS Code extension issue tracker only | public | read |
| zytedata/zyte-zapier | Zapier app | private | read |
| zytedata/governance | Org repo governance, reusable workflows | private | read, issues |
| docker/mcp-registry | Docker catalog | public | PR only |

Org policy: members cannot create repos or change visibility; an org owner does both through the governance portal.
