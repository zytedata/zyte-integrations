# Zyte for OpenCode

Connects OpenCode to Zyte's hosted MCP server for web search, page fetching and structured data extraction.

## Install

Merge [`opencode.json`](opencode.json) into the project's `opencode.json`, or into `~/.config/opencode/opencode.json` for every project. Then sign in:

```bash
opencode mcp auth zyte
```

No API key is needed. The server sits directly under `mcp`; OpenCode 1.17.1 rejects the nested `mcp.servers` form shown in its current docs.

## Checked against

opencode 1.17.1 read the config and reported the server as needing authentication, 2026-11-30. Sign-in not completed. The nested mcp.servers form in the current docs was rejected by 1.17.1.
