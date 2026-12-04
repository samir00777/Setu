---
title: "Folder - window"
aliases:
  - "window folder"
type: "folder-overview"
project-folder: "window"
files: 11
lines: 1413
tags:
  - "voice-pc-assistant"
  - "folder-overview"
  - "folder/window"
---
# Folder: window

> window - list, find, focus, minimize, maximize, restore, close, move, resize, wait

Project path `window/` · 11 standalone files · 1413 lines of code in total.

## The idea
Every window on the PC has a number called a handle (hwnd). The files in this folder use the Win32 API (through ctypes) to list the windows, read their title, owning program, position, size and state, and to ask Windows to change them. A window is described by a dict: {'hwnd', 'title', 'pid', 'process', 'x', 'y', 'width', 'height', 'state'} where state is 'normal', 'minimized' or 'maximized'.

Because every file must work alone, each one carries its own copy of the small helper functions (window_info, list_windows, find_window, get_hwnd). Only the function named like the file is the file's real job. Every function accepts a title (part of it, any case) or a handle number. An unknown window raises LookupError, an empty title raises ValueError and a wrong type raises TypeError.

## Files in this folder
| File | Functions | What it does |
|---|---|---|
| [[window/list_windows\|list_windows.py]] | `list_windows`, `window_info`, `process_name` | Lists every open window that has a title, with program, position, size and state. |
| [[window/find_window\|find_window.py]] | `find_window`, `get_hwnd` | Finds a window by part of its title (any case) or by handle number. |
| [[window/focus_window\|focus_window.py]] | `focus_window` | Brings a window to the front and gives it the keyboard focus. |
| [[window/minimize_window\|minimize_window.py]] | `minimize_window` | Minimizes a window to the taskbar. |
| [[window/maximize_window\|maximize_window.py]] | `maximize_window` | Maximizes a window so it fills the screen. |
| [[window/restore_window\|restore_window.py]] | `restore_window` | Brings a minimized window back, or shrinks a maximized window to normal size. |
| [[window/close_window\|close_window.py]] | `close_window` | Closes a window politely, like clicking its X button. |
| [[window/move_window\|move_window.py]] | `move_window` | Moves a window so its top-left corner is at (x, y). |
| [[window/resize_window\|resize_window.py]] | `resize_window` | Sets the width and height of a window in pixels. |
| [[window/get_active_window\|get_active_window.py]] | `get_active_window` | Tells which window has the keyboard focus right now. |
| [[window/wait_for_window\|wait_for_window.py]] | `wait_for_window` | Waits until a window with a given title opens. |

## Names in pc_control.py
| Direct call | Guarded call |
|---|---|
| `pc.window.list_windows(...)` | `pc.run("window.list_windows", ...)` |
| `pc.window.find_window(...)` | `pc.run("window.find_window", ...)` |
| `pc.window.focus_window(...)` | `pc.run("window.focus_window", ...)` |
| `pc.window.minimize_window(...)` | `pc.run("window.minimize_window", ...)` |
| `pc.window.maximize_window(...)` | `pc.run("window.maximize_window", ...)` |
| `pc.window.restore_window(...)` | `pc.run("window.restore_window", ...)` |
| `pc.window.close_window(...)` | `pc.run("window.close_window", ...)` |
| `pc.window.move_window(...)` | `pc.run("window.move_window", ...)` |
| `pc.window.resize_window(...)` | `pc.run("window.resize_window", ...)` |
| `pc.window.get_active_window(...)` | `pc.run("window.get_active_window", ...)` |
| `pc.window.wait_for_window(...)` | `pc.run("window.wait_for_window", ...)` |

## What this folder is built on
- **Windows functions:** `AttachThreadInput`, `BringWindowToTop`, `CloseHandle`, `DwmGetWindowAttribute`, `EnumWindows`, `GetCurrentThreadId`, `GetForegroundWindow`, `GetWindowRect`, `GetWindowTextLengthW`, `GetWindowTextW`, `GetWindowThreadProcessId`, `IsIconic`, `IsWindow`, `IsWindowVisible`, `IsZoomed`, `OpenProcess`, `PostMessageW`, `QueryFullProcessImageNameW`, `SetForegroundWindow`, `SetProcessDpiAwareness`, `SetWindowPos`, `ShowWindow`
- **Third-party libraries:** none (Python standard library only)

## Tests
[[tests/test_window|test_window.py]] · registry checks in [[tests/test_pc_control]].
<!-- concepts-folder:start -->
## Concepts used in this folder
- [[06 - Concepts/Windows and handles|Windows, handles and window states]]
- [[06 - Concepts/Windows API|The Windows API (user32, kernel32, gdi32 ...)]]
- [[06 - Concepts/ctypes|ctypes (calling Windows from Python)]]
- [[06 - Concepts/Screen coordinates and DPI|Screen coordinates and display scaling (DPI)]]
- [[06 - Concepts/time - pausing and polling|time: pausing and polling]]
- [[06 - Concepts/try except finally|try / except / finally]]
- [[06 - Concepts/Input validation|Input validation]]
- [[06 - Concepts/Standalone file and demo guard|The standalone file and its demo guard]]

Each file's note explains how it uses them, with the real lines of code.
<!-- concepts-folder:end -->


Home: [[00 - MAIN INFO]] · How the files connect: [[04 - pc_control/pc_control]]
