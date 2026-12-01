# App compatibility

Results of real runs, not guesses. Add yours by replying in the
[Q&A discussion](https://github.com/jeanluyac-sketch/antigravity-computer-use/discussions/26) or opening a PR that adds a row.

| App | Windows | Version of this server | `fill_form` / UIA | `type_text` background | `capture_window` | Notes |
|---|---|---|---|---|---|---|
| Notepad (new WinUI, Win 11) | 11 (26100) | 0.4.0 | works | works through the UIA fallback (`delivery: verified`); raw `WM_CHAR` is ignored | works | #22 |

Legend: **works** = verified by reading the result back or by a capture; anything not listed has not been tested.

How to report a row: app + version, Windows version, the tool you used and what happened
(`delivery: verified | unverified | not_delivered`, wrong window, black capture).
