"""The CLI must work on any platform (needed for the Docker image used by directories)."""

from __future__ import annotations

import os
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from agy_computer_use import __version__
from agy_computer_use.launcher import main


def run_cli(*args: str) -> subprocess.CompletedProcess:
    env = dict(os.environ, PYTHONPATH=str(ROOT / "src"))
    return subprocess.run([sys.executable, "-m", "agy_computer_use.launcher", *args],
                          capture_output=True, text=True, env=env, timeout=60)


class LauncherTests(unittest.TestCase):
    def test_version_works_without_importing_the_server(self):
        result = run_cli("--version")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout.strip(), __version__)

    def test_help_works(self):
        result = run_cli("--help")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("--doctor", result.stdout)

    @unittest.skipIf(sys.platform == "win32", "non-Windows behaviour")
    def test_serving_off_windows_fails_with_a_clear_message(self):
        result = run_cli()
        self.assertEqual(result.returncode, 2)
        self.assertIn("Windows", result.stderr)

    def test_main_returns_zero_for_version(self):
        self.assertEqual(main(["--version"]), 0)


class FilesTests(unittest.TestCase):
    def test_directory_files_exist(self):
        for name in ("Dockerfile", "glama.json", "SECURITY.md", "CODE_OF_CONDUCT.md", "LICENSE"):
            self.assertTrue((ROOT / name).is_file(), name)


if __name__ == "__main__":
    unittest.main()
