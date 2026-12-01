"""UWP frame-host process resolution; runs on any platform."""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from agy_computer_use.hosted import pick_hosted_process


class HostedProcessTests(unittest.TestCase):
    def test_uwp_frame_reports_the_hosted_app(self):
        kids = ["ApplicationFrameHost.exe", "CalculatorApp.exe", "ApplicationFrameHost.exe"]
        self.assertEqual(pick_hosted_process("ApplicationFrameHost.exe", kids), "CalculatorApp.exe")

    def test_case_insensitive_host_name(self):
        self.assertEqual(pick_hosted_process("applicationframehost.exe", ["SystemSettings.exe"]), "SystemSettings.exe")

    def test_no_hosted_child_keeps_host(self):
        self.assertEqual(pick_hosted_process("ApplicationFrameHost.exe", ["ApplicationFrameHost.exe", ""]), "ApplicationFrameHost.exe")

    def test_regular_apps_are_unchanged(self):
        self.assertEqual(pick_hosted_process("notepad.exe", ["other.exe"]), "notepad.exe")


if __name__ == "__main__":
    unittest.main()
