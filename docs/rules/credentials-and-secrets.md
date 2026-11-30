---
type: Rule
title: "Credentials and secrets"
description: "Nothing secret is committed; integrations authenticate with OAuth only."
tags: [rules, security]
generated: { by: "human:angel-mzurdo", at: "2026-11-30T18:00:00Z" }
---

- No API key, token, header or password in any file. Configs carry only the URL.
- `detect-secrets` 1.5.0 runs on every PR against `.secrets.baseline`; a finding blocks merge.
- A real false positive gets an inline `pragma: allowlist secret` with the reason on the same line. Never widen the baseline to silence a finding.
- Docs avoid long hex strings (commit hashes, digests) in quoted values: the scanner flags them.
- Third-party actions are pinned to a full commit SHA. Downloaded tools are pinned by commit and SHA-256.
- Test sign-ins use the tester's own account in isolated host config; never commit host state.
