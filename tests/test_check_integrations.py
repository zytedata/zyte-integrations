"""Proves the gate fails on each rule it enforces. Run: python3 -m unittest discover tests"""
import json
import pathlib
import sys
import tempfile
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "scripts"))
import check_integrations as gate

URL = "https://mcp.zyte.com/v1/mcp?source=cursor@0.1.0"


class GateTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = pathlib.Path(self.tmp.name)
        self.write("tools/snapshot.json", json.dumps({"tools": {"fetch_page": "zyte-api", "user_info": "account"}}))
        self.write("hosts/cursor/integration.json", json.dumps({"name": "cursor", "version": "0.1.0", "identifiers": ["mcp_servers"]}))
        self.write("hosts/cursor/mcp.json", json.dumps({"mcpServers": {"zyte": {"url": URL}}}))
        link = gate.cursor_link({"url": URL})
        self.write("hosts/cursor/README.md", f"Use `fetch_page` and `user_info`; see `mcp_servers`.\n\n[Add]({link})\n")

    def tearDown(self):
        self.tmp.cleanup()

    def write(self, rel, text):
        path = self.root / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text)

    def assertFails(self, fragment):
        errors = gate.check(self.root)
        self.assertTrue(any(fragment in e for e in errors), f"expected {fragment!r} in {errors}")

    def test_valid_tree_passes(self):
        self.assertEqual(gate.check(self.root), [])

    def test_missing_source(self):
        self.write("hosts/cursor/extra.md", "https://mcp.zyte.com/v1/mcp\n")
        self.assertFails("needs exactly one source")

    def test_wrong_version(self):
        self.write("hosts/cursor/extra.md", "https://mcp.zyte.com/v1/mcp?source=cursor@0.2.0\n")
        self.assertFails("source must be cursor@0.1.0")

    def test_malformed_source(self):
        self.write("docs.md", "https://mcp.zyte.com/v1/mcp?source=docker-mcp-catalog\n")
        self.assertFails("source must look like name@1.2.3")

    def test_toolsets_pinned(self):
        self.write("hosts/cursor/extra.md", "https://mcp.zyte.com/v1/mcp?source=cursor@0.1.0&toolsets=agentic\n")
        self.assertFails("must not pin toolsets")

    def test_other_query_parameter(self):
        self.write("hosts/cursor/extra.md", "https://mcp.zyte.com/v1/mcp?source=cursor@0.1.0&x=1\n")
        self.assertFails("only the source parameter")

    def test_wrong_endpoint(self):
        self.write("hosts/cursor/extra.md", "https://mcp.zyte.com/mcp?source=cursor@0.1.0\n")
        self.assertFails("must start with")

    def test_cursor_link_drift(self):
        self.write("hosts/cursor/mcp.json", json.dumps({"mcpServers": {"zyte": {"url": URL + "x"}}}))
        self.assertFails("does not match hosts/cursor/mcp.json")

    def test_cursor_link_garbage(self):
        self.write("hosts/cursor/extra.md", "cursor://anysphere.cursor-deeplink/mcp/install?name=zyte&config=!!!\n")
        self.assertFails("does not decode")

    def test_unknown_tool_name(self):
        self.write("hosts/cursor/rules.mdc", "Call `agent_send` to start.\n")
        self.assertFails("`agent_send` is not a default-toolset tool")

    def test_invalid_json(self):
        self.write("hosts/cursor/broken.json", "{")
        self.assertFails("invalid JSON")

    def test_invalid_toml(self):
        self.write("hosts/cursor/config.toml", "[x\n")
        self.assertFails("invalid TOML")

    def test_name_mismatch(self):
        self.write("hosts/cursor/integration.json", json.dumps({"name": "other", "version": "0.1.0"}))
        self.assertFails("name must be 'cursor'")

    def test_bad_version(self):
        self.write("hosts/cursor/integration.json", json.dumps({"name": "cursor", "version": "1"}))
        self.assertFails("version must be semver")

    def test_missing_readme(self):
        (self.root / "hosts/cursor/README.md").unlink()
        self.assertFails("missing README.md")


if __name__ == "__main__":
    unittest.main()
