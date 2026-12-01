# App compatibility

Results of real runs, not guesses. Add yours by replying in the
[Q&A discussion](https://github.com/jeanluyac-sketch/antigravity-computer-use/discussions/26) or opening a PR that adds a row.

| App | Windows | Version of this server | `fill_form` / UIA | `type_text` background | `capture_window` | Notes |
|---|---|---|---|---|---|---|
| Notepad (new WinUI, Win 11) | 11 (26100) | 0.4.0 | works | works through the UIA fallback (`delivery: verified`); raw `WM_CHAR` is ignored | works | #22 |
| Calculator (UWP, Win 11) | 11 (26100) | 0.4.0 | works: `click_element` Seven, Plus, Two, Equals in the background, display read "Display is 9" | n/a | works (1382x736) | `process_name` was `ApplicationFrameHost.exe`; fixed in 0.4.1 to `CalculatorApp.exe` |
| File Explorer (Win 11, pt-BR) | 11 (26100) | 0.4.0 | `inspect_ui` works (105 elements, ~1.2 s) | not tested | works (931x720) | Window title is localized ("repo2 - Explorador de Arquivos") |
| Paint (Win 11) | 11 (26100) | 0.4.0 | `inspect_ui` works (109 elements) | not tested | works (1364x718) | |
| Settings (UWP, Win 11, pt-BR) | 11 (26100) | 0.4.1 | `inspect_ui` works (44 elements) | not tested | works | Title is localized ("Configurações"); match by `process_contains="systemsettings"` instead |
| Microsoft Edge (Win 11) | 11 (26100) | 0.4.0 | `inspect_ui` works but exposes few elements (25 on a blank page) | not tested | works (1004x700) | Web content needs the browser's own accessibility tree; see the CDP launcher in the README |

Legend: **works** = verified by reading the result back or by a capture; anything not listed has not been tested. VS Code and Google Chrome were not installed on the test machine, so they are untested (see the open issues to add them).

How to report a row: app + version, Windows version, the tool you used and what happened
(`delivery: verified | unverified | not_delivered`, wrong window, black capture).
