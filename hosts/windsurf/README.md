# Zyte for Windsurf

Connects Windsurf (Cascade) to Zyte's hosted MCP server for web search, page fetching and structured data extraction.

## Install

Merge [`mcp_config.json`](mcp_config.json) into `~/.codeium/windsurf/mcp_config.json`, or use Cascade's "Open MCP config file" action to find the file your build reads.

No API key is needed. The first time a Zyte tool is used, the host opens a browser to sign in to Zyte (OAuth). Use the server's Authenticate button to sign in again.

## Checked against

Windsurf docs (docs.devin.ai/windsurf/plugins/cascade/mcp), 2026-11-30. Not run in Windsurf.
