---
type: Playbook
title: "Refresh the tool snapshot"
description: "Regenerate tools/snapshot.json after any tool release."
tags: [practices, tools]
generated: { by: "human:angel-mzurdo", at: "2026-11-30T18:00:00Z" }
---

1. `python3 scripts/update_tool_snapshot.py` (needs `gh` with read access to mcp-gateway and zyte-mcp-tools; reads via API, never clones).
2. It keeps only default-toolset tools and records each source repo's main commit date.
3. Run the gate. A removed or renamed tool fails every integration that names it; fix those in the same PR.
