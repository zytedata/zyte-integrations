---
type: Playbook
title: "Release"
description: "Tag and announce one integration."
tags: [practices, release]
generated: { by: "human:angel-mzurdo", at: "2026-11-30T18:00:00Z" }
---

1. Bump `version` in `integration.json` and the `source` tag; merge.
2. Tag `main` as `<name>@<version>`.
3. Update the public install page or listing that links to it.
4. Add a [log](../log.md) entry.
