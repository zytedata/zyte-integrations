---
type: Tracker
title: "Finding tracker"
description: "Single list of audit findings with severity, owner and status. Update the row; do not add a second one."
tags: [audit]
sources:
  - id: ios
    resource: https://zyte.atlassian.net/browse/IOS-1
    title: "Jira IOS-1"
  - id: page
    resource: https://www.zyte.com/skills-and-plugins/
    title: "zyte.com skills and plugins page"
  - id: mcppage
    resource: https://www.zyte.com/mcp/
    title: "zyte.com MCP page"
  - id: gov
    resource: https://github.com/zytedata/governance/issues/1
    title: "zytedata/governance#1"
generated: { by: "human:angel-mzurdo", at: "2026-11-30T18:00:00Z" }
---

| ID | Finding | Sev | Owner | Status |
|---|---|---|---|---|
| G1 | No versioned tool contract: no semver, deprecation window or compatibility check; promotion is one manual step | High | gateway owners, IOS-71 | open; repo-side tool-name check shipped |
| G2 | Single-replica provider; no HPA/PDB; handshake and `tools/list` unthrottled | High | platform, CORE-812 | open |
| G3 | Headless auth unsettled; API keys called unsupported; no service grant documented | High | gateway owners, IOS-35 | open |
| G4 | Attribution scoped to signup only; no usage channel | Med | IOS-70 | patches posted (gateway, skills build); not applied |
| G5 | Dependencies and owners missing in Jira | Med | PM | 16 blocker links added 2026-11-28; owners open |
| G6 | No security review for agent traffic: plain-HTTP provider hop, fail-open edge validator, destructive tools in defaults, prompt injection | High | security, gateway owners | open |
| S1 | Plugin repos have no CI; built upstream | Low | skills owners | accepted; tests run upstream |
| S2 | No `source` on any plugin MCP URL | High | skills owners, IOS-70 | patch posted |
| S3 | zyte.com/mcp commands carry no `source` | Med | web/docs | open |
| S4 | Plugin licence is a proprietary EULA; blocks Cursor Marketplace | Med | Product/Legal, IOS-75 | open; this repo is Apache-2.0 |
| S5 | /mcp page tells Codex plugin users to also run `codex mcp add` (duplicate tools) | Med | web/docs | open |
| S6 | /mcp page cites `copilot mcp login`, absent from GitHub's docs | Med | web/docs | open, unverified on CLI |
| S7 | /mcp page omits organization choice; covers no Cursor/Windsurf/OpenCode/Antigravity | Low | web/docs | open |
| S8 | VS Code extension not on Open VSX | Med | extension owners | open |
| R1 | Template secrets workflow cannot run in public repos | Med | governance | reported, zytedata/governance#1 |
| R2 | Codex "skills over 240 lines fail" in backlog notes is unsupported | Low | PM | corrected on IOS-70 |
