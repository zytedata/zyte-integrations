---
type: Code
title: "Merge gate implementation"
description: "scripts/check_integrations.py and its tests."
tags: [code, ci]
generated: { by: "human:angel-mzurdo", at: "2026-11-30T18:00:00Z" }
---

# Checks

1. Each `integration.json`: `name` = directory, semver `version`, sibling `README.md`.
2. Every hosted-MCP URL in any text file: [URL rule](../rules/mcp-url.md).
3. Cursor install links decode to `hosts/cursor/mcp.json`; regenerate with `--cursor-link`.
4. JSON and TOML parse.
5. [Tool references](../rules/tool-references.md).

# Tests

`tests/test_check_integrations.py` builds trees in temp dirs and asserts one failure per rule plus a passing tree. A new rule needs a test that fails without it.

# CI

`.github/workflows/checks.yml`: job `integrations` (self-tests, checker, OKF validator on `docs/`), job `detect-secrets`. Actions pinned by SHA; the OKF validator pinned by commit and SHA-256.
