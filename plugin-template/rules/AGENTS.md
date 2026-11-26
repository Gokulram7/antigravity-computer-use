# Windows Computer Use Guidelines (v0.2.0 — Zero-Disturbance)

When using the `computer-use` MCP tools to control Windows desktop applications:

1. **NEVER use OS keyboard/mouse automation to operate web pages (e.g. Google Colab, Gmail, GitHub) when a browser automation tool is available**: Use the `brave-devtools` MCP (`chrome-devtools-mcp` on `http://127.0.0.1:9222`) for web pages in Brave so you never touch OS focus or type into the user's active browser window!
2. **Always stay non-intrusive (Background-First)**:
   - Prefer `inspect_ui` + `fill_form` / `click_element` (UIA in background) or `mode="background"` / `mode="message"` before ever touching `mode="sendinput"` or `mode="paste"`.
   - Always pass `hwnd` or `title_contains` — never type globally (`allow_global=True` is forbidden unless explicitly requested).
   - Keep `respect_user_input=True`, `require_target_focus=True`, `restore_focus=True`, and `restore_cursor=True`. If a tool returns `aborted: true` (`user_active` or `focus_lost`), **STOP and wait** — never retry blindly or disable safety guards!
3. **Prefer isolated surfaces**: Route agent-launched desktop apps onto the virtual/secondary monitor (`launch_app_on_display` / `move_window_to_display`) or onto the hidden isolated Windows desktop (`launch_on_isolated_desktop`).
4. **Never interact with security prompts, UAC dialogs, or sensitive confirmations without explicit user approval.**
