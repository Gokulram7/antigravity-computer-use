---
name: computer-use
description: Zero-disturbance Windows computer-use workflow via the computer-use MCP server (v0.2.0): virtual displays & hidden isolated desktops, targeted PrintWindow capture, background UIA/WM_* interaction, User-Activity Guard + Strict Focus Lock, and batch form filling.
---

# Windows Computer Use Skill (v0.2.0)

Use this skill for native Windows desktop apps (Win32, WPF, WinUI, Electron, Java, Qt). For web pages like Google Colab, prefer the built-in `browser` subagent or `chrome-devtools` MCP (CDP) so OS focus is never touched.

## Zero-Disturbance Architecture (Why It Won't Type Into the User's Browser)

1. **Background-First Defaults:** `type_text`, `press_keys`, `click`, and `scroll` default to `mode="background"` / `mode="message"` (posting `WM_CHAR`/`WM_KEYDOWN`/`WM_LBUTTONDOWN` directly to the target window's child control without stealing OS focus).
2. **UIA First:** `fill_form` and `click_element` use Windows UI Automation (`ValuePattern`, `InvokePattern`, `TogglePattern`, `SelectionItemPattern`) completely in the background.
3. **User-Activity Guard (`respect_user_input=True`):** Before any `mode="sendinput"` or `mode="paste"` call, the MCP checks Win32 `GetLastInputInfo()`. If the user moved the mouse or typed in the last `1200ms`, it aborts safely (`reason: "user_active"`) instead of colliding.
4. **Strict Per-Chunk Focus Lock (`require_target_focus=True`):** During `SendInput`, target window focus is verified before **every 16-character chunk**. If the user switches to Brave mid-typing, it aborts immediately (`reason: "focus_lost"`) and restores cursor/focus.
5. **Hidden Isolated Windows Desktop (`launch_on_isolated_desktop`):** Launches apps onto `WinSta0\AntigravityDesktop` via `CreateDesktopW` (zero Admin rights needed) — completely separate window stack and focus from the user's physical desktop.

## Recommended Workflow

1. Call `display_status` and `list_windows` (or `user_idle_status` before any foreground input).
2. Isolate the app using `launch_app_on_display` / `move_window_to_display` (or `launch_on_isolated_desktop` for total invisibility).
3. Observe with `inspect_ui(hwnd=..., with_screenshot=true)` or `capture_window(hwnd=..., include_grid=true)` (`PrintWindow` works even when occluded!).
4. Interact with `fill_form` / `click_element` / `type_text(..., mode="background")` / `click(..., mode="message")`.
5. Only if an app ignores background messages (e.g. Electron/custom canvas), use `mode="paste"` or `mode="sendinput"` with `wait_for_idle_seconds=5` and `restore_focus=True`.
