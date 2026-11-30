---
type: Decision
title: "Own secrets scan"
description: "Run detect-secrets 1.5.0 in our workflow and require it."
tags: [decisions]
generated: { by: "human:angel-mzurdo", at: "2026-11-30T18:00:00Z" }
---

# Context

The template's central workflow calls a private repo, which public repos cannot do.

# Decision

Run detect-secrets 1.5.0 in our workflow and require it.

# Consequences

Same scanner and baseline as the template; governance notified (#1).
