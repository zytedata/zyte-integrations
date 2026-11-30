# Zyte for Google Antigravity

Connects Antigravity to Zyte's hosted MCP server for web search, page fetching and structured data extraction.

## Install

Merge [`mcp_config.json`](mcp_config.json) into `~/.gemini/config/mcp_config.json` for every workspace, or into `.agents/mcp_config.json` in one workspace.

No API key is needed. The first time a Zyte tool is used, the host opens a browser to sign in to Zyte (OAuth). To sign in again, use Settings > Installed MCP Servers in the IDE, or `/mcp` in the CLI.

## Checked against

Antigravity docs (antigravity.google/docs/mcp), 2026-11-30; the global config path exists in Antigravity 2.28.0. Not run in Antigravity.
