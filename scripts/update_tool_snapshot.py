#!/usr/bin/env python3
"""Regenerate tools/snapshot.json from the gateway and tool-provider repos.

Run by hand when tools change: `python3 scripts/update_tool_snapshot.py`.
Needs the GitHub CLI (`gh`) signed in with read access to zytedata/mcp-gateway
and zytedata/zyte-mcp-tools. Reads through the API only; it never clones.

The snapshot lists the tools in the default toolsets that either repo defines
on its main branch. Shipped configs never pin toolsets, so only default tools
may be named. It cannot tell which tools production serves: fragments are
promoted to production in the schema registry, not in git.
"""
import base64
import json
import pathlib
import re
import subprocess

GATEWAY = "zytedata/mcp-gateway"
TOOLS = "zytedata/zyte-mcp-tools"
TOOLSET_PROVIDER = "gateway/app/src/main/java/com/zyte/mcp/gateway/ToolsetToolProvider.java"
TOOLS_DIR = "gateway/app/src/main/java/com/zyte/mcp/gateway/tools"
OUT = pathlib.Path(__file__).resolve().parent.parent / "tools" / "snapshot.json"


def gh(path):
    return json.loads(subprocess.run(["gh", "api", path], check=True, capture_output=True, text=True).stdout)


def read(repo, path, ref):
    return base64.b64decode(gh(f"repos/{repo}/contents/{path}?ref={ref}")["content"]).decode()


def builtin_tools(ref):
    provider = read(GATEWAY, TOOLSET_PROVIDER, ref)
    block = re.search(r"BUILT_IN_TOOLSETS = Map\.of\((.*?)\);", provider, re.S).group(1)
    pairs = re.findall(r"(\w+)\.(\w+),\s*\"([\w-]+)\"", block)
    defaults = sorted(re.findall(r"\"([\w-]+)\"", re.search(r"DEFAULT_TOOLSETS = Set\.of\((.*?)\);", provider).group(1)))
    names = {}
    for cls in {c for c, _, _ in pairs}:
        source = read(GATEWAY, f"{TOOLS_DIR}/{cls}.java", ref)
        names[cls] = dict(re.findall(r"static final String (\w*NAME) = \"([\w-]+)\";", source))
    return {names[c][const]: toolset for c, const, toolset in pairs}, defaults


def fragment_tools(ref):
    tree = gh(f"repos/{TOOLS}/git/trees/{ref}?recursive=1")["tree"]
    tools = {}
    for item in tree:
        path = item["path"]
        if path.startswith("fragments/") and path.endswith(".json"):
            fragment = json.loads(read(TOOLS, path, ref))
            tools[fragment["name"]] = fragment["toolset"]
    return tools


def main():
    gateway_head = gh(f"repos/{GATEWAY}/commits/main")
    tools_head = gh(f"repos/{TOOLS}/commits/main")
    gateway_sha, tools_sha = gateway_head["sha"], tools_head["sha"]
    tools, defaults = builtin_tools(gateway_sha)
    tools.update(fragment_tools(tools_sha))
    tools = {name: toolset for name, toolset in tools.items() if toolset in defaults}
    snapshot = {
        # Commit dates, not hashes: the secrets scan flags hex hashes as high-entropy strings.
        "sources": {
            GATEWAY: "main at " + gateway_head["commit"]["committer"]["date"],
            TOOLS: "main at " + tools_head["commit"]["committer"]["date"],
        },
        "default_toolsets": defaults,
        "tools": dict(sorted(tools.items())),
    }
    OUT.write_text(json.dumps(snapshot, indent=2) + "\n")
    print(f"{len(tools)} tools written to {OUT}")


if __name__ == "__main__":
    main()
