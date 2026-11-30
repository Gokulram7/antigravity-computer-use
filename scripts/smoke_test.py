"""CI smoke test: every module imports and the MCP server registers its tools.

Does not need an interactive desktop, so it can run on GitHub-hosted Windows runners.
"""

from __future__ import annotations

import asyncio
import importlib
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

MODULES = ["capture", "cli", "input_ctrl", "isolated_desktop", "server", "uia_forms", "vdisplay", "win32_core"]
EXPECTED_TOOLS = {
    "display_status", "user_idle_status", "list_windows", "move_window_to_display", "launch_app_on_display",
    "launch_on_isolated_desktop", "list_isolated_windows", "capture_window", "capture_monitor", "inspect_ui",
    "click", "click_element", "drag", "scroll", "type_text", "press_keys", "fill_form",
}


def main() -> int:
    for name in MODULES:
        importlib.import_module(f"agy_computer_use.{name}")
    from agy_computer_use.server import mcp

    names = {t.name for t in asyncio.run(mcp.list_tools())}
    missing = EXPECTED_TOOLS - names
    if missing:
        print(f"Missing MCP tools: {sorted(missing)}")
        return 1
    print(f"OK: {len(MODULES)} modules imported, {len(names)} MCP tools registered")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
