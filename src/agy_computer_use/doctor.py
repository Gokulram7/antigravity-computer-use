"""Installation self-check: ``windows-computer-use-mcp --doctor``.

Importable on any platform. Windows-only modules are imported lazily so the
report can explain *why* something is missing instead of crashing.
"""

from __future__ import annotations

import asyncio
import importlib
import json
import platform
import sys
from typing import Any

from . import __version__
from .input_config import DEFAULT_USER_IDLE_MS

CLAUDE_DESKTOP_SNIPPET = {
    "mcpServers": {"windows-computer-use": {"command": "uvx", "args": ["windows-computer-use-mcp"]}}
}


def _check(name: str, ok: bool, detail: str = "") -> dict[str, Any]:
    return {"check": name, "ok": ok, "detail": detail}


def run_checks() -> list[dict[str, Any]]:
    checks = [
        _check("python>=3.11", sys.version_info >= (3, 11), platform.python_version()),
        _check("windows", sys.platform == "win32", platform.platform()),
        _check("idle_threshold_ms", DEFAULT_USER_IDLE_MS > 0, str(DEFAULT_USER_IDLE_MS)),
    ]
    if sys.platform != "win32":
        checks.append(_check("server", False, "Windows 10/11 is required to load the server."))
        return checks
    for dep in ("mcp", "PIL", "mss", "comtypes", "win32gui"):
        try:
            importlib.import_module(dep)
            checks.append(_check(f"import {dep}", True))
        except Exception as exc:  # pragma: no cover - depends on the environment
            checks.append(_check(f"import {dep}", False, f"{type(exc).__name__}: {exc}"))
    try:
        from .server import mcp

        tools = asyncio.run(mcp.list_tools())
        checks.append(_check("mcp tools registered", len(tools) > 0, f"{len(tools)} tools"))
        from . import vdisplay

        status = vdisplay.get_display_status()
        checks.append(_check("monitors", status["monitor_count"] >= 1, f"{status['monitor_count']} monitor(s)"))
    except Exception as exc:  # pragma: no cover - depends on the environment
        checks.append(_check("server", False, f"{type(exc).__name__}: {exc}"))
    return checks


def format_report(checks: list[dict[str, Any]]) -> str:
    lines = [f"windows-computer-use-mcp {__version__} doctor"]
    for c in checks:
        lines.append(f"  [{'OK' if c['ok'] else 'FAIL'}] {c['check']}" + (f" - {c['detail']}" if c["detail"] else ""))
    if all(c["ok"] for c in checks):
        lines += ["", "All good. Add this to claude_desktop_config.json:", json.dumps(CLAUDE_DESKTOP_SNIPPET, indent=2)]
    else:
        lines += ["", "Something failed. See docs/claude-desktop.md or open an issue with this output."]
    return "\n".join(lines)


def main_doctor() -> int:
    checks = run_checks()
    print(format_report(checks))
    return 0 if all(c["ok"] for c in checks) else 1
