# Zyte for Codex

Connects the OpenAI Codex CLI to Zyte's hosted MCP server for web search, page fetching and structured data extraction.

## Install

Add the server from [`config.toml`](config.toml) to `~/.codex/config.toml`, or to `.codex/config.toml` in a trusted project. Then sign in:

```bash
codex mcp login zyte
```

Add `--no-browser` on a machine without a local browser. No API key is needed.

## Agent guidance

Append [`AGENTS.md`](AGENTS.md) to the project's `AGENTS.md`. It tells Codex which Zyte tool fits which task, and to ask before choosing an organization to bill.

## Checked against

codex-cli 0.167.0, 2026-11-30: codex mcp login signed in through OAuth (client metadata document), then codex exec called user_info and got the account's organizations. Codex cloud not tested.
