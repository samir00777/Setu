---
title: "hello2.py"
type: "other-code"
concepts:
  - "[[06 - Concepts/Windows API]]"
  - "[[06 - Concepts/ctypes]]"
  - "[[06 - Concepts/Screen coordinates and DPI]]"
  - "[[06 - Concepts/time - pausing and polling]]"
tags:
  - "voice-pc-assistant"
  - "other-files"
source: "C:\\Users\\samir\\OneDrive\\Desktop\\BBT\\Voice-Controlled PC Assistant\\hello2.py"
---
# hello2.py

> One of your earlier experiment scripts. Project path `hello2.py` (47 lines). **Not used by the project.**

## What it does
Finds every monitor with `EnumDisplayMonitors`, jumps the cursor to the top-left corner of the first one and glides it in 100 steps to the bottom-right corner of the second (or the opposite corner of the only monitor). An early test of cursor movement - the idea that became [[mouse/move]].

<!-- concepts:start -->
## Concepts explained

> [!info] What this section is
> It explains, in plain language, every tool, library and Windows idea this file relies on. For each one you get **what it is**, then **exactly how this file uses it**, with the real lines of code. Longer versions with examples and common mistakes are in the concept notes (folder `06 - Concepts`).

**In this file:** [[06 - Concepts/Windows API|The Windows API (user32, kernel32, gdi32 ...)]] · [[06 - Concepts/ctypes|ctypes (calling Windows from Python)]] · [[06 - Concepts/Screen coordinates and DPI|Screen coordinates and display scaling (DPI)]] · [[06 - Concepts/time - pausing and polling|time: pausing and polling]]

### 1. The Windows API (user32, kernel32, gdi32 ...)

**What it is.** The *Windows API* (also called Win32) is the set of thousands of functions Windows offers to programs: open windows, read keys, draw pixels, query processes, change power state. They live in system libraries. This project calls only the handful it needs, always through `ctypes`, and every call is explained in the table of each file.

**How this file uses it.** This file calls the Windows functions listed below (libraries: `user32`). Each call goes through `ctypes`; the table says what every function does.

| Windows function | Library | What it does |
|---|---|---|
| `EnumDisplayMonitors` | user32 | Calls a function you supply once for every monitor, giving its rectangle. |
| `SetCursorPos` | user32 | Moves the mouse cursor to the screen point (x, y). |
| `SetProcessDPIAware` | user32 | The older call with the same purpose as SetProcessDpiAwareness: ask for real (unscaled) pixel coordinates. |

*Full explanation with example and common mistakes: [[06 - Concepts/Windows API|Windows API]].*

### 2. ctypes (calling Windows from Python)

**What it is.** `ctypes` lets Python call functions that live in Windows' own system libraries (DLL files such as `user32.dll`) without installing anything. `ctypes.windll.user32` loads `user32.dll`; after that `user32.SetCursorPos(100, 200)` is an ordinary-looking Python call that moves the real cursor. This is how the mouse, keyboard, window, clipboard and screen files work.

**How this file uses it.** The file loads `user32` with `ctypes.windll` and calls its functions like Python functions. It wraps a Python function with `ctypes.WINFUNCTYPE` so Windows can call it back (for every window or monitor).

**In the code:**

```python
# line 5
user32 = ctypes.windll.user32

# line 11
MonitorEnumProc = ctypes.WINFUNCTYPE(
    ctypes.c_int, wintypes.HMONITOR, wintypes.HDC,
    ctypes.POINTER(wintypes.RECT), wintypes.LPARAM
)
```

*Full explanation with example and common mistakes: [[06 - Concepts/ctypes|ctypes]].*

### 3. Screen coordinates and display scaling (DPI)

**What it is.** Positions on the screen are counted in **pixels** from the top-left corner: x grows to the right, y grows **down**. On a PC with display scaling (for example 125 %), Windows can lie to a program and report "scaled" coordinates. The files in this project therefore call `SetProcessDpiAwareness(2)` first, which tells Windows: *give me the real pixels*. After that, every number from `GetSystemMetrics`, `GetCursorPos`, `GetWindowRect` or a screenshot refers to the same real pixel grid.

**How this file uses it.** `EnumDisplayMonitors` visits each monitor to get its rectangle (a monitor left of or above the main one has negative numbers).

**In the code:**

```python
# line 21
user32.EnumDisplayMonitors(0, 0, MonitorEnumProc(callback), 0)
```

*Full explanation with example and common mistakes: [[06 - Concepts/Screen coordinates and DPI|Screen coordinates and DPI]].*

### 4. time: pausing and polling

**What it is.** `time.sleep(seconds)` pauses the program, and `time.time()` reads the clock. Together they make two patterns used all over this project: a **short pause** so another program has time to react (for example 0.05 s after moving the cursor), and **polling** - checking something again and again until it is true or a deadline passes (for example waiting for a window to open).

**How this file uses it.** This file uses `time.sleep(...)` pauses so the other program has time to react or so a waiting loop does not use the whole processor.

**In the code:**

```python
# line 37
time.sleep(1)

# line 45
    time.sleep(0.01)
```

*Full explanation with example and common mistakes: [[06 - Concepts/time - pausing and polling|time - pausing and polling]].*

<!-- concepts:end -->

> [!example]- Full code of hello2.py
> ```python
> import ctypes
> import time
> from ctypes import wintypes
>
> user32 = ctypes.windll.user32
> user32.SetProcessDPIAware()   # get real pixel coordinates on scaled displays
>
> # Find all monitors
> monitors = []
>
> MonitorEnumProc = ctypes.WINFUNCTYPE(
>     ctypes.c_int, wintypes.HMONITOR, wintypes.HDC,
>     ctypes.POINTER(wintypes.RECT), wintypes.LPARAM
> )
>
> def callback(hmonitor, hdc, rect, lparam):
>     r = rect.contents
>     monitors.append((r.left, r.top, r.right, r.bottom))
>     return 1
>
> user32.EnumDisplayMonitors(0, 0, MonitorEnumProc(callback), 0)
>
> print("Displays found:", monitors)
>
> if len(monitors) < 2:
>     print("Only one display found, so moving between its own corners.")
>     left, top, right, bottom = monitors[0]
>     start = (left, top)
>     end = (right - 1, bottom - 1)
> else:
>     # Display 1 top-left  ->  Display 2 bottom-right
>     start = (monitors[0][0], monitors[0][1])
>     end = (monitors[1][2] - 1, monitors[1][3] - 1)
>
> # Jump to the start corner
> user32.SetCursorPos(*start)
> time.sleep(1)
>
> # Smoothly glide to the end corner
> steps = 100
> for i in range(steps + 1):
>     x = int(start[0] + (end[0] - start[0]) * i / steps)
>     y = int(start[1] + (end[1] - start[1]) * i / steps)
>     user32.SetCursorPos(x, y)
>     time.sleep(0.01)
>
> print("Done:", end)
> ```

Home: [[00 - MAIN INFO]] · All items: [[02 - Overview/Project structure]]
