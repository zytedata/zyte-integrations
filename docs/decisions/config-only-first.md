---
type: Decision
title: "Config-only first"
description: "Ship config-only host integrations first: no code, no server change, local failure."
tags: [decisions]
generated: { by: "human:angel-mzurdo", at: "2026-11-30T18:00:00Z" }
---

# Context

Code integrations (CLI, SDK packages) need headless auth and upstream review.

# Decision

Ship config-only host integrations first: no code, no server change, local failure.

# Consequences

Fast and safe; depends on each host's OAuth support.
