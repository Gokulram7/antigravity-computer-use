"""Resolve the real app behind a UWP/WinUI frame window (platform independent)."""

from __future__ import annotations

from collections.abc import Iterable

FRAME_HOST = "applicationframehost.exe"


def pick_hosted_process(host_name: str, child_names: Iterable[str]) -> str:
    """UWP apps (Calculator, Settings, Media Player) are framed by ApplicationFrameHost.exe.

    Return the first child-window process that is not the frame host, so ``process_contains``
    filters (e.g. "calculator") match the app instead of the host. Other windows are unchanged.
    """
    if host_name.lower() != FRAME_HOST:
        return host_name
    for name in child_names:
        if name and name.lower() != FRAME_HOST:
            return name
    return host_name
