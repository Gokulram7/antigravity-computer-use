# Antigravity Computer Use (Windows) — v0.2.0

Zero-disturbance Windows desktop computer-use toolkit & MCP server built for Google Antigravity:

- **Virtual Display Driver (`MttVDD`)**: Detects and prioritizes dedicated virtual monitors (`display_status`, `move_window_to_display`, `launch_app_on_display`), with one-click elevated installer (`scripts/install-vdd-admin.cmd`) and manager (`scripts/manage-vdd.ps1`).
- **Hidden Isolated Windows Desktop (`CreateDesktopW`)**: `launch_on_isolated_desktop` & `list_isolated_windows` run GUI apps on `WinSta0\AntigravityDesktop` with zero Admin rights — completely separate window stack and focus from the user's physical desktop.
- **Targeted Window Capture (`PrintWindow` + `PW_RENDERFULLCONTENT`)**: Captures specific windows even when occluded or on a virtual display, with optional coordinate grid and **Set-of-Mark** UIA element badges.
- **Zero-Disturbance Input Guards**:
  - **Background-first defaults** (`mode="background"` / `"message"` via `WM_CHAR`/`WM_KEYDOWN`/`WM_LBUTTONDOWN` to the focused child control).
  - **User-Activity Guard** (`GetLastInputInfo`): aborts `SendInput`/`paste` if the user moved the mouse or typed recently (`reason: "user_active"`).
  - **Strict Per-Chunk Focus Lock**: verifies foreground window every 16 characters during `SendInput` and aborts immediately if focus moves to another app (`reason: "focus_lost"`).
  - **Atomic Focus & Cursor Restore**: saves and restores both previous foreground window and mouse cursor.
  - **No blind global typing**: `type_text` and `press_keys` require `hwnd`/`title_contains` unless `allow_global=True`.
- **Windows UI Automation (`UIAutomationCore.dll`)**: `inspect_ui`, `click_element`, and batch `fill_form` (`Edit`, `Document`, `CheckBox`, `RadioButton`, `ComboBox`, Submit).
- **Brave CDP Launcher**: `scripts/start-brave-cdp.cmd` opens Brave on a dedicated profile (`--remote-debugging-port=9222`) for background web automation via `chrome-devtools-mcp`.

## Quick Install (Fresh Windows PC)

```powershell
git clone <this-repo-url> C:\Users\WINDOWS\.gemini\antigravity\scratch\antigravity-computer-use
cd C:\Users\WINDOWS\.gemini\antigravity\scratch\antigravity-computer-use
uv venv .venv
uv pip install --python .venv\Scripts\python.exe -e .
```

1. Copy `plugin-template\` to `%USERPROFILE%\.gemini\config\plugins\computer-use\` (update paths in `mcp_config.json` if your Windows username differs).
2. *(Optional)* Run `scripts\install-vdd-admin.cmd` (UAC) to install the Virtual Display Driver.
3. *(Optional)* Run `scripts\start-brave-cdp.cmd` and add `chrome-devtools-mcp@latest --browserUrl http://127.0.0.1:9222` to `%USERPROFILE%\.gemini\config\mcp_config.json`.

## Run Tests

```powershell
.venv\Scripts\python.exe tests\test_computer_use.py
```
