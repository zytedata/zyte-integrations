---
type: Decision
title: "Attribution by source parameter"
description: "Every shipped URL carries `source=<name>@<version>`."
tags: [decisions]
generated: { by: "human:angel-mzurdo", at: "2026-11-30T18:00:00Z" }
---

# Context

Usage cannot be tied to an integration; signups already are via UTM.

# Decision

Every shipped URL carries `source=<name>@<version>`; the gateway records it without ever failing a call.

# Consequences

Self-declared label, not proof. Needs the gateway patch and BigQuery columns.
