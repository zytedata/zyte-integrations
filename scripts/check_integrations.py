#!/usr/bin/env python3
"""The repo's merge gate: checks every integration against the rules in README.md.

Usage:
  python3 scripts/check_integrations.py           check the repo, exit 1 on any failure
  python3 scripts/check_integrations.py --cursor-link
                                                  print the Cursor install link for hosts/cursor

Standard library only (Python 3.11+), so CI needs no installs.

An integration is a directory with an integration.json. The checks:
  1. integration.json has a name equal to its directory name and a semver version,
     and the directory has a README.md.
  2. Every hosted-MCP URL in the repo is exactly ENDPOINT?source=<name>@<version>,
     with nothing else in the query (no toolsets). Outside an integration the name
     and version are not matched, but the form is.
  3. Every Cursor install link decodes to the server object in hosts/cursor/mcp.json.
  4. Every JSON and TOML file parses.
  5. In Markdown, .mdc and TOML files inside an integration, every backticked
     snake_case word is a tool from tools/snapshot.json or is listed in the
     integration's "identifiers". This catches renamed tools and opt-in tools.
"""
import base64
import json
import pathlib
import re
import sys
import tomllib
import urllib.parse

ENDPOINT = "https://mcp.zyte.com/v1/mcp"
URL_RE = re.compile(r"https?://mcp\.zyte\.com[^\s\"'<>)\]`]*")
SOURCE_RE = re.compile(r"^[a-z0-9][a-z0-9._-]*@[0-9]+\.[0-9]+\.[0-9]+$")
SEMVER_RE = re.compile(r"^[0-9]+\.[0-9]+\.[0-9]+$")
CURSOR_LINK_RE = re.compile(r"cursor://anysphere\.cursor-deeplink/mcp/install\?[^\s\"'<>)\]`]+")
SNAKE_RE = re.compile(r"`([a-z][a-z0-9]*(?:_[a-z0-9]+)+)`")
TEXT_SUFFIXES = {".md", ".mdc", ".json", ".toml", ".yaml", ".yml", ".txt"}
NAME_SUFFIXES = {".md", ".mdc", ".toml"}
SKIP_DIRS = {".git", "tests", "__pycache__"}


def text_files(root):
    for path in sorted(root.rglob("*")):
        if path.is_file() and path.suffix in TEXT_SUFFIXES and not SKIP_DIRS & set(path.relative_to(root).parts):
            yield path


def integrations(root):
    found = {}
    for manifest in sorted(root.rglob("integration.json")):
        if not SKIP_DIRS & set(manifest.relative_to(root).parts):
            found[manifest.parent] = manifest
    return found


def owner(path, dirs):
    for directory in dirs:
        if directory in path.parents:
            return directory
    return None


def server_url_errors(url, expected_source):
    parts = urllib.parse.urlsplit(url)
    base = f"{parts.scheme}://{parts.netloc}{parts.path}"
    if base != ENDPOINT:
        return [f"{url}: must start with {ENDPOINT}"]
    query = urllib.parse.parse_qs(parts.query, keep_blank_values=True)
    errors = []
    if "toolsets" in query:
        errors.append(f"{url}: shipped configs must not pin toolsets")
    if set(query) - {"source", "toolsets"}:
        errors.append(f"{url}: only the source parameter is allowed")
    sources = query.get("source", [])
    if len(sources) != 1:
        errors.append(f"{url}: needs exactly one source=<name>@<version>")
    elif not SOURCE_RE.match(sources[0]):
        errors.append(f"{url}: source must look like name@1.2.3")
    elif expected_source and sources[0] != expected_source:
        errors.append(f"{url}: source must be {expected_source}")
    return errors


def cursor_server(root):
    config = json.loads((root / "hosts/cursor/mcp.json").read_text())
    return config["mcpServers"]["zyte"]


def cursor_link(server, name="zyte"):
    encoded = base64.b64encode(json.dumps(server, separators=(",", ":")).encode()).decode()
    return "cursor://anysphere.cursor-deeplink/mcp/install?" + urllib.parse.urlencode({"name": name, "config": encoded})


def check(root):
    root = pathlib.Path(root)
    errors = []
    snapshot = json.loads((root / "tools/snapshot.json").read_text())
    tools = set(snapshot["tools"])
    dirs = integrations(root)
    meta = {}

    for directory, manifest in dirs.items():
        rel = directory.relative_to(root)
        try:
            data = json.loads(manifest.read_text())
        except json.JSONDecodeError as e:
            errors.append(f"{rel}/integration.json: invalid JSON: {e}")
            continue
        if data.get("name") != directory.name:
            errors.append(f"{rel}/integration.json: name must be {directory.name!r}")
        if not SEMVER_RE.match(str(data.get("version", ""))):
            errors.append(f"{rel}/integration.json: version must be semver like 0.1.0")
        if not (directory / "README.md").is_file():
            errors.append(f"{rel}: missing README.md")
        meta[directory] = data

    for path in text_files(root):
        rel = path.relative_to(root)
        text = path.read_text()
        home = owner(path, dirs)
        data = meta.get(home, {})
        expected = f"{data.get('name')}@{data.get('version')}" if home and data else None

        if path.suffix == ".json":
            try:
                json.loads(text)
            except json.JSONDecodeError as e:
                errors.append(f"{rel}: invalid JSON: {e}")
        if path.suffix == ".toml":
            try:
                tomllib.loads(text)
            except tomllib.TOMLDecodeError as e:
                errors.append(f"{rel}: invalid TOML: {e}")

        for url in URL_RE.findall(text):
            errors += [f"{rel}: {e}" for e in server_url_errors(url, expected)]

        for link in CURSOR_LINK_RE.findall(text):
            query = urllib.parse.parse_qs(urllib.parse.urlsplit(link).query)
            try:
                server = json.loads(base64.b64decode(query["config"][0], validate=True))
                if server != cursor_server(root):
                    errors.append(f"{rel}: Cursor link does not match hosts/cursor/mcp.json; regenerate it with --cursor-link")
                errors += [f"{rel}: Cursor link: {e}" for e in server_url_errors(server.get("url", ""), expected)]
            except (KeyError, ValueError, OSError) as e:
                errors.append(f"{rel}: Cursor link config does not decode: {e}")

        if home and path.suffix in NAME_SUFFIXES:
            allowed = tools | set(data.get("identifiers", []))
            for word in sorted(set(SNAKE_RE.findall(text)) - allowed):
                errors.append(f"{rel}: `{word}` is not a default-toolset tool; fix it or add it to identifiers")
    return errors


def main(argv):
    root = pathlib.Path(__file__).resolve().parent.parent
    if argv[1:] == ["--cursor-link"]:
        print(cursor_link(cursor_server(root)))
        return 0
    errors = check(root)
    for error in errors:
        print(f"FAIL {error}")
    print(f"{len(errors)} problem(s) in {len(integrations(root))} integration(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
