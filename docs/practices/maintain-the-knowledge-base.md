---
type: Playbook
title: "Maintain this bundle"
description: "Keep docs/ true: update with every change, never let it contradict code."
tags: [practices, docs]
sources:
  - id: okf
    resource: https://github.com/open-knowledge-format/open-knowledge-format/blob/main/SPEC.md
    title: "OKF v0.3 specification"
generated: { by: "human:angel-mzurdo", at: "2026-11-30T18:00:00Z" }
---

- Every PR that changes behaviour, access or state updates the concept that describes it and `log.md`.
- One fact in one place; link instead of repeating.
- Supersede, do not stack: edit the fact and set `generated.at`; retire a concept with `status: deprecated` and `superseded_by`.
- Volatile facts carry `stale_after`; re-check them before that date.
- `generated.by` is the human author (`human:<github-login>`).
- CI runs the OKF validator in strict mode on `docs/`.
