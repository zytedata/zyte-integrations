---
type: Rule
title: "Integration contract"
description: "Eight properties every integration must have before it ships; the first column says how each is enforced."
tags: [rules, contract]
sources:
  - id: ios
    resource: https://zyte.atlassian.net/browse/IOS-1
    title: "Jira IOS-1"
generated: { by: "human:angel-mzurdo", at: "2026-11-30T18:00:00Z" }
---

| # | Property | Requirement | Enforced by |
|---|---|---|---|
| 1 | Pinned surface | Names only default-toolset tools; never pins `toolsets` | CI (`integrations`) |
| 2 | Bounded blast radius | Unattended use documents a dedicated key or org with a blocking spend alert | review of README; not machine-checked |
| 3 | Fails loud | Errors reach the user; no unbounded or silent retries that bill | guidance text; not machine-checked |
| 4 | No credential in config | OAuth for interactive hosts; nothing secret committed | CI (`detect-secrets`), config shape |
| 5 | Explicit organization | Guidance tells the agent to ask when several organizations exist | guidance text |
| 6 | Attributed | URL carries `source=<name>@<version>` | CI (`integrations`) |
| 7 | Verified on the host | `integration.json` `checked` states what was run, on which version, and what was not | CI checks presence; content is honest by rule |
| 8 | Exit plan | Removable by deleting the config; server-side kill switch via toolsets or client blocking | architecture |

Unenforced items (2, 3, 5) are candidates for future checks. Do not mark an integration verified without a real sign-in and tool call ([practice](../practices/verify-on-a-host.md)).
