---
type: Integration
title: "Plugin repos"
description: "Claude Code, Codex, Copilot CLI and agent-skills plugins, built from scraping-agent-skills."
tags: [integrations, plugins]
sources:
  - id: sas
    resource: https://github.com/zytedata/scraping-agent-skills
    title: "zytedata/scraping-agent-skills (private)"
  - id: page
    resource: https://www.zyte.com/skills-and-plugins/
    title: "zyte.com skills and plugins page"
  - id: codexskills
    resource: https://developers.openai.com/codex/skills
    title: "Codex skills docs"
generated: { by: "human:angel-mzurdo", at: "2026-11-30T18:00:00Z" }
stale_after: "2027-03-01"
---

| Plugin | Version | MCP URL | Licence |
|---|---|---|---|
| Claude Code (`zyte-web-data@zyte-ai`) | 0.4.1 | bare, no `source`, `type: http` | EULA |
| Codex | 0.4.1 | bare, `type: http` | EULA |
| Copilot CLI | 0.4.1 | bare, `type: http` | EULA |
| Agent skills (`npx skills`) | 0.4.1 | bare, `type: streamable-http` | EULA |

None of the four repos has workflow files; GitHub's default CodeQL setup runs on each. Tests run upstream.

- Install commands on the public page match the manifests.
- All four ship the same five skills; differences are per-host substitutions.
- Codex has no hard skill-length limit (guidance: under about 500 lines); `scrape-plan` is 544 lines.
- The plugin declares the MCP server; the zyte.com/mcp page also tells Codex users to run `codex mcp add`, which duplicates every tool (finding S5).

See [skills pipeline](../architecture/skills-pipeline.md) and [findings](../audit/findings.md).
