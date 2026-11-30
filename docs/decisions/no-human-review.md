---
type: Decision
title: "No human review gate"
description: "No required approvals (`production=false`). Every rule that can be checked is a required CI check."
tags: [decisions]
generated: { by: "human:angel-mzurdo", at: "2026-11-30T18:00:00Z" }
---

# Context

The squad has no reviewers; approval gates would stall work without adding checks.

# Decision

No required approvals (`production=false`). Every rule that can be checked is a required CI check.

# Consequences

Safety depends on the checks; each new rule ships with a failing test. Unenforced contract items are listed.
