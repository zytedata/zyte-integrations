---
type: Playbook
title: "Add an integration"
description: "From empty directory to merged integration."
tags: [practices]
generated: { by: "human:angel-mzurdo", at: "2026-11-30T18:00:00Z" }
---

1. Read the host's current official docs for remote MCP + OAuth; record the URLs.
2. Create `hosts/<name>/` (or a top-level dir for non-host targets) with:
   - `integration.json`: `name` (= dir), `version` `0.1.0`, `host`, `checked`, optional `identifiers`.
   - The host's config file with `mcp.zyte.com/v1/mcp?source=<name>@0.1.0` over HTTPS, nothing else.
   - `README.md`: install, sign-in, guidance file, "Checked against".
   - Optional guidance (rules, AGENTS.md) naming only default-toolset tools.
3. Run `python3 -m unittest discover tests && python3 scripts/check_integrations.py`.
4. [Verify on the host](verify-on-a-host.md); write the exact result into `checked`.
5. Add an [integration concept](../integrations/) and a [log](../log.md) entry.
6. Open a PR; it merges when both checks pass.
