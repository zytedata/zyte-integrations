---
type: Rule
title: "Coding standards"
description: "How code in this repo is written."
tags: [code, rules]
generated: { by: "human:angel-mzurdo", at: "2026-11-30T18:00:00Z" }
---

- Python 3.11+ standard library only for repo tooling; CI installs nothing it does not need.
- Every check has a test that fails when the check is removed (verified by mutation before merge).
- Functions do one thing; names say what; comments say why.
- Pin everything external: actions by SHA, tools by version and hash.
- Read other repos through `gh api`; never clone in automation.
- Error messages name the file, the offending value and the fix.
