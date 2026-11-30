---
type: System
title: "Authentication"
description: "How hosts authenticate to the hosted MCP, and how organizations are chosen."
tags: [architecture, auth, security]
sources:
  - id: gateway
    resource: https://github.com/zytedata/mcp-gateway
    title: "zytedata/mcp-gateway (private)"
generated: { by: "human:angel-mzurdo", at: "2026-11-30T18:00:00Z" }
stale_after: "2027-03-01"
---

# OAuth (the supported path)

1. Unauthenticated call returns 401 with `WWW-Authenticate: Bearer ... resource_metadata=".../.well-known/oauth-protected-resource/v1/mcp", scope="zapi:read"`.
2. Protected-resource metadata names the authorization server at `auth.app.zyte.com` (Descope).
3. The authorization server publishes a `registration_endpoint` (dynamic client registration), PKCE `S256`, and accepts client ID metadata documents (Codex registered this way on 2026-11-30).
4. Tokens are bearer, header only.

Every wave 1 host does this flow itself; integrations ship no credential.

# API keys

The gateway still accepts a Zyte API key as bearer, but its code and 401 message call OAuth the only supported credential (gateway, 2026-11-19). `user_info` does not work with a key. Do not ship key-based configs.

# Headless (open)

No documented non-interactive credential exists for CI, Codex cloud or packages. The authorization server advertises `client_credentials` and token exchange; whether the gateway accepts those tokens is unverified. Tracked as audit finding [G3](../audit/findings.md).

# Organizations

A credential can cover several organizations. Zyte API tools take `organizationId`; `user_info` lists the organizations. Guidance shipped by integrations must tell the agent to ask the user when there are several, never guess: every call is billed to the named organization.
