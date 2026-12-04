---
title: "pywin32 (win32gui)"
aliases:
  - "pywin32 (win32gui)"
  - "pywin32"
type: "concept"
kind: "Third-party library"
used-in-files: 1
tags:
  - "voice-pc-assistant"
  - "concept"
---
# pywin32 (win32gui)

> `pywin32` is a Python wrapper around many Windows functions.

*Third-party library* · used by **1** files of this project · [[06 - Concepts/Concepts index|all concepts]] · Home: [[00 - MAIN INFO]]

## What it is
`pywin32` is a Python wrapper around many Windows functions. The experiment `hello3.py` uses its `win32gui.FindWindow(class_name, None)` to find the taskbar window. The project's own files do not use pywin32; they call the same kind of Windows functions through `ctypes` instead, so nothing extra has to be installed.

A *window class* such as `Shell_TrayWnd` names the kind of window (the main taskbar); `Shell_SecondaryTrayWnd` is the taskbar on a second monitor.

## A small example
```python
import win32gui
hwnd = win32gui.FindWindow("Shell_TrayWnd", None)
print(hwnd)             # the taskbar window handle, or 0
```

## Common mistakes and limits
- Needs the `pywin32` package installed.

## How this project uses it
| File | How it uses it |
|---|---|
| [[05 - Other files and folders/hello3.py\|hello3.py]] | `win32gui.FindWindow(cls, None)` looks up a top-level window by its class name: `Shell_TrayWnd` (the main taskbar) and `Shell_SecondaryTrayWnd` (the taskbar on a second monitor). |

## Related concepts
[[06 - Concepts/ctypes|ctypes (calling Windows from Python)]] · [[06 - Concepts/pywinauto and UI Automation|pywinauto and UI Automation (pressing buttons by name)]] · [[06 - Concepts/Windows and handles|Windows, handles and window states]]

## Where to learn more
pywin32 documentation: `win32gui`. (Search for that name; the official documentation is the reference.)
