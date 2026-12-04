---
title: "screenshot_save.py"
aliases:
  - "screenshot_save.py"
  - "screenshot_save"
type: "code-file"
project-folder: "system"
path: "system/screenshot_save.py"
source: "C:\\Users\\samir\\OneDrive\\Desktop\\BBT\\Voice-Controlled PC Assistant\\system\\screenshot_save.py"
lines: 44
functions:
  - "screenshot_save"
windows-api:
  - "GetSystemMetrics"
  - "SetProcessDpiAwareness"
libraries:
  - "PIL"
tested-by:
  - "[[tests/test_system]]"
  - "[[tests/test_pc_control]]"
concepts:
  - "[[06 - Concepts/Pillow]]"
  - "[[06 - Concepts/Windows API]]"
  - "[[06 - Concepts/ctypes]]"
  - "[[06 - Concepts/Screen coordinates and DPI]]"
  - "[[06 - Concepts/os module and paths]]"
  - "[[06 - Concepts/Input validation]]"
  - "[[06 - Concepts/Standalone file and demo guard]]"
tags:
  - "voice-pc-assistant"
  - "code"
  - "folder/system"
---
# screenshot_save.py

> Takes a screenshot and saves it as a PNG file.

Part of [[03 - Folder overviews/Folder - system|the system folder]] · Project path `system/screenshot_save.py` · Python 3.11 · 44 lines · **standalone file**: it imports no other project file.

## What it does
Takes a screenshot and saves it as a PNG file.

## Functions
| Function | Signature | Meaning |
|---|---|---|
| `screenshot_save` | `screenshot_save(path=None)` | the file path. |

## How it works
Captures the whole desktop with Pillow. Without a path the file goes to Pictures/Screenshots with the date and time as the name; two screenshots in the same second get _1, _2 ... so the second never overwrites the first (a test found that bug). Missing folders are created.

<!-- concepts:start -->
## Concepts explained

> [!info] What this section is
> It explains, in plain language, every tool, library and Windows idea this file relies on. For each one you get **what it is**, then **exactly how this file uses it**, with the real lines of code. Longer versions with examples and common mistakes are in the concept notes (folder `06 - Concepts`).

**In this file:** [[06 - Concepts/Pillow|Pillow (images and screenshots)]] · [[06 - Concepts/Windows API|The Windows API (user32, kernel32, gdi32 ...)]] · [[06 - Concepts/ctypes|ctypes (calling Windows from Python)]] · [[06 - Concepts/Screen coordinates and DPI|Screen coordinates and display scaling (DPI)]] · [[06 - Concepts/os module and paths|os and os.path (files and folders)]] · [[06 - Concepts/Input validation|Input validation]] · [[06 - Concepts/Standalone file and demo guard|The standalone file and its demo guard]]

### 1. Pillow (images and screenshots)

**What it is.** Pillow is the Python imaging library (imported as `PIL`). `ImageGrab.grab(bbox)` copies the pixels of a rectangle from the screen into an *image object*. That object can be converted (`.convert("RGB")`), resized, saved to a file (the format follows the file extension: `.png`, `.jpg`) or handed to other tools such as OpenCV. All screenshot and OCR features start here.

**How this file uses it.** `ImageGrab.grab(bbox=..., all_screens=True).convert("RGB").save(path)` captures the whole desktop and writes a PNG. Without a path the file goes to `Pictures/Screenshots` named by date and time; `_1`, `_2` ... are added when two are taken in the same second.

**In the code:**

```python
# line 13
from PIL import ImageGrab

# line 39
    ImageGrab.grab(bbox=(x, y, x + w, y + h), all_screens=True).convert("RGB").save(path)
```

*Full explanation with example and common mistakes: [[06 - Concepts/Pillow|Pillow]].*

### 2. The Windows API (user32, kernel32, gdi32 ...)

**What it is.** The *Windows API* (also called Win32) is the set of thousands of functions Windows offers to programs: open windows, read keys, draw pixels, query processes, change power state. They live in system libraries. This project calls only the handful it needs, always through `ctypes`, and every call is explained in the table of each file.

**How this file uses it.** This file calls the Windows functions listed below (libraries: `shcore`, `user32`). Each call goes through `ctypes`; the table says what every function does.

| Windows function | Library | What it does |
|---|---|---|
| `GetSystemMetrics` | user32 | Reads a system number: 0 and 1 are the main screen width and height; 76-79 are the position and size of the whole multi-monitor desktop. |
| `SetProcessDpiAwareness` | shcore | Tells Windows this program wants real pixels, not scaled ones (value 2 = aware of each monitor's scaling). |

*Full explanation with example and common mistakes: [[06 - Concepts/Windows API|Windows API]].*

### 3. ctypes (calling Windows from Python)

**What it is.** `ctypes` lets Python call functions that live in Windows' own system libraries (DLL files such as `user32.dll`) without installing anything. `ctypes.windll.user32` loads `user32.dll`; after that `user32.SetCursorPos(100, 200)` is an ordinary-looking Python call that moves the real cursor. This is how the mouse, keyboard, window, clipboard and screen files work.

**How this file uses it.** The file loads `shcore`, `user32` with `ctypes.windll` and calls their functions like Python functions.

**In the code:**

```python
# line 15
user32 = ctypes.windll.user32

# line 17
    ctypes.windll.shcore.SetProcessDpiAwareness(2)  # real pixels on high-DPI screens
```

*Full explanation with example and common mistakes: [[06 - Concepts/ctypes|ctypes]].*

### 4. Screen coordinates and display scaling (DPI)

**What it is.** Positions on the screen are counted in **pixels** from the top-left corner: x grows to the right, y grows **down**. On a PC with display scaling (for example 125 %), Windows can lie to a program and report "scaled" coordinates. The files in this project therefore call `SetProcessDpiAwareness(2)` first, which tells Windows: *give me the real pixels*. After that, every number from `GetSystemMetrics`, `GetCursorPos`, `GetWindowRect` or a screenshot refers to the same real pixel grid.

**How this file uses it.** At load time it calls `SetProcessDpiAwareness(2)` (inside `try/except`, because it can only be set once), so every position it reads or uses is a real pixel. `GetSystemMetrics` gives the size or position of the screen (0 and 1: main screen width and height; 76-79: the whole multi-monitor desktop).

**In the code:**

```python
# line 17
    ctypes.windll.shcore.SetProcessDpiAwareness(2)  # real pixels on high-DPI screens

# line 37
    x, y = user32.GetSystemMetrics(76), user32.GetSystemMetrics(77)

# line 38
    w, h = user32.GetSystemMetrics(78), user32.GetSystemMetrics(79)
```

*Full explanation with example and common mistakes: [[06 - Concepts/Screen coordinates and DPI|Screen coordinates and DPI]].*

### 5. os and os.path (files and folders)

**What it is.** The `os` module talks to the operating system about files, folders and processes. `os.path` builds and checks file paths. The project uses it to create folders, walk through a folder tree, open a file with its default program, test whether a path exists, expand `~` to your user folder, and remove temporary files.

**How this file uses it.** Functions used in this file: `os.makedirs`, `os.path.abspath`, `os.path.dirname`, `os.path.exists`, `os.path.expanduser`, `os.path.isdir`, `os.path.join`.

| Function | What it does |
|---|---|
| `os.makedirs` | Creates a folder and any missing parent folders. |
| `os.path.abspath` | Turns a path into a full absolute path. |
| `os.path.dirname` | The folder part of a path. |
| `os.path.exists` | True if the path exists. |
| `os.path.expanduser` | Replaces `~` with your user folder. |
| `os.path.isdir` | True if the path is an existing folder. |
| `os.path.join` | Joins path parts with the correct separator. |

**In the code:**

```python
# line 24
        folder = os.path.join(os.path.expanduser("~"), "Pictures", "Screenshots")

# line 25
        os.makedirs(folder, exist_ok=True)

# line 27
        path, n = os.path.join(folder, base + ".png"), 1

# line 28
        while os.path.exists(path):  # two screenshots in one second get _1, _2, ...
```

*Full explanation with example and common mistakes: [[06 - Concepts/os module and paths|os module and paths]].*

### 6. Input validation

**What it is.** *Check first, act second.* Before a function presses a key, moves the cursor, deletes a file or starts a program, it checks that every argument makes sense. A wrong command then stops with a clear error message instead of doing something half-way or something unwanted. The checks use `isinstance(...)` and `raise TypeError(...)` / `raise ValueError(...)`.

**How this file uses it.** Before anything is done, the file checks its arguments and raises a clear error for a wrong one. The errors it can raise by itself are listed below.

- line 32: `TypeError` - path must be text, got ...
- line 35: `IsADirectoryError` - ... is a folder - give a file name such as shot.png

*Full explanation with example and common mistakes: [[06 - Concepts/Input validation|Input validation]].*

### 7. The standalone file and its demo guard

**What it is.** Every project file ends with `if __name__ == "__main__":` followed by a small demo. Python sets the special name `__name__` to `"__main__"` only when the file is **run directly** (`python click.py`). When another program loads the file, `__name__` is the module's name and the block is skipped. So one file can be both a **library** (other code calls its functions) and a **runnable demo**.

**How this file uses it.** The file ends with a demo that runs only when you start the file directly. Because the file imports no other project file, it works alone.

```python
# line 43
if __name__ == "__main__":
    print(screenshot_save())
```

*Full explanation with example and common mistakes: [[06 - Concepts/Standalone file and demo guard|Standalone file and demo guard]].*

<!-- concepts:end -->

## Windows API and libraries used
- **Windows functions called** (through Python's built-in `ctypes`): `GetSystemMetrics`, `SetProcessDpiAwareness`
- **Third-party libraries:** `PIL`
- No network call is made by the code in this file.

## Errors it handles
A folder instead of a file name raises IsADirectoryError; non-text raises TypeError; an unknown extension raises ValueError.

## How to call it
```python
print(pc.system.screenshot_save())
```

Names in [[04 - pc_control/pc_control|pc_control.py]]:

| Direct call | Guarded call with logging | Function in this file |
|---|---|---|
| `pc.system.screenshot_save(...)` | `pc.run("system.screenshot_save", ...)` | `screenshot_save()` |

## Run this file alone
```powershell
cd system
python screenshot_save.py
```
Most demos wait 3 seconds first, so you can click into a text box; the demo then uses the real mouse, keyboard or screen.

## Core code
```python
def screenshot_save(path=None):
    if path is None:
        folder = os.path.join(os.path.expanduser("~"), "Pictures", "Screenshots")
        os.makedirs(folder, exist_ok=True)
        base = time.strftime("screenshot_%Y%m%d_%H%M%S")
        path, n = os.path.join(folder, base + ".png"), 1
        while os.path.exists(path):  # two screenshots in one second get _1, _2, ...
            path = os.path.join(folder, "%s_%d.png" % (base, n))
            n += 1
    elif not isinstance(path, (str, os.PathLike)):
        raise TypeError("path must be text, got %r" % type(path).__name__)
    path = os.path.abspath(path)
    if os.path.isdir(path):
        raise IsADirectoryError("%s is a folder - give a file name such as shot.png" % path)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    x, y = user32.GetSystemMetrics(76), user32.GetSystemMetrics(77)
    w, h = user32.GetSystemMetrics(78), user32.GetSystemMetrics(79)
    ImageGrab.grab(bbox=(x, y, x + w, y + h), all_screens=True).convert("RGB").save(path)
    return path
```

> [!example]- Full code of screenshot_save.py (44 lines)
> ```python
> """screenshot_save.py - take a screenshot and save it as a PNG file.
>
> Standalone file. Run it with:  python screenshot_save.py
> Needs Pillow (already installed: pip install pillow).
> screenshot_save()                    -> saves in Pictures/Screenshots with the date and time as name
> screenshot_save("C:/Temp/a.png")     -> saves there
> Returns the file path.
> """
> import ctypes
> import os
> import time
>
> from PIL import ImageGrab
>
> user32 = ctypes.windll.user32
> try:
>     ctypes.windll.shcore.SetProcessDpiAwareness(2)  # real pixels on high-DPI screens
> except Exception:
>     pass
>
>
> def screenshot_save(path=None):
>     if path is None:
>         folder = os.path.join(os.path.expanduser("~"), "Pictures", "Screenshots")
>         os.makedirs(folder, exist_ok=True)
>         base = time.strftime("screenshot_%Y%m%d_%H%M%S")
>         path, n = os.path.join(folder, base + ".png"), 1
>         while os.path.exists(path):  # two screenshots in one second get _1, _2, ...
>             path = os.path.join(folder, "%s_%d.png" % (base, n))
>             n += 1
>     elif not isinstance(path, (str, os.PathLike)):
>         raise TypeError("path must be text, got %r" % type(path).__name__)
>     path = os.path.abspath(path)
>     if os.path.isdir(path):
>         raise IsADirectoryError("%s is a folder - give a file name such as shot.png" % path)
>     os.makedirs(os.path.dirname(path), exist_ok=True)
>     x, y = user32.GetSystemMetrics(76), user32.GetSystemMetrics(77)
>     w, h = user32.GetSystemMetrics(78), user32.GetSystemMetrics(79)
>     ImageGrab.grab(bbox=(x, y, x + w, y + h), all_screens=True).convert("RGB").save(path)
>     return path
>
>
> if __name__ == "__main__":
>     print(screenshot_save())
> ```

## Tests
Checked by [[tests/test_system|test_system.py]], [[tests/test_pc_control|test_pc_control.py]]. See [[02 - Overview/Tests overview]].

## Related
- [[screen/screenshot]] - capture without saving
- Same folder: [[system/get_volume]], [[system/set_volume]], [[system/mute_volume]], [[system/brightness_control]], [[system/lock_pc]], [[system/sleep_pc]], [[system/shutdown_pc]], [[system/restart_pc]], [[system/wifi_control]], [[system/bluetooth_control]], [[system/battery_status]]
- Folder overview: [[03 - Folder overviews/Folder - system]] · Home: [[00 - MAIN INFO]]
