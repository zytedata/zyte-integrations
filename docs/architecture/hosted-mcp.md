---
type: System
title: "Hosted MCP gateway"
description: "Facts about mcp.zyte.com that integrations depend on, verified against gateway source and the live endpoint."
tags: [architecture, gateway]
sources:
  - id: gateway
    resource: https://github.com/zytedata/mcp-gateway
    title: "zytedata/mcp-gateway (private)"
  - id: tools
    resource: https://github.com/zytedata/zyte-mcp-tools
    title: "zytedata/zyte-mcp-tools (private)"
generated: { by: "human:angel-mzurdo", at: "2026-11-30T18:00:00Z" }
stale_after: "2027-03-01"
---

# Facts

| Fact | Value | Checked |
|---|---|---|
| Endpoint | `mcp.zyte.com/v1/mcp`, Streamable HTTP, stateless | live, 2026-11-30 |
| Stack | Java 25, Vert.x | source |
| Gateway replicas | 5, pod anti-affinity, blue/green; no HPA or PDB | chart |
| Admission gate | 2 x `ZYTE_MAX_CONNECTIONS` (500) | chart |
| Provider | 1 replica, `Recreate`, 500m CPU (CORE-812, HA is phase 2); serves Scrapy Cloud and agentic tools | chart |
| Provider hop | plain HTTP (`MCP_AUTH_FORWARD_INSECURE: "true"`) | prod values |
| Edge key validator | fails open | source |
| Publication | prod serves promoted tools only (`MCP_PUBLICATION_POLICY: published`); promotion is a manual `zctl` step | prod values |
| Metrics | one `ToolCallEvent` row per `tools/call` to BigQuery via fluentd; `initialize`, `tools/list`, `ping` not recorded | source |
| Rate limits | Zyte API tools forward the caller's credential: per-key 600/3000/9000 requests per 1/5/15 min | dash |

# Consequences for integrations

- Tool names change only through promotion, but nothing versions them: integrations must name only default-toolset tools and be re-checked on change ([tool references](../rules/tool-references.md)).
- Scrapy Cloud and agentic tools disappear while the single provider pod restarts. Integrations must surface that error, not retry it.
