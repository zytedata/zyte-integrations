---
type: System
title: "Attribution"
description: "How a tool call is attributed to the integration that made it."
tags: [architecture, attribution]
sources:
  - id: gateway
    resource: https://github.com/zytedata/mcp-gateway
    title: "zytedata/mcp-gateway (private)"
  - id: sas
    resource: https://github.com/zytedata/scraping-agent-skills
    title: "zytedata/scraping-agent-skills (private)"
  - id: ios
    resource: https://zyte.atlassian.net/browse/IOS-1
    title: "Jira IOS-1"
generated: { by: "human:angel-mzurdo", at: "2026-11-30T18:00:00Z" }
---

# Design

1. Every shipped URL carries `?source=<name>@<version>` ([rule](../rules/mcp-url.md)).
2. The gateway records `source` and `toolsets` on each `ToolCallEvent` row. Malformed values are stored as `invalid`; a malformed query string reads as absent; recording never fails a call.
3. Plugin repos get a per-host tag at build time: `claude-code@`, `codex-cli@`, `copilot-cli@`, `agent-plugin@` plus the version.
4. Signups are attributed separately by dash UTM tracking (`create_signup_tracking`).

# State

| Part | State |
|---|---|
| zyte-integrations configs | shipped, CI-enforced |
| Gateway recording | patch on IOS-70, all 893 gateway tests pass; not applied |
| Skills build tagging | patch on IOS-70, all 116 tests pass; not applied |
| zyte.com/mcp page commands | no `source`; finding [S3](../audit/findings.md) |
| BigQuery columns | must be added to existing tables before rows carry them |

`source` is self-declared: a channel label, not proof.
