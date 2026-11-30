---
type: Rule
title: "Merge gate"
description: "No human approval; two required checks decide every merge to main."
tags: [rules, ci]
sources:
  - id: gov
    resource: https://github.com/zytedata/governance/issues/1
    title: "zytedata/governance#1"
generated: { by: "human:angel-mzurdo", at: "2026-11-30T18:00:00Z" }
---

| Check | Job | What fails it |
|---|---|---|
| `integrations` | `checks.yml` | any rule in `check_integrations.py`, its self-tests, or the OKF validator on `docs/` |
| `detect-secrets` | `checks.yml` | a new secret not in the baseline |

- Enforced by repo ruleset `require-checks-repo`, no bypass actors, so direct pushes to `main` are rejected.
- The template's central `secrets / detect-secrets` cannot run in a public repo ([zytedata/governance#1](https://github.com/zytedata/governance/issues/1)); our own job replaces it.
- A required check must run on every PR: no workflow-level path filters.
- A new rule ships with a test that proves it fails.
