# Zyte for Cursor

Connects Cursor to Zyte's hosted MCP server for web search, page fetching and structured data extraction.

## Install

[Add Zyte to Cursor](cursor://anysphere.cursor-deeplink/mcp/install?name=zyte&config=eyJ1cmwiOiJodHRwczovL21jcC56eXRlLmNvbS92MS9tY3A%2Fc291cmNlPWN1cnNvckAwLjEuMCJ9)

Or add the server from [`mcp.json`](mcp.json) to `.cursor/mcp.json` in a project, or to `~/.cursor/mcp.json` for every project.

No API key is needed. The first time a Zyte tool is used, the host opens a browser to sign in to Zyte (OAuth).

## Rules

Copy [`rules/zyte.mdc`](rules/zyte.mdc) into the project's `.cursor/rules/`. It tells the agent which Zyte tool fits which task, and to ask before choosing an organization to bill.

The install link is generated from `mcp.json` with `python3 scripts/check_integrations.py --cursor-link`; the merge gate fails if the two differ.

## Checked against

Cursor docs (cursor.com/docs/mcp, cursor.com/docs/mcp/install-links), 2026-11-30. Not run in Cursor.
