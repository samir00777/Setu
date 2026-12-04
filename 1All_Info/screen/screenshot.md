---
title: "screenshot.py"
aliases:
  - "screenshot.py"
  - "screenshot"
type: "code-file"
project-folder: "screen"
path: "screen/screenshot.py"
source: "C:\\Users\\samir\\OneDrive\\Desktop\\BBT\\Voice-Controlled PC Assistant\\screen\\screenshot.py"
lines: 74
functions:
  - "check_region"
  - "monitor_rect"
  - "screenshot"
windows-api:
  - "EnumDisplayMonitors"
  - "GetSystemMetrics"
  - "SetProcessDpiAwareness"
libraries:
  - "PIL"
tested-by:
  - "[[tests/test_screen]]"
  - "[[tests/test_pc_control]]"
concepts:
  - "[[06 - Concepts/Pillow]]"
  - "[[06 - Concepts/Windows API]]"
  - "[[06 - Concepts/ctypes]]"
  - "[[06 - Concepts/Screen coordinates and DPI]]"
  - "[[06 - Concepts/Input validation]]"
  - "[[06 - Concepts/Standalone file and demo guard]]"
tags:
  - "voice-pc-assistant"
  - "code"
  - "folder/screen"
---
# screenshot.py

> Captures the whole desktop, one monitor or a region and returns a Pillow image (optionally saving it).

Part of [[03 - Folder overviews/Folder - screen|the screen folder]] · Project path `screen/screenshot.py` · Python 3.11 · 74 lines · **standalone file**: it imports no other project file.

## What it does
Captures the whole desktop, one monitor or a region and returns a Pillow image (optionally saving it).

## Functions
| Function | Signature | Meaning |
|---|---|---|
| `screenshot` | `screenshot(region=None, monitor=None, save_path=None)` | region is (x, y, width, height). |
| `monitor_rect` | `monitor_rect(number)` | rectangle of monitor 1, 2, ... |
| `check_region` | `check_region(region)` | validates a region. |

## How it works
Pillow's ImageGrab.grab copies the pixels of a rectangle from the screen (all monitors when asked). The result is converted to RGB. With save_path the image is also written to a file; the format follows the file extension.

<!-- concepts:start -->
## Concepts explained

> [!info] What this section is
> It explains, in plain language, every tool, library and Windows idea this file relies on. For each one you get **what it is**, then **exactly how this file uses it**, with the real lines of code. Longer versions with examples and common mistakes are in the concept notes (folder `06 - Concepts`).

**In this file:** [[06 - Concepts/Pillow|Pillow (images and screenshots)]] · [[06 - Concepts/Windows API|The Windows API (user32, kernel32, gdi32 ...)]] · [[06 - Concepts/ctypes|ctypes (calling Windows from Python)]] · [[06 - Concepts/Screen coordinates and DPI|Screen coordinates and display scaling (DPI)]] · [[06 - Concepts/Input validation|Input validation]] · [[06 - Concepts/Standalone file and demo guard|The standalone file and its demo guard]]

### 1. Pillow (images and screenshots)

**What it is.** Pillow is the Python imaging library (imported as `PIL`). `ImageGrab.grab(bbox)` copies the pixels of a rectangle from the screen into an *image object*. That object can be converted (`.convert("RGB")`), resized, saved to a file (the format follows the file extension: `.png`, `.jpg`) or handed to other tools such as OpenCV. All screenshot and OCR features start here.

**How this file uses it.** `ImageGrab.grab(bbox=(x, y, x + w, y + h), all_screens=True).convert("RGB")` captures the chosen rectangle; `save_path` (if given) is written with `image.save`. The region may be partly off-screen; Pillow still returns an image of the requested size.

**In the code:**

```python
# line 15
from PIL import ImageGrab

# line 66
    image = ImageGrab.grab(bbox=(x, y, x + w, y + h), all_screens=True).convert("RGB")

# line 68
        image.save(save_path)
```

*Full explanation with example and common mistakes: [[06 - Concepts/Pillow|Pillow]].*

### 2. The Windows API (user32, kernel32, gdi32 ...)

**What it is.** The *Windows API* (also called Win32) is the set of thousands of functions Windows offers to programs: open windows, read keys, draw pixels, query processes, change power state. They live in system libraries. This project calls only the handful it needs, always through `ctypes`, and every call is explained in the table of each file.

**How this file uses it.** This file calls the Windows functions listed below (libraries: `shcore`, `user32`). Each call goes through `ctypes`; the table says what every function does.

| Windows function | Library | What it does |
|---|---|---|
| `EnumDisplayMonitors` | user32 | Calls a function you supply once for every monitor, giving its rectangle. |
| `GetSystemMetrics` | user32 | Reads a system number: 0 and 1 are the main screen width and height; 76-79 are the position and size of the whole multi-monitor desktop. |
| `SetProcessDpiAwareness` | shcore | Tells Windows this program wants real pixels, not scaled ones (value 2 = aware of each monitor's scaling). |

*Full explanation with example and common mistakes: [[06 - Concepts/Windows API|Windows API]].*

### 3. ctypes (calling Windows from Python)

**What it is.** `ctypes` lets Python call functions that live in Windows' own system libraries (DLL files such as `user32.dll`) without installing anything. `ctypes.windll.user32` loads `user32.dll`; after that `user32.SetCursorPos(100, 200)` is an ordinary-looking Python call that moves the real cursor. This is how the mouse, keyboard, window, clipboard and screen files work.

**How this file uses it.** The file loads `shcore`, `user32` with `ctypes.windll` and calls their functions like Python functions. It declares `argtypes` / `restype` for functions that take handles or pointers, so values are passed correctly. It wraps a Python function with `ctypes.WINFUNCTYPE` so Windows can call it back (for every window or monitor).

**In the code:**

```python
# line 17
user32 = ctypes.windll.user32

# line 19
    ctypes.windll.shcore.SetProcessDpiAwareness(2)  # real pixels on high-DPI screens

# line 23
MONITORENUMPROC = ctypes.WINFUNCTYPE(
    ctypes.c_int, ctypes.c_void_p, ctypes.c_void_p, ctypes.POINTER(wintypes.RECT), ctypes.c_void_p
)

# line 26
user32.EnumDisplayMonitors.argtypes = [ctypes.c_void_p, ctypes.c_void_p, MONITORENUMPROC, ctypes.c_void_p]
```

*Full explanation with example and common mistakes: [[06 - Concepts/ctypes|ctypes]].*

### 4. Screen coordinates and display scaling (DPI)

**What it is.** Positions on the screen are counted in **pixels** from the top-left corner: x grows to the right, y grows **down**. On a PC with display scaling (for example 125 %), Windows can lie to a program and report "scaled" coordinates. The files in this project therefore call `SetProcessDpiAwareness(2)` first, which tells Windows: *give me the real pixels*. After that, every number from `GetSystemMetrics`, `GetCursorPos`, `GetWindowRect` or a screenshot refers to the same real pixel grid.

**How this file uses it.** At load time it calls `SetProcessDpiAwareness(2)` (inside `try/except`, because it can only be set once), so every position it reads or uses is a real pixel. `GetSystemMetrics` gives the size or position of the screen (0 and 1: main screen width and height; 76-79: the whole multi-monitor desktop). `EnumDisplayMonitors` visits each monitor to get its rectangle (a monitor left of or above the main one has negative numbers).

**In the code:**

```python
# line 19
    ctypes.windll.shcore.SetProcessDpiAwareness(2)  # real pixels on high-DPI screens

# line 26
user32.EnumDisplayMonitors.argtypes = [ctypes.c_void_p, ctypes.c_void_p, MONITORENUMPROC, ctypes.c_void_p]

# line 49
    user32.EnumDisplayMonitors(None, None, MONITORENUMPROC(callback), None)

# line 61
            region = (
                user32.GetSystemMetrics(76), user32.GetSystemMetrics(77),
                user32.GetSystemMetrics(78), user32.GetSystemMetrics(79),
            )
```

*Full explanation with example and common mistakes: [[06 - Concepts/Screen coordinates and DPI|Screen coordinates and DPI]].*

### 5. Input validation

**What it is.** *Check first, act second.* Before a function presses a key, moves the cursor, deletes a file or starts a program, it checks that every argument makes sense. A wrong command then stops with a clear error message instead of doing something half-way or something unwanted. The checks use `isinstance(...)` and `raise TypeError(...)` / `raise ValueError(...)`.

**How this file uses it.** Before anything is done, the file checks its arguments and raises a clear error for a wrong one. The errors it can raise by itself are listed below.

- line 35: `TypeError` - region must be (x, y, width, height), got ...
- line 37: `ValueError` - region width and height must be above 0, got ...
- line 51: `ValueError` - monitor ... does not exist (found ...)

*Full explanation with example and common mistakes: [[06 - Concepts/Input validation|Input validation]].*

### 6. The standalone file and its demo guard

**What it is.** Every project file ends with `if __name__ == "__main__":` followed by a small demo. Python sets the special name `__name__` to `"__main__"` only when the file is **run directly** (`python click.py`). When another program loads the file, `__name__` is the module's name and the block is skipped. So one file can be both a **library** (other code calls its functions) and a **runnable demo**.

**How this file uses it.** The file ends with a demo that runs only when you start the file directly. Because the file imports no other project file, it works alone.

```python
# line 72
if __name__ == "__main__":
    img = screenshot(save_path="screenshot_demo.png")
    print("saved screenshot_demo.png, size:", img.size)
```

*Full explanation with example and common mistakes: [[06 - Concepts/Standalone file and demo guard|Standalone file and demo guard]].*

<!-- concepts:end -->

## Windows API and libraries used
- **Windows functions called** (through Python's built-in `ctypes`): `EnumDisplayMonitors`, `GetSystemMetrics`, `SetProcessDpiAwareness`
- **Third-party libraries:** `PIL`
- No network call is made by the code in this file.

## Errors it handles
A region that is not four numbers raises TypeError; zero or negative width/height raises ValueError; a monitor that does not exist raises ValueError; a missing folder or an unknown extension in save_path raises the Pillow/OS error.

## How to call it
```python
img = pc.screen.screenshot()
img = pc.screen.screenshot(region=(100, 100, 400, 300), save_path='part.png')
```

Names in [[04 - pc_control/pc_control|pc_control.py]]:

| Direct call | Guarded call with logging | Function in this file |
|---|---|---|
| `pc.screen.screenshot(...)` | `pc.run("screen.screenshot", ...)` | `screenshot()` |

## Run this file alone
```powershell
cd screen
python screenshot.py
```
Most demos wait 3 seconds first, so you can click into a text box; the demo then uses the real mouse, keyboard or screen.

## Core code
```python
def screenshot(region=None, monitor=None, save_path=None):
    check_region(region)
    if region is None:
        if monitor is not None:
            region = monitor_rect(monitor)
        else:  # all monitors together
            region = (
                user32.GetSystemMetrics(76), user32.GetSystemMetrics(77),
                user32.GetSystemMetrics(78), user32.GetSystemMetrics(79),
            )
    x, y, w, h = region
    image = ImageGrab.grab(bbox=(x, y, x + w, y + h), all_screens=True).convert("RGB")
    if save_path:
        image.save(save_path)
    return image
```

> [!example]- Full code of screenshot.py (74 lines)
> ```python
> """screenshot.py - capture the full screen, one monitor, or a region.
>
> Standalone file. Run it with:  python screenshot.py
> Needs Pillow (already installed: pip install pillow).
>
> screenshot()                          -> all monitors together
> screenshot(monitor=1)                 -> monitor number 1 (1 = first)
> screenshot(region=(x, y, width, height))  -> only that rectangle
> screenshot(save_path="shot.png")      -> also save it to a file
> Returns a Pillow image.
> """
> import ctypes
> from ctypes import wintypes
>
> from PIL import ImageGrab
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
>
> def check_region(region):
>     if region is None:
>         return
>     if (not isinstance(region, (tuple, list)) or len(region) != 4
>             or not all(isinstance(v, (int, float)) and not isinstance(v, bool) for v in region)):
>         raise TypeError("region must be (x, y, width, height), got %r" % (region,))
>     if region[2] <= 0 or region[3] <= 0:
>         raise ValueError("region width and height must be above 0, got %r" % (region,))
>
>
> def monitor_rect(number):
>     """(x, y, width, height) of monitor `number` (1 = first)."""
>     found = []
>
>     def callback(hmonitor, hdc, rect, data):
>         r = rect.contents
>         found.append((r.left, r.top, r.right - r.left, r.bottom - r.top))
>         return 1
>
>     user32.EnumDisplayMonitors(None, None, MONITORENUMPROC(callback), None)
>     if not 1 <= number <= len(found):
>         raise ValueError("monitor %d does not exist (found %d)" % (number, len(found)))
>     return found[number - 1]
>
>
> def screenshot(region=None, monitor=None, save_path=None):
>     check_region(region)
>     if region is None:
>         if monitor is not None:
>             region = monitor_rect(monitor)
>         else:  # all monitors together
>             region = (
>                 user32.GetSystemMetrics(76), user32.GetSystemMetrics(77),
>                 user32.GetSystemMetrics(78), user32.GetSystemMetrics(79),
>             )
>     x, y, w, h = region
>     image = ImageGrab.grab(bbox=(x, y, x + w, y + h), all_screens=True).convert("RGB")
>     if save_path:
>         image.save(save_path)
>     return image
>
>
> if __name__ == "__main__":
>     img = screenshot(save_path="screenshot_demo.png")
>     print("saved screenshot_demo.png, size:", img.size)
> ```

## Tests
Checked by [[tests/test_screen|test_screen.py]], [[tests/test_pc_control|test_pc_control.py]]. See [[02 - Overview/Tests overview]].

## Related
- [[system/screenshot_save]] - save a full screenshot to a file
- [[screen/find_image]] - search inside a screenshot
- Same folder: [[screen/get_screen_size]], [[screen/get_pixel_color]], [[screen/read_text]], [[screen/find_text]], [[screen/find_image]], [[screen/wait_for_text]], [[screen/wait_for_image]]
- Folder overview: [[03 - Folder overviews/Folder - screen]] · Home: [[00 - MAIN INFO]]
