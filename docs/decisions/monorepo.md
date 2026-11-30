---
type: Decision
title: "One repo for client-side integrations"
description: "All client-side integrations we own live in zyte-integrations."
tags: [decisions]
generated: { by: "human:angel-mzurdo", at: "2026-11-30T18:00:00Z" }
---

# Context

Integrations scattered across seven repos with no shared checks.

# Decision

All client-side integrations we own live in zyte-integrations; server code and third-party-hosted listings stay out. Plugin repos stay where they are until their install paths can move.

# Consequences

One contract check for all; one licence; path-independent CI. Moving the plugins needs redirects.
