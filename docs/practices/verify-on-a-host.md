---
type: Playbook
title: "Verify on a host"
description: "Prove an integration works: real OAuth sign-in and one tool call, isolated from the tester's own config."
tags: [practices, verification]
generated: { by: "human:angel-mzurdo", at: "2026-11-30T18:00:00Z" }
---

# Steps

1. Load the shipped config without editing the tester's files:
   - Codex: `codex -c 'mcp_servers.<n>.url="<url>"' mcp login <n>`, then `codex exec ... -c ...`.
   - OpenCode: run with `XDG_CONFIG_HOME` pointing at a temp dir that holds only the shipped file.
   - GUI hosts (Cursor, Windsurf, Antigravity): use a server name not already configured, and remove it afterwards.
2. Complete the OAuth sign-in in the browser (the tester signs in; never automate credentials).
3. Call `user_info` once; ask only for the organization count, never names or ids.
4. Record in `integration.json` `checked`: host version, date, what succeeded, what was not tested.

# Pitfalls

- Codex: a slow MCP start can leave the tool unloaded; `startup_timeout_sec=60` fixed it.
- The model can misreport a result; ask for `isError` and a redacted prefix of the text.
- Host docs drift: OpenCode 1.17.1 rejects the `mcp.servers` form its docs show.
