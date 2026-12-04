---
title: "get_screen_size.py"
aliases:
  - "get_screen_size.py"
  - "get_screen_size"
type: "code-file"
project-folder: "screen"
path: "screen/get_screen_size.py"
source: "C:\\Users\\samir\\OneDrive\\Desktop\\BBT\\Voice-Controlled PC Assistant\\screen\\get_screen_size.py"
lines: 63
functions:
  - "get_monitors"
  - "get_screen_size"
windows-api:
  - "EnumDisplayMonitors"
  - "GetSystemMetrics"
  - "SetProcessDpiAwareness"
libraries: []
tested-by:
  - "[[tests/test_screen]]"
  - "[[tests/test_pc_control]]"
concepts:
  - "[[06 - Concepts/Windows API]]"
  - "[[06 - Concepts/ctypes]]"
  - "[[06 - Concepts/Screen coordinates and DPI]]"
  - "[[06 - Concepts/Standalone file and demo guard]]"
tags:
  - "voice-pc-assistant"
  - "code"
  - "folder/screen"
---
# get_screen_size.py

> Screen resolution and the layout of all monitors.

Part of [[03 - Folder overviews/Folder - screen|the screen folder]] · Project path `screen/get_screen_size.py` · Python 3.11 · 63 lines · **standalone file**: it imports no other project file.

## What it does
Screen resolution and the layout of all monitors.

## Functions
| Function | Signature | Meaning |
|---|---|---|
| `get_screen_size` | `get_screen_size()` | {'width', 'height', 'virtual', 'monitors'}. |
| `get_monitors` | `get_monitors()` | a list with one dict per monitor (index, x, y, width, height, primary). |

## How it works
GetSystemMetrics(0/1) gives the main monitor size; metrics 76-79 give the virtual desktop that spans every monitor. EnumDisplayMonitors visits each monitor and returns its rectangle. The monitor at (0, 0) is the primary one; a monitor to the left of or above it has negative x or y.

<!-- concepts:start -->
## Concepts explained

> [!info] What this section is
> It explains, in plain language, every tool, library and Windows idea this file relies on. For each one you get **what it is**, then **exactly how this file uses it**, with the real lines of code. Longer versions with examples and common mistakes are in the concept notes (folder `06 - Concepts`).

**In this file:** [[06 - Concepts/Windows API|The Windows API (user32, kernel32, gdi32 ...)]] · [[06 - Concepts/ctypes|ctypes (calling Windows from Python)]] · [[06 - Concepts/Screen coordinates and DPI|Screen coordinates and display scaling (DPI)]] · [[06 - Concepts/Standalone file and demo guard|The standalone file and its demo guard]]

### 1. The Windows API (user32, kernel32, gdi32 ...)

**What it is.** The *Windows API* (also called Win32) is the set of thousands of functions Windows offers to programs: open windows, read keys, draw pixels, query processes, change power state. They live in system libraries. This project calls only the handful it needs, always through `ctypes`, and every call is explained in the table of each file.

**How this file uses it.** This file calls the Windows functions listed below (libraries: `shcore`, `user32`). Each call goes through `ctypes`; the table says what every function does.

| Windows function | Library | What it does |
|---|---|---|
| `EnumDisplayMonitors` | user32 | Calls a function you supply once for every monitor, giving its rectangle. |
| `GetSystemMetrics` | user32 | Reads a system number: 0 and 1 are the main screen width and height; 76-79 are the position and size of the whole multi-monitor desktop. |
| `SetProcessDpiAwareness` | shcore | Tells Windows this program wants real pixels, not scaled ones (value 2 = aware of each monitor's scaling). |

*Full explanation with example and common mistakes: [[06 - Concepts/Windows API|Windows API]].*

### 2. ctypes (calling Windows from Python)

**What it is.** `ctypes` lets Python call functions that live in Windows' own system libraries (DLL files such as `user32.dll`) without installing anything. `ctypes.windll.user32` loads `user32.dll`; after that `user32.SetCursorPos(100, 200)` is an ordinary-looking Python call that moves the real cursor. This is how the mouse, keyboard, window, clipboard and screen files work.

**How this file uses it.** The file loads `shcore`, `user32` with `ctypes.windll` and calls their functions like Python functions. It declares `argtypes` / `restype` for functions that take handles or pointers, so values are passed correctly. It wraps a Python function with `ctypes.WINFUNCTYPE` so Windows can call it back (for every window or monitor).

**In the code:**

```python
# line 11
user32 = ctypes.windll.user32

# line 13
    ctypes.windll.shcore.SetProcessDpiAwareness(2)  # real pixels on high-DPI screens

# line 17
MONITORENUMPROC = ctypes.WINFUNCTYPE(
    ctypes.c_int, ctypes.c_void_p, ctypes.c_void_p, ctypes.POINTER(wintypes.RECT), ctypes.c_void_p
)

# line 20
user32.EnumDisplayMonitors.argtypes = [ctypes.c_void_p, ctypes.c_void_p, MONITORENUMPROC, ctypes.c_void_p]
```

*Full explanation with example and common mistakes: [[06 - Concepts/ctypes|ctypes]].*

### 3. Screen coordinates and display scaling (DPI)

**What it is.** Positions on the screen are counted in **pixels** from the top-left corner: x grows to the right, y grows **down**. On a PC with display scaling (for example 125 %), Windows can lie to a program and report "scaled" coordinates. The files in this project therefore call `SetProcessDpiAwareness(2)` first, which tells Windows: *give me the real pixels*. After that, every number from `GetSystemMetrics`, `GetCursorPos`, `GetWindowRect` or a screenshot refers to the same real pixel grid.

**How this file uses it.** At load time it calls `SetProcessDpiAwareness(2)` (inside `try/except`, because it can only be set once), so every position it reads or uses is a real pixel. `GetSystemMetrics` gives the size or position of the screen (0 and 1: main screen width and height; 76-79: the whole multi-monitor desktop). `EnumDisplayMonitors` visits each monitor to get its rectangle (a monitor left of or above the main one has negative numbers).

**In the code:**

```python
# line 13
    ctypes.windll.shcore.SetProcessDpiAwareness(2)  # real pixels on high-DPI screens

# line 20
user32.EnumDisplayMonitors.argtypes = [ctypes.c_void_p, ctypes.c_void_p, MONITORENUMPROC, ctypes.c_void_p]

# line 32
    user32.EnumDisplayMonitors(None, None, MONITORENUMPROC(callback), None)

# line 46
        "width": user32.GetSystemMetrics(0),
```

*Full explanation with example and common mistakes: [[06 - Concepts/Screen coordinates and DPI|Screen coordinates and DPI]].*

### 4. The standalone file and its demo guard

**What it is.** Every project file ends with `if __name__ == "__main__":` followed by a small demo. Python sets the special name `__name__` to `"__main__"` only when the file is **run directly** (`python click.py`). When another program loads the file, `__name__` is the module's name and the block is skipped. So one file can be both a **library** (other code calls its functions) and a **runnable demo**.

**How this file uses it.** The file ends with a demo that runs only when you start the file directly. Because the file imports no other project file, it works alone.

```python
# line 58
if __name__ == "__main__":
    info = get_screen_size()
    print("Main screen :", info["width"], "x", info["height"])
    print("All monitors:", info["virtual"])
    for m in info["monitors"]:
        print(" monitor", m["index"], m)
```

*Full explanation with example and common mistakes: [[06 - Concepts/Standalone file and demo guard|Standalone file and demo guard]].*

<!-- concepts:end -->

## Windows API and libraries used
- **Windows functions called** (through Python's built-in `ctypes`): `EnumDisplayMonitors`, `GetSystemMetrics`, `SetProcessDpiAwareness`
- No network call is made by the code in this file.

## Errors it handles
None - these are read-only queries.

## How to call it
```python
info = pc.screen.get_screen_size()
print(info['width'], info['height'])   # 1920 1080
```

Names in [[04 - pc_control/pc_control|pc_control.py]]:

| Direct call | Guarded call with logging | Function in this file |
|---|---|---|
| `pc.screen.get_screen_size(...)` | `pc.run("screen.get_screen_size", ...)` | `get_screen_size()` |
| `pc.screen.get_monitors(...)` | `pc.run("screen.get_monitors", ...)` | `get_monitors()` |

## Run this file alone
```powershell
cd screen
python get_screen_size.py
```
Most demos wait 3 seconds first, so you can click into a text box; the demo then uses the real mouse, keyboard or screen.

## Core code
```python
def get_screen_size():
    return {
        "width": user32.GetSystemMetrics(0),
        "height": user32.GetSystemMetrics(1),
        "virtual": (
            user32.GetSystemMetrics(76),
            user32.GetSystemMetrics(77),
            user32.GetSystemMetrics(78),
            user32.GetSystemMetrics(79),
        ),
        "monitors": get_monitors(),
    }
```

> [!example]- Full code of get_screen_size.py (63 lines)
> ```python
> """get_screen_size.py - screen resolution and monitor layout.
>
> Standalone file. Run it with:  python get_screen_size.py
> Needs nothing except Python (Windows API through ctypes).
> All positions are real screen pixels, (0, 0) = top-left of the main monitor.
> A monitor left of or above the main one has negative x or y.
> """
> import ctypes
> from ctypes import wintypes
>
> user32 = ctypes.windll.user32
> try:
>     ctypes.windll.shcore.SetProcessDpiAwareness(2)  # real pixels on high-DPI screens
> except Exception:
>     pass
>
> MONITORENUMPROC = ctypes.WINFUNCTYPE(
>     ctypes.c_int, ctypes.c_void_p, ctypes.c_void_p, ctypes.POINTER(wintypes.RECT), ctypes.c_void_p
> )
> user32.EnumDisplayMonitors.argtypes = [ctypes.c_void_p, ctypes.c_void_p, MONITORENUMPROC, ctypes.c_void_p]
>
>
> def get_monitors():
>     """List every monitor: [{'index', 'x', 'y', 'width', 'height', 'primary'}, ...]."""
>     found = []
>
>     def callback(hmonitor, hdc, rect, data):
>         r = rect.contents
>         found.append((r.left, r.top, r.right - r.left, r.bottom - r.top))
>         return 1
>
>     user32.EnumDisplayMonitors(None, None, MONITORENUMPROC(callback), None)
>     return [
>         {"index": i + 1, "x": x, "y": y, "width": w, "height": h, "primary": (x == 0 and y == 0)}
>         for i, (x, y, w, h) in enumerate(found)
>     ]
>
>
> def get_screen_size():
>     """Return the layout:
>     {'width', 'height'}  -> main monitor size
>     {'virtual'}          -> (x, y, width, height) of all monitors together
>     {'monitors'}         -> list from get_monitors()
>     """
>     return {
>         "width": user32.GetSystemMetrics(0),
>         "height": user32.GetSystemMetrics(1),
>         "virtual": (
>             user32.GetSystemMetrics(76),
>             user32.GetSystemMetrics(77),
>             user32.GetSystemMetrics(78),
>             user32.GetSystemMetrics(79),
>         ),
>         "monitors": get_monitors(),
>     }
>
>
> if __name__ == "__main__":
>     info = get_screen_size()
>     print("Main screen :", info["width"], "x", info["height"])
>     print("All monitors:", info["virtual"])
>     for m in info["monitors"]:
>         print(" monitor", m["index"], m)
> ```

## Tests
Checked by [[tests/test_screen|test_screen.py]], [[tests/test_pc_control|test_pc_control.py]]. See [[02 - Overview/Tests overview]].

## Related
- [[mouse/move]] - uses screen coordinates
- Same folder: [[screen/screenshot]], [[screen/get_pixel_color]], [[screen/read_text]], [[screen/find_text]], [[screen/find_image]], [[screen/wait_for_text]], [[screen/wait_for_image]]
- Folder overview: [[03 - Folder overviews/Folder - screen]] · Home: [[00 - MAIN INFO]]
