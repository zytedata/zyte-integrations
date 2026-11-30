# zyte-integrations

Client-side integrations that connect third-party tools and agent hosts to Zyte, owned by the Integrations & Open Source squad (Jira project IOS).

## Layout

| Path | Contents |
|---|---|
| `hosts/<host>/` | Config-only integrations for agent hosts and editors (Cursor, Codex, OpenCode, Windsurf, Antigravity) |
| `docker/` | Source of the Docker MCP catalog entry (published by PR to docker/mcp-registry) |
| `plugins/` | Packaged agent-host plugins (planned) |
| `examples/` | Workflow examples and reference agent templates (planned) |
| `docs/` | Knowledge base: architecture, rules, practices, integration state, audit findings, decisions. An Open Knowledge Format v0.3 bundle; start at `docs/index.md` |
| `tools/snapshot.json` | Tool names in the hosted MCP's default toolsets, read from the gateway and tool repos |
| `scripts/` | The merge gate and the snapshot updater |

An integration is a directory with an `integration.json` (`name`, `version`, and what it was checked against) and a `README.md`.

Out of scope: the MCP gateway (zytedata/mcp-gateway) and tool providers (zytedata/zyte-mcp-tools), which are server infrastructure.

## Rules every integration follows

1. **Self-contained.** Each directory installs and releases on its own, and nothing is shared between integrations. One CI job checks them all on every pull request; it is a required check, so it has no path filter.
2. **Independent versions.** Each integration has its own version and its own tags, `<name>@<version>`.
3. **Attribution.** Every hosted-MCP URL is the endpoint `mcp.zyte.com/v1/mcp` over HTTPS with exactly one query parameter, `?source=<name>@<version>`.
4. **No pinned toolsets.** No shipped URL names a `toolsets` value, because a renamed toolset fails every install.
5. **Fail locally.** An integration that cannot reach Zyte returns an error to its host; it never retries without bound or hides the failure.
6. **Default tools only.** Shipped text names only tools in `tools/snapshot.json`. The snapshot lists the default-toolset tools defined on the gateway and tool repos' main branches; it cannot tell which ones production serves, because tools are promoted to production in the schema registry. Refresh it with `python3 scripts/update_tool_snapshot.py`.

## Merge gate

Two checks must pass before anything lands on `main`, enforced by the repo ruleset `require-checks-repo`, with no human approval and no bypass:

- `integrations`: runs `scripts/check_integrations.py` (rules 1, 3, 4 and 6, and that every JSON and TOML file parses), its self-tests in `tests/`, which prove each rule fails when broken, and the OKF validator in strict mode on `docs/`.
- `detect-secrets`: the same scanner, version and baseline as `.pre-commit-config.yaml`, run in `checks.yml`. The central `secrets / detect-secrets` workflow described below cannot run in this repo: it calls a reusable workflow in the private zytedata/governance repo, and GitHub does not let a public repo call a private repo's workflow.

Run the integration checks locally with `python3 -m unittest discover tests && python3 scripts/check_integrations.py`.

## Governance model

This repository is **governed**. When the portal created it, it set the org
custom property `governed=true` (plus `production`, `contains_code`, and
`lifecycle`). Org-level **rulesets** in your GitHub org then apply automatically,
based on those properties — you don't configure branch protection per repo:

| Ruleset | Applies when | Effect on the default branch |
|---------|--------------|------------------------------|
| `baseline` | `governed=true` | No force-push, no branch deletion |
| `require-pr-production` | `governed=true` AND `production=true` | PRs required, ≥1 approval, stale reviews dismissed |
| `require-secrets-scan` | `governed=true` AND `contains_code=true` | The `secrets / detect-secrets` check must pass |

### Secrets scanning

`.github/workflows/secrets.yml` calls the **central** reusable workflow in
`zytedata/governance`. The required status check is **`secrets / detect-secrets`**.
You cannot weaken this:

- The scan logic lives in the governance repo, not here.
- The check is required by the org ruleset, so a missing/failed check blocks merge.
- New secrets must be explicitly audited into `.secrets.baseline` (and reviewed)
  before a PR can merge.

Run the scan locally before pushing:

```bash
pip install detect-secrets pre-commit
pre-commit install
pre-commit run --all-files
# If you add a legitimate, reviewed value that trips the scanner, audit it:
#   detect-secrets scan > .secrets.baseline   # then review the diff in your PR
```

## License

Apache-2.0; see [LICENSE](LICENSE).
