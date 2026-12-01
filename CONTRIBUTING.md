# Contributing

Thanks for helping! Issues and pull requests in English or Portuguese are welcome. (Português: [docs/CONTRIBUTING.pt-BR.md](docs/CONTRIBUTING.pt-BR.md))

## Quick start

1. Fork and clone, then on Windows:
   ```powershell
   uv venv
   uv pip install -e ".[dev]"
   ```
2. Create a branch: `git checkout -b fix/short-description`.
3. Make the change, then run:
   ```powershell
   ruff check .
   python tests\test_computer_use.py   # needs an interactive Windows desktop
   ```
4. Open a pull request using the template. Keep it focused on one change.

## Good first contributions

- Look for issues labelled `good first issue` or `help wanted`.
- Docs: client setup guides, troubleshooting, translations.
- Tests: unit tests for pure helpers that do not need a desktop.
- Support for more UI Automation control types in `fill_form`.

## Guidelines

- **Safety first.** New input paths must respect the existing guards (`respect_user_input`, `require_target_focus`, no global typing without `allow_global`). PRs that weaken them need a clear reason.
- New MCP tools need a docstring (it becomes the tool description) and a line in the README tools table.
- Keep Windows API calls in `win32_core.py` / `input_ctrl.py`; keep `server.py` thin.
- AI-assisted contributions are fine, but you must understand and have tested what you submit.

## Reporting bugs

Use the bug template and include Windows version, Python version, MCP client, the tool call and its JSON result.

By contributing you agree that your work is released under the [MIT License](LICENSE) and that you will follow the [Code of Conduct](CODE_OF_CONDUCT.md).
