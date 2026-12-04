---
title: "get_pixel_color.py"
aliases:
  - "get_pixel_color.py"
  - "get_pixel_color"
type: "code-file"
project-folder: "screen"
path: "screen/get_pixel_color.py"
source: "C:\\Users\\samir\\OneDrive\\Desktop\\BBT\\Voice-Controlled PC Assistant\\screen\\get_pixel_color.py"
lines: 48
functions:
  - "get_pixel_color"
  - "get_pixel_hex"
windows-api:
  - "GetCursorPos"
  - "GetDC"
  - "GetPixel"
  - "ReleaseDC"
  - "SetProcessDpiAwareness"
libraries: []
tested-by:
  - "[[tests/test_screen]]"
  - "[[tests/test_pc_control]]"
concepts:
  - "[[06 - Concepts/Windows API]]"
  - "[[06 - Concepts/ctypes]]"
  - "[[06 - Concepts/Screen coordinates and DPI]]"
  - "[[06 - Concepts/time - pausing and polling]]"
  - "[[06 - Concepts/try except finally]]"
  - "[[06 - Concepts/Standalone file and demo guard]]"
tags:
  - "voice-pc-assistant"
  - "code"
  - "folder/screen"
---
# get_pixel_color.py

> Reads the colour of one pixel on the screen.

Part of [[03 - Folder overviews/Folder - screen|the screen folder]] · Project path `screen/get_pixel_color.py` · Python 3.11 · 48 lines · **standalone file**: it imports no other project file.

## What it does
Reads the colour of one pixel on the screen.

## Functions
| Function | Signature | Meaning |
|---|---|---|
| `get_pixel_color` | `get_pixel_color(x, y)` | (r, g, b) or None outside the screen. |
| `get_pixel_hex` | `get_pixel_hex(x, y)` | the same as '#rrggbb'. |

## How it works
Uses the Windows GDI function GetPixel on the screen's device context, then splits the returned number into red, green and blue. Useful to check whether a button is highlighted, a light is on or a page has finished loading (a known colour appeared).

<!-- concepts:start -->
## Concepts explained

> [!info] What this section is
> It explains, in plain language, every tool, library and Windows idea this file relies on. For each one you get **what it is**, then **exactly how this file uses it**, with the real lines of code. Longer versions with examples and common mistakes are in the concept notes (folder `06 - Concepts`).

**In this file:** [[06 - Concepts/Windows API|The Windows API (user32, kernel32, gdi32 ...)]] · [[06 - Concepts/ctypes|ctypes (calling Windows from Python)]] · [[06 - Concepts/Screen coordinates and DPI|Screen coordinates and display scaling (DPI)]] · [[06 - Concepts/time - pausing and polling|time: pausing and polling]] · [[06 - Concepts/try except finally|try / except / finally]] · [[06 - Concepts/Standalone file and demo guard|The standalone file and its demo guard]]

### 1. The Windows API (user32, kernel32, gdi32 ...)

**What it is.** The *Windows API* (also called Win32) is the set of thousands of functions Windows offers to programs: open windows, read keys, draw pixels, query processes, change power state. They live in system libraries. This project calls only the handful it needs, always through `ctypes`, and every call is explained in the table of each file.

**How this file uses it.** This file calls the Windows functions listed below (libraries: `gdi32`, `shcore`, `user32`). Each call goes through `ctypes`; the table says what every function does.

| Windows function | Library | What it does |
|---|---|---|
| `GetCursorPos` | user32 | Reads where the cursor is now into a POINT record. |
| `GetDC` | user32 | Gets a \*device context\* for the screen - the handle needed to read pixels. |
| `GetPixel` | gdi32 | Reads the colour of one pixel from a device context; 0xFFFFFFFF means the point is outside the screen. |
| `ReleaseDC` | user32 | Gives the device context back to Windows. |
| `SetProcessDpiAwareness` | shcore | Tells Windows this program wants real pixels, not scaled ones (value 2 = aware of each monitor's scaling). |

*Full explanation with example and common mistakes: [[06 - Concepts/Windows API|Windows API]].*

### 2. ctypes (calling Windows from Python)

**What it is.** `ctypes` lets Python call functions that live in Windows' own system libraries (DLL files such as `user32.dll`) without installing anything. `ctypes.windll.user32` loads `user32.dll`; after that `user32.SetCursorPos(100, 200)` is an ordinary-looking Python call that moves the real cursor. This is how the mouse, keyboard, window, clipboard and screen files work.

**How this file uses it.** The file loads `gdi32`, `shcore`, `user32` with `ctypes.windll` and calls their functions like Python functions. It declares `argtypes` / `restype` for functions that take handles or pointers, so values are passed correctly. `ctypes.byref(...)` passes the address of a record that Windows fills in.

**In the code:**

```python
# line 10
user32 = ctypes.windll.user32

# line 11
gdi32 = ctypes.windll.gdi32

# line 13
    ctypes.windll.shcore.SetProcessDpiAwareness(2)  # real pixels on high-DPI screens

# line 17
user32.GetDC.restype = ctypes.c_void_p

# line 18
user32.GetDC.argtypes = [ctypes.c_void_p]
```

*Full explanation with example and common mistakes: [[06 - Concepts/ctypes|ctypes]].*

### 3. Screen coordinates and display scaling (DPI)

**What it is.** Positions on the screen are counted in **pixels** from the top-left corner: x grows to the right, y grows **down**. On a PC with display scaling (for example 125 %), Windows can lie to a program and report "scaled" coordinates. The files in this project therefore call `SetProcessDpiAwareness(2)` first, which tells Windows: *give me the real pixels*. After that, every number from `GetSystemMetrics`, `GetCursorPos`, `GetWindowRect` or a screenshot refers to the same real pixel grid.

**How this file uses it.** At load time it calls `SetProcessDpiAwareness(2)` (inside `try/except`, because it can only be set once), so every position it reads or uses is a real pixel.

**In the code:**

```python
# line 13
    ctypes.windll.shcore.SetProcessDpiAwareness(2)  # real pixels on high-DPI screens
```

*Full explanation with example and common mistakes: [[06 - Concepts/Screen coordinates and DPI|Screen coordinates and DPI]].*

### 4. time: pausing and polling

**What it is.** `time.sleep(seconds)` pauses the program, and `time.time()` reads the clock. Together they make two patterns used all over this project: a **short pause** so another program has time to react (for example 0.05 s after moving the cursor), and **polling** - checking something again and again until it is true or a deadline passes (for example waiting for a window to open).

**How this file uses it.** `time` is used only in the demo: it waits 3 seconds so you can hover over something before the colour under the cursor is read.

**In the code:**

```python
# line 45
    time.sleep(3)
```

*Full explanation with example and common mistakes: [[06 - Concepts/time - pausing and polling|time - pausing and polling]].*

### 5. try / except / finally

**What it is.** `try` runs code that might fail. `except` catches a failure, and `finally` is a block that runs **no matter what** - whether the code succeeded, failed or returned early. This project relies on `finally` for one important promise: *whatever you pressed, you let go*. A key, a mouse button, a clipboard, a temporary file or a browser connection is always released, even if an error happens in the middle.

**How this file uses it.** The `try ... finally` blocks below make sure something is always put back or cleaned up - a pressed key or button, a clipboard, a temporary file, a debugging session - even when an error happens in the middle.

```python
# line 28
    try:
        value = gdi32.GetPixel(hdc, int(x), int(y))
    finally:
        user32.ReleaseDC(None, hdc)
```

*Full explanation with example and common mistakes: [[06 - Concepts/try except finally|try except finally]].*

### 6. The standalone file and its demo guard

**What it is.** Every project file ends with `if __name__ == "__main__":` followed by a small demo. Python sets the special name `__name__` to `"__main__"` only when the file is **run directly** (`python click.py`). When another program loads the file, `__name__` is the module's name and the block is skipped. So one file can be both a **library** (other code calls its functions) and a **runnable demo**.

**How this file uses it.** The file ends with a demo that runs only when you start the file directly. Because the file imports no other project file, it works alone.

```python
# line 43
if __name__ == "__main__":
    print("Hover over something for 3 seconds...")
    time.sleep(3)
    pt = wintypes.POINT()
    user32.GetCursorPos(ctypes.byref(pt))
    print("Cursor at", (pt.x, pt.y), "colour:", get_pixel_color(pt.x, pt.y), get_pixel_hex(pt.x, pt.y))
```

*Full explanation with example and common mistakes: [[06 - Concepts/Standalone file and demo guard|Standalone file and demo guard]].*

<!-- concepts:end -->

## Windows API and libraries used
- **Windows functions called** (through Python's built-in `ctypes`): `GetCursorPos`, `GetDC`, `GetPixel`, `ReleaseDC`, `SetProcessDpiAwareness`
- No network call is made by the code in this file.

## Errors it handles
A point outside the screen returns None.

## How to call it
```python
print(pc.screen.get_pixel_color(100, 100))   # (255, 255, 255)
print(pc.screen.get_pixel_hex(100, 100))     # '#ffffff'
```

Names in [[04 - pc_control/pc_control|pc_control.py]]:

| Direct call | Guarded call with logging | Function in this file |
|---|---|---|
| `pc.screen.get_pixel_color(...)` | `pc.run("screen.get_pixel_color", ...)` | `get_pixel_color()` |
| `pc.screen.get_pixel_hex(...)` | `pc.run("screen.get_pixel_hex", ...)` | `get_pixel_hex()` |

## Run this file alone
```powershell
cd screen
python get_pixel_color.py
```
Most demos wait 3 seconds first, so you can click into a text box; the demo then uses the real mouse, keyboard or screen.

## Core code
```python
def get_pixel_color(x, y):
    hdc = user32.GetDC(None)
    try:
        value = gdi32.GetPixel(hdc, int(x), int(y))
    finally:
        user32.ReleaseDC(None, hdc)
    if value == 0xFFFFFFFF:
        return None
    return (value & 0xFF, (value >> 8) & 0xFF, (value >> 16) & 0xFF)
```

> [!example]- Full code of get_pixel_color.py (48 lines)
> ```python
> """get_pixel_color.py - read the colour of one pixel on the screen.
>
> Standalone file. Run it with:  python get_pixel_color.py
> Needs nothing except Python (Windows API through ctypes).
> """
> import ctypes
> import time
> from ctypes import wintypes
>
> user32 = ctypes.windll.user32
> gdi32 = ctypes.windll.gdi32
> try:
>     ctypes.windll.shcore.SetProcessDpiAwareness(2)  # real pixels on high-DPI screens
> except Exception:
>     pass
>
> user32.GetDC.restype = ctypes.c_void_p
> user32.GetDC.argtypes = [ctypes.c_void_p]
> user32.ReleaseDC.argtypes = [ctypes.c_void_p, ctypes.c_void_p]
> gdi32.GetPixel.restype = ctypes.c_uint
> gdi32.GetPixel.argtypes = [ctypes.c_void_p, ctypes.c_int, ctypes.c_int]
>
>
> def get_pixel_color(x, y):
>     """Return the colour at screen position (x, y) as (red, green, blue), 0-255 each.
>     Returns None if the point is outside the screen."""
>     hdc = user32.GetDC(None)
>     try:
>         value = gdi32.GetPixel(hdc, int(x), int(y))
>     finally:
>         user32.ReleaseDC(None, hdc)
>     if value == 0xFFFFFFFF:
>         return None
>     return (value & 0xFF, (value >> 8) & 0xFF, (value >> 16) & 0xFF)
>
>
> def get_pixel_hex(x, y):
>     """Same, as a hex string like '#1a2b3c'."""
>     c = get_pixel_color(x, y)
>     return None if c is None else "#%02x%02x%02x" % c
>
>
> if __name__ == "__main__":
>     print("Hover over something for 3 seconds...")
>     time.sleep(3)
>     pt = wintypes.POINT()
>     user32.GetCursorPos(ctypes.byref(pt))
>     print("Cursor at", (pt.x, pt.y), "colour:", get_pixel_color(pt.x, pt.y), get_pixel_hex(pt.x, pt.y))
> ```

## Tests
Checked by [[tests/test_screen|test_screen.py]], [[tests/test_pc_control|test_pc_control.py]]. See [[02 - Overview/Tests overview]].

## Related
- [[screen/screenshot]] - grab many pixels at once
- Same folder: [[screen/get_screen_size]], [[screen/screenshot]], [[screen/read_text]], [[screen/find_text]], [[screen/find_image]], [[screen/wait_for_text]], [[screen/wait_for_image]]
- Folder overview: [[03 - Folder overviews/Folder - screen]] · Home: [[00 - MAIN INFO]]
