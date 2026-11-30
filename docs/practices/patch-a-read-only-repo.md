---
type: Playbook
title: "Patch a read-only repo"
description: "Deliver a verified change to a repo we cannot push to."
tags: [practices]
generated: { by: "human:angel-mzurdo", at: "2026-11-30T18:00:00Z" }
---

1. Download source with `gh api repos/<o>/<r>/tarball/main`; never `git clone` (clones flood the org audit log).
2. `git init` the tree, commit it as a baseline, make the change, add tests that fail without it.
3. Run the repo's own test command as its CI does. No local toolchain: use a container (gateway: `eclipse-temurin:25-jdk`).
4. Diff build outputs against what is published when the repo generates artifacts.
5. Post the `git diff` on the Jira ticket with: what, why, verification evidence, deploy steps, what is not covered.
