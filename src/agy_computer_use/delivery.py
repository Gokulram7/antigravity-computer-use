"""Pure helpers that decide whether background typing actually reached the target (issue #22)."""

from __future__ import annotations


def _norm(value: str | None) -> str:
    return (value or "").replace("\r\n", "\n").replace("\r", "\n")


def classify_delivery(before: str | None, after: str | None, typed: str) -> str:
    """Return ``"verified"``, ``"not_delivered"`` or ``"unverified"``.

    ``before``/``after`` are the text of the target control read back through UI Automation
    (``None`` when it cannot be read). Posted window messages are fire-and-forget, so success is
    only claimed when the control's text changed and now ends with what was typed.
    """
    if before is None or after is None:
        return "unverified"
    if not typed:
        return "verified"
    b, a, t = _norm(before), _norm(after), _norm(typed)
    if a != b and a.endswith(t[-20:]):
        return "verified"
    return "not_delivered"
