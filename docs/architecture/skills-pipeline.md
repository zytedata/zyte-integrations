---
type: System
title: "Skills pipeline"
description: "The four public plugin repos are build outputs of one private repo."
tags: [architecture, skills]
sources:
  - id: sas
    resource: https://github.com/zytedata/scraping-agent-skills
    title: "zytedata/scraping-agent-skills (private)"
  - id: page
    resource: https://www.zyte.com/skills-and-plugins/
    title: "zyte.com skills and plugins page"
generated: { by: "human:angel-mzurdo", at: "2026-11-30T18:00:00Z" }
stale_after: "2027-03-01"
---

# Flow

`zytedata/scraping-agent-skills` (private) -> `scripts/build.py` renders per-harness output -> `push.yml` on tag pushes to the public repos.

| Harness | Public repo | Install |
|---|---|---|
| `claude_code` | claude-skills | `claude plugin marketplace add zytedata/claude-skills` |
| `codex_cli` | codex-skills | `codex plugin marketplace add zytedata/codex-skills` |
| `copilot_cli` | copilot-skills | `copilot plugin marketplace add zytedata/copilot-skills` |
| `agent_plugin` | skills | `npx skills add zytedata/skills` |
| `opencode` | none | instructions only |

# Rules

- Fix plugin content upstream, never in the public repos: they are overwritten on the next release.
- The public repos have no CI; tests run upstream (`tests.yml`).
- One `.claude-plugin/.mcp.json` is copied to Claude, Codex and Copilot; `.agent-plugin/mcp.json` to skills.
- Licence is a proprietary EULA in all four ([finding S4](../audit/findings.md)).
- We have read access only; changes go as patches ([practice](../practices/patch-a-read-only-repo.md)).
