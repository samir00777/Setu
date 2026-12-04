---
title: "wait_for_image.py"
aliases:
  - "wait_for_image.py"
  - "wait_for_image"
type: "code-file"
project-folder: "screen"
path: "screen/wait_for_image.py"
source: "C:\\Users\\samir\\OneDrive\\Desktop\\BBT\\Voice-Controlled PC Assistant\\screen\\wait_for_image.py"
lines: 80
functions:
  - "check_region"
  - "find_image"
  - "wait_for_image"
windows-api:
  - "GetSystemMetrics"
  - "SetProcessDpiAwareness"
libraries:
  - "PIL"
  - "cv2"
  - "numpy"
tested-by:
  - "[[tests/test_screen]]"
  - "[[tests/test_pc_control]]"
concepts:
  - "[[06 - Concepts/Pillow]]"
  - "[[06 - Concepts/OpenCV and NumPy]]"
  - "[[06 - Concepts/Windows API]]"
  - "[[06 - Concepts/ctypes]]"
  - "[[06 - Concepts/Screen coordinates and DPI]]"
  - "[[06 - Concepts/time - pausing and polling]]"
  - "[[06 - Concepts/Input validation]]"
  - "[[06 - Concepts/Standalone file and demo guard]]"
tags:
  - "voice-pc-assistant"
  - "code"
  - "folder/screen"
---
# wait_for_image.py

> Waits until a picture appears on the screen.

Part of [[03 - Folder overviews/Folder - screen|the screen folder]] · Project path `screen/wait_for_image.py` · Python 3.11 · 80 lines · **standalone file**: it imports no other project file.

## What it does
Waits until a picture appears on the screen.

## Functions
| Function | Signature | Meaning |
|---|---|---|
| `wait_for_image` | `wait_for_image(template_path, timeout=10, interval=0.5, region=None, threshold=0.8)` | wait_for_image(template_path, timeout=10, interval=0.5, region=None, threshold=0.8). |

## How it works
Same polling idea as wait_for_text, using find_image. Returns the centre (x, y) as soon as the picture is seen, or None when the timeout runs out.

<!-- concepts:start -->
## Concepts explained

> [!info] What this section is
> It explains, in plain language, every tool, library and Windows idea this file relies on. For each one you get **what it is**, then **exactly how this file uses it**, with the real lines of code. Longer versions with examples and common mistakes are in the concept notes (folder `06 - Concepts`).

**In this file:** [[06 - Concepts/Pillow|Pillow (images and screenshots)]] · [[06 - Concepts/OpenCV and NumPy|OpenCV and NumPy (finding a picture on the screen)]] · [[06 - Concepts/Windows API|The Windows API (user32, kernel32, gdi32 ...)]] · [[06 - Concepts/ctypes|ctypes (calling Windows from Python)]] · [[06 - Concepts/Screen coordinates and DPI|Screen coordinates and display scaling (DPI)]] · [[06 - Concepts/time - pausing and polling|time: pausing and polling]] · [[06 - Concepts/Input validation|Input validation]] · [[06 - Concepts/Standalone file and demo guard|The standalone file and its demo guard]]

### 1. Pillow (images and screenshots)

**What it is.** Pillow is the Python imaging library (imported as `PIL`). `ImageGrab.grab(bbox)` copies the pixels of a rectangle from the screen into an *image object*. That object can be converted (`.convert("RGB")`), resized, saved to a file (the format follows the file extension: `.png`, `.jpg`) or handed to other tools such as OpenCV. All screenshot and OCR features start here.

**How this file uses it.** `ImageGrab.grab(...)` provides a new screen picture for every check in the waiting loop.

**In the code:**

```python
# line 15
from PIL import ImageGrab

# line 48
    shot = ImageGrab.grab(bbox=(rx, ry, rx + rw, ry + rh), all_screens=True).convert("RGB")
```

*Full explanation with example and common mistakes: [[06 - Concepts/Pillow|Pillow]].*

### 2. OpenCV and NumPy (finding a picture on the screen)

**What it is.** `find_image` searches the screen for a small picture (an icon or a button) using OpenCV's *template matching*. The screen and the template are turned into arrays of numbers by NumPy; `cv2.matchTemplate` slides the template over every position of the screenshot and scores how well they match (0 = no match, 1 = perfect); `cv2.minMaxLoc` finds the best position. If the best score reaches the `threshold` (default 0.8) the centre of that spot is returned.

**How this file uses it.** Contains the same `find_image` code and repeats it every `interval` seconds until the picture is found or the timeout ends.

**In the code:**

```python
# line 44
    template = cv2.imdecode(np.fromfile(template_path, dtype=np.uint8), cv2.IMREAD_COLOR)

# line 49
    screen = cv2.cvtColor(np.array(shot), cv2.COLOR_RGB2BGR)

# line 54
    scores = cv2.matchTemplate(screen, template, cv2.TM_CCOEFF_NORMED)

# line 55
    _, best, _, (left, top) = cv2.minMaxLoc(scores)
```

*Full explanation with example and common mistakes: [[06 - Concepts/OpenCV and NumPy|OpenCV and NumPy]].*

### 3. The Windows API (user32, kernel32, gdi32 ...)

**What it is.** The *Windows API* (also called Win32) is the set of thousands of functions Windows offers to programs: open windows, read keys, draw pixels, query processes, change power state. They live in system libraries. This project calls only the handful it needs, always through `ctypes`, and every call is explained in the table of each file.

**How this file uses it.** This file calls the Windows functions listed below (libraries: `shcore`, `user32`). Each call goes through `ctypes`; the table says what every function does.

| Windows function | Library | What it does |
|---|---|---|
| `GetSystemMetrics` | user32 | Reads a system number: 0 and 1 are the main screen width and height; 76-79 are the position and size of the whole multi-monitor desktop. |
| `SetProcessDpiAwareness` | shcore | Tells Windows this program wants real pixels, not scaled ones (value 2 = aware of each monitor's scaling). |

*Full explanation with example and common mistakes: [[06 - Concepts/Windows API|Windows API]].*

### 4. ctypes (calling Windows from Python)

**What it is.** `ctypes` lets Python call functions that live in Windows' own system libraries (DLL files such as `user32.dll`) without installing anything. `ctypes.windll.user32` loads `user32.dll`; after that `user32.SetCursorPos(100, 200)` is an ordinary-looking Python call that moves the real cursor. This is how the mouse, keyboard, window, clipboard and screen files work.

**How this file uses it.** The file loads `shcore`, `user32` with `ctypes.windll` and calls their functions like Python functions.

**In the code:**

```python
# line 17
user32 = ctypes.windll.user32

# line 19
    ctypes.windll.shcore.SetProcessDpiAwareness(2)  # real pixels on high-DPI screens
```

*Full explanation with example and common mistakes: [[06 - Concepts/ctypes|ctypes]].*

### 5. Screen coordinates and display scaling (DPI)

**What it is.** Positions on the screen are counted in **pixels** from the top-left corner: x grows to the right, y grows **down**. On a PC with display scaling (for example 125 %), Windows can lie to a program and report "scaled" coordinates. The files in this project therefore call `SetProcessDpiAwareness(2)` first, which tells Windows: *give me the real pixels*. After that, every number from `GetSystemMetrics`, `GetCursorPos`, `GetWindowRect` or a screenshot refers to the same real pixel grid.

**How this file uses it.** At load time it calls `SetProcessDpiAwareness(2)` (inside `try/except`, because it can only be set once), so every position it reads or uses is a real pixel. `GetSystemMetrics` gives the size or position of the screen (0 and 1: main screen width and height; 76-79: the whole multi-monitor desktop).

**In the code:**

```python
# line 19
    ctypes.windll.shcore.SetProcessDpiAwareness(2)  # real pixels on high-DPI screens

# line 40
        region = (user32.GetSystemMetrics(76), user32.GetSystemMetrics(77),
                  user32.GetSystemMetrics(78), user32.GetSystemMetrics(79))
```

*Full explanation with example and common mistakes: [[06 - Concepts/Screen coordinates and DPI|Screen coordinates and DPI]].*

### 6. time: pausing and polling

**What it is.** `time.sleep(seconds)` pauses the program, and `time.time()` reads the clock. Together they make two patterns used all over this project: a **short pause** so another program has time to react (for example 0.05 s after moving the cursor), and **polling** - checking something again and again until it is true or a deadline passes (for example waiting for a window to open).

**How this file uses it.** The polling pattern: `end = time.time() + timeout` sets the deadline; each round looks for the picture, returns if found, returns `None` if `time.time() >= end`, and otherwise `time.sleep(interval)` (0.5 s by default) before looking again.

**In the code:**

```python
# line 66
    end = time.time() + timeout

# line 71
        if time.time() >= end:

# line 73
        time.sleep(interval)
```

*Full explanation with example and common mistakes: [[06 - Concepts/time - pausing and polling|time - pausing and polling]].*

### 7. Input validation

**What it is.** *Check first, act second.* Before a function presses a key, moves the cursor, deletes a file or starts a program, it checks that every argument makes sense. A wrong command then stops with a clear error message instead of doing something half-way or something unwanted. The checks use `isinstance(...)` and `raise TypeError(...)` / `raise ValueError(...)`.

**How this file uses it.** Before anything is done, the file checks its arguments and raises a clear error for a wrong one. The errors it can raise by itself are listed below.

- line 30: `TypeError` - region must be (x, y, width, height), got ...
- line 32: `ValueError` - region width and height must be above 0, got ...
- line 37: `ValueError` - threshold must be between 0 and 1, got ...
- line 46: `FileNotFoundError` - cannot read image: ...
- line 65: `ValueError` - timeout cannot be negative

*Full explanation with example and common mistakes: [[06 - Concepts/Input validation|Input validation]].*

### 8. The standalone file and its demo guard

**What it is.** Every project file ends with `if __name__ == "__main__":` followed by a small demo. Python sets the special name `__name__` to `"__main__"` only when the file is **run directly** (`python click.py`). When another program loads the file, `__name__` is the module's name and the block is skipped. So one file can be both a **library** (other code calls its functions) and a **runnable demo**.

**How this file uses it.** The file ends with a demo that runs only when you start the file directly. Because the file imports no other project file, it works alone.

```python
# line 76
if __name__ == "__main__":
    import sys
    path = sys.argv[1] if len(sys.argv) > 1 else "template.png"
    print("waiting up to 10 seconds for", path)
    print("result:", wait_for_image(path, timeout=10))
```

*Full explanation with example and common mistakes: [[06 - Concepts/Standalone file and demo guard|Standalone file and demo guard]].*

<!-- concepts:end -->

## Windows API and libraries used
- **Windows functions called** (through Python's built-in `ctypes`): `GetSystemMetrics`, `SetProcessDpiAwareness`
- **Third-party libraries:** `PIL`, `cv2`, `numpy`
- No network call is made by the code in this file.

## Errors it handles
A negative timeout, a bad threshold or a bad region raises ValueError/TypeError; a missing template raises FileNotFoundError.

## How to call it
```python
pc.screen.wait_for_image('loaded_icon.png', timeout=20)
```

Names in [[04 - pc_control/pc_control|pc_control.py]]:

| Direct call | Guarded call with logging | Function in this file |
|---|---|---|
| `pc.screen.wait_for_image(...)` | `pc.run("screen.wait_for_image", ...)` | `wait_for_image()` |

## Run this file alone
```powershell
cd screen
python wait_for_image.py
```
Most demos wait 3 seconds first, so you can click into a text box; the demo then uses the real mouse, keyboard or screen.

## Core code
```python
def wait_for_image(template_path, timeout=10, interval=0.5, region=None, threshold=0.8):
    if timeout < 0:
        raise ValueError("timeout cannot be negative")
    end = time.time() + timeout
    while True:
        found = find_image(template_path, region, threshold)
        if found:
            return found
        if time.time() >= end:
            return None
        time.sleep(interval)
```

> [!example]- Full code of wait_for_image.py (80 lines)
> ```python
> """wait_for_image.py - wait until an icon or button picture appears on the screen.
>
> Standalone file. Run it with:  python wait_for_image.py
> Needs numpy, opencv-python and Pillow (all already installed).
>
> wait_for_image("send_button.png", timeout=10)  -> (x, y) as soon as it appears, or None after 10 seconds
> Options: region=(x, y, w, h), interval=0.5 (seconds between checks), threshold=0.8.
> x, y are SCREEN pixels, ready for click(x, y).
> """
> import ctypes
> import time
>
> import cv2
> import numpy as np
> from PIL import ImageGrab
>
> user32 = ctypes.windll.user32
> try:
>     ctypes.windll.shcore.SetProcessDpiAwareness(2)  # real pixels on high-DPI screens
> except Exception:
>     pass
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
> def find_image(template_path, region=None, threshold=0.8):
>     if isinstance(threshold, bool) or not isinstance(threshold, (int, float)) or not 0 <= threshold <= 1:
>         raise ValueError("threshold must be between 0 and 1, got %r" % (threshold,))
>     check_region(region)
>     if region is None:
>         region = (user32.GetSystemMetrics(76), user32.GetSystemMetrics(77),
>                   user32.GetSystemMetrics(78), user32.GetSystemMetrics(79))
>     rx, ry, rw, rh = region
>
>     template = cv2.imdecode(np.fromfile(template_path, dtype=np.uint8), cv2.IMREAD_COLOR)
>     if template is None:
>         raise FileNotFoundError("cannot read image: %s" % template_path)
>
>     shot = ImageGrab.grab(bbox=(rx, ry, rx + rw, ry + rh), all_screens=True).convert("RGB")
>     screen = cv2.cvtColor(np.array(shot), cv2.COLOR_RGB2BGR)
>     th, tw = template.shape[:2]
>     if th > screen.shape[0] or tw > screen.shape[1]:
>         return None
>
>     scores = cv2.matchTemplate(screen, template, cv2.TM_CCOEFF_NORMED)
>     _, best, _, (left, top) = cv2.minMaxLoc(scores)
>     if best < threshold:
>         return None
>     return rx + left + tw // 2, ry + top + th // 2
>
>
> def wait_for_image(template_path, timeout=10, interval=0.5, region=None, threshold=0.8):
>     """Check the screen again and again until the picture shows up.
>     Returns (x, y) of its centre, or None if `timeout` seconds pass first."""
>     if timeout < 0:
>         raise ValueError("timeout cannot be negative")
>     end = time.time() + timeout
>     while True:
>         found = find_image(template_path, region, threshold)
>         if found:
>             return found
>         if time.time() >= end:
>             return None
>         time.sleep(interval)
>
>
> if __name__ == "__main__":
>     import sys
>     path = sys.argv[1] if len(sys.argv) > 1 else "template.png"
>     print("waiting up to 10 seconds for", path)
>     print("result:", wait_for_image(path, timeout=10))
> ```

## Tests
Checked by [[tests/test_screen|test_screen.py]], [[tests/test_pc_control|test_pc_control.py]]. See [[02 - Overview/Tests overview]].

## Related
- [[screen/find_image]] - the single check it repeats
- Same folder: [[screen/get_screen_size]], [[screen/screenshot]], [[screen/get_pixel_color]], [[screen/read_text]], [[screen/find_text]], [[screen/find_image]], [[screen/wait_for_text]]
- Folder overview: [[03 - Folder overviews/Folder - screen]] · Home: [[00 - MAIN INFO]]
