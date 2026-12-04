---
title: "Windows, handles and window states"
aliases:
  - "Windows, handles and window states"
  - "Windows and handles"
type: "concept"
kind: "Windows"
used-in-files: 12
tags:
  - "voice-pc-assistant"
  - "concept"
---
# Windows, handles and window states

> Every window on the PC has a number called a **handle** (`hwnd`).

*Windows* · used by **12** files of this project · [[06 - Concepts/Concepts index|all concepts]] · Home: [[00 - MAIN INFO]]

## What it is
Every window on the PC has a number called a **handle** (`hwnd`). With it a program can ask Windows for the window's title, owner program, position and size, or tell it to minimize, maximize, restore, move, resize, focus or close. The files in the `window` folder describe a window as a dictionary `{hwnd, title, pid, process, x, y, width, height, state}` where `state` is `normal`, `minimized` or `maximized`.

**Listing windows.** `EnumWindows` calls a Python function once per top-level window. Windows without a title, invisible windows and *cloaked* windows (hidden ghost windows of Store apps, found with `DwmGetWindowAttribute` attribute 14) are skipped.

**State.** `IsIconic` = minimized, `IsZoomed` = maximized. `ShowWindow` changes it: `6` minimize, `3` maximize, `9` restore.

**Move and resize.** `SetWindowPos` with flags `0x0001` (keep size), `0x0002` (keep position) and `0x0004` (keep stacking order).

**Close politely.** `PostMessageW(hwnd, 0x0010, 0, 0)` posts `WM_CLOSE`, as if the user clicked X; the program may still ask to save.

**Focus.** Windows lets only the active program change the foreground window, so `focus_window` briefly joins the input thread of the current foreground window with `AttachThreadInput` before `SetForegroundWindow`.

**Which program owns it.** `GetWindowThreadProcessId` gives the process id; `OpenProcess` + `QueryFullProcessImageNameW` give the program file name.

## A small example
```python
import ctypes
user32 = ctypes.windll.user32

hwnd = user32.GetForegroundWindow()          # the window you are looking at
print(user32.IsZoomed(hwnd))                 # 1 if maximized
user32.ShowWindow(hwnd, 6)                   # minimize it
```

## Key things to know
| Constant | Value | Meaning |
|---|---|---|
| SW_MAXIMIZE | 3 | maximize |
| SW_MINIMIZE | 6 | minimize |
| SW_RESTORE | 9 | restore |
| WM_CLOSE | 0x0010 | ask the window to close |
| SWP_NOSIZE | 0x0001 | keep size when moving |
| SWP_NOMOVE | 0x0002 | keep position when resizing |
| SWP_NOZORDER | 0x0004 | keep stacking order |

## Common mistakes and limits
- A handle can die while you hold it (the window closes); the project checks `IsWindow` first.
- Windows may refuse a focus change from a background program; that is why the extra input-thread step exists.

## How this project uses it
| File | How it uses it |
|---|---|
| [[apps/is_running\|is_running.py]] | A second way to see whether an app is running: `EnumWindows` collects the titles of all visible windows, and the wanted name (normalised) is looked for inside them. |
| [[window/close_window\|close_window.py]] | `user32.PostMessageW(hwnd, 0x0010, 0, 0)` posts the `WM_CLOSE` message, exactly what clicking the X button does. |
| [[window/find_window\|find_window.py]] | Uses `list_windows()` and compares titles in lower case (contains, or equal with `exact=True`). |
| [[window/focus_window\|focus_window.py]] | If the window is minimized, `ShowWindow(hwnd, 9)` restores it. |
| [[window/get_active_window\|get_active_window.py]] | `GetForegroundWindow()` returns the handle of the window that has the keyboard focus; `window_info` describes it. |
| [[window/list_windows\|list_windows.py]] | `EnumWindows` calls a Python callback (wrapped by `WNDENUMPROC`) for every top-level window. |
| [[window/maximize_window\|maximize_window.py]] | `user32.ShowWindow(hwnd, 3)` - 3 is `SW_MAXIMIZE`. |
| [[window/minimize_window\|minimize_window.py]] | `user32.ShowWindow(hwnd, 6)` - 6 is `SW_MINIMIZE`. |
| [[window/move_window\|move_window.py]] | A minimized or maximized window is restored first (otherwise the move would be ignored). |
| [[window/resize_window\|resize_window.py]] | A minimized or maximized window is restored first. |
| [[window/restore_window\|restore_window.py]] | `user32.ShowWindow(hwnd, 9)` - 9 is `SW_RESTORE`. |
| [[window/wait_for_window\|wait_for_window.py]] | Repeats `find_window` every `interval` seconds (0.3 s by default) until a window matches or the timeout is over, then returns its description or `None`. |

## Related concepts
[[06 - Concepts/ctypes|ctypes (calling Windows from Python)]] · [[06 - Concepts/Windows API|The Windows API (user32, kernel32, gdi32 ...)]] · [[06 - Concepts/Screen coordinates and DPI|Screen coordinates and display scaling (DPI)]] · [[06 - Concepts/psutil|psutil (processes and battery)]]

## Where to learn more
Microsoft Learn: `EnumWindows`, `ShowWindow`, `SetWindowPos`. (Search for that name; the official documentation is the reference.)
