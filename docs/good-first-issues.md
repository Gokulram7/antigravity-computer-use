# Starter issues to open once the repo is public

Each block below is one issue (title, then body). Label them `good first issue` (and `help wanted`).

1. **Docs: VS Code (Copilot agent mode) setup guide** — Add a section to README showing the `.vscode/mcp.json` config for this server.
2. **Docs: troubleshooting page** — Common errors (pywin32 post-install, UIA COM errors, VDD not detected) with fixes in `docs/troubleshooting.md`.
3. **Unit tests for pure helpers** — Add pytest tests for functions that do not touch the desktop (rect math, key-combo parsing in `input_ctrl.press_keys`).
4. **Widen ruff rules** — Enable `F` (pyflakes) in `pyproject.toml` and fix the findings.
5. **`fill_form`: support `Slider` and `Spinner` controls** — Use `RangeValuePattern`.
6. **`capture_window`: optional max width/height** — Downscale large captures to save tokens.
7. **`list_windows`: filter by monitor index** — Add an optional `monitor` argument.
8. **Translate the skill file to pt-BR** — `plugin-template/skills/computer-use/SKILL.md`.
9. **Example: automate Notepad end to end** — A short `examples/notepad.md` walkthrough with tool calls and results.
10. **Configurable idle threshold** — Read the User-Activity Guard threshold (default 1200 ms) from an env var.
