---
type: Rule
title: "Versioning"
description: "Each integration is versioned and released on its own."
tags: [rules, release]
generated: { by: "human:angel-mzurdo", at: "2026-11-30T18:00:00Z" }
---

- `integration.json` `version` is semver. Bump it with any change to shipped files; the URL `source` must match (CI).
- Major: a change a user must act on (new install path, removed file). Minor: new capability. Patch: fixes and wording.
- Tag releases `<name>@<version>`.
- Never change two integrations in one release unless the change is mechanical and repo-wide.
