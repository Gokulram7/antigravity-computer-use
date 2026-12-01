"""Platform-independent checks: version consistency and the doctor report."""

from __future__ import annotations

import json
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from agy_computer_use import __version__, doctor


class VersionTests(unittest.TestCase):
    def test_pyproject_matches_package(self):
        text = (ROOT / "pyproject.toml").read_text(encoding="utf-8")
        self.assertEqual(re.search(r'^version = "([^"]+)"', text, re.M).group(1), __version__)

    def test_server_json_matches_package(self):
        data = json.loads((ROOT / "server.json").read_text(encoding="utf-8"))
        self.assertEqual(data["version"], __version__)
        self.assertEqual(data["packages"][0]["version"], __version__)

    def test_changelog_mentions_version(self):
        self.assertIn(f"## {__version__}", (ROOT / "CHANGELOG.md").read_text(encoding="utf-8"))


class DoctorTests(unittest.TestCase):
    def test_report_lists_checks_and_status(self):
        checks = [{"check": "a", "ok": True, "detail": "x"}, {"check": "b", "ok": False, "detail": ""}]
        report = doctor.format_report(checks)
        self.assertIn("[OK] a - x", report)
        self.assertIn("[FAIL] b", report)
        self.assertNotIn("mcpServers", report)

    def test_success_report_includes_claude_desktop_config(self):
        report = doctor.format_report([{"check": "a", "ok": True, "detail": ""}])
        self.assertIn('"windows-computer-use"', report)
        self.assertIn("uvx", report)

    @unittest.skipIf(sys.platform == "win32", "non-Windows behaviour")
    def test_non_windows_fails_gracefully(self):
        checks = doctor.run_checks()
        self.assertFalse(all(c["ok"] for c in checks))


if __name__ == "__main__":
    unittest.main()
