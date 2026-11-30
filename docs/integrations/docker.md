---
type: Integration
title: "Docker MCP catalog"
description: "Docker MCP catalog integration: what ships and what has been verified."
tags: [integrations, docker]
sources:
  - id: docker
    resource: https://github.com/docker/mcp-registry
    title: "docker/mcp-registry"
generated: { by: "human:angel-mzurdo", at: "2026-11-30T18:00:00Z" }
stale_after: "2027-03-01"
---

| Field | Value |
|---|---|
| Ships | docker/server.yaml (`type: remote`, `oauth` block) |
| Source tag | `docker@0.1.0` |
| Verification | Draft. Not tested with the Docker MCP Toolkit; not submitted. Submission also needs `tools.json` and a readme per registry guidelines. |
| Tickets | IOS-6, IOS-63, IOS-64, IOS-65 |
