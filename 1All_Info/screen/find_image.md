---
title: "find_image.py"
aliases:
  - "find_image.py"
  - "find_image"
type: "code-file"
project-folder: "screen"
path: "screen/find_image.py"
source: "C:\\Users\\samir\\OneDrive\\Desktop\\BBT\\Voice-Controlled PC Assistant\\screen\\find_image.py"
lines: 67
functions:
  - "check_region"
  - "find_image"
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
  - "[[06 - Concepts/Input validation]]"
  - "[[06 - Concepts/Standalone file and demo guard]]"
tags:
  - "voice-pc-assistant"
  - "code"
  - "folder/screen"
---
# find_image.py

> Finds an icon or button picture on the screen.

Part of [[03 - Folder overviews/Folder - screen|the screen folder]] · Project path `screen/find_image.py` · Python 3.11 · 67 lines · **standalone file**: it imports no other project file.

## What it does
Finds an icon or button picture on the screen.

## Functions
| Function | Signature | Meaning |
|---|---|---|
| `find_image` | `find_image(template_path, region=None, threshold=0.8)` | (x, y) of the centre, or None. |

## How it works
OpenCV template matching (TM_CCOEFF_NORMED) slides the template over a screenshot and scores every position from 0 to 1; the best position is returned if its score reaches `threshold`. The template must be the same size as it appears on screen (take it with screenshot() on the same PC and scaling). The file is read with numpy so paths with spaces or non-English letters work.

<!-- concepts:start -->
## Concepts explained

> [!info] What this section is
> It explains, in plain language, every tool, library and Windows idea this file relies on. For each one you get **what it is**, then **exactly how this file uses it**, with the real lines of code. Longer versions with examples and common mistakes are in the concept notes (folder `06 - Concepts`).

**In this file:** [[06 - Concepts/Pillow|Pillow (images and screenshots)]] · [[06 - Concepts/OpenCV and NumPy|OpenCV and NumPy (finding a picture on the screen)]] · [[06 - Concepts/Windows API|The Windows API (user32, kernel32, gdi32 ...)]] · [[06 - Concepts/ctypes|ctypes (calling Windows from Python)]] · [[06 - Concepts/Screen coordinates and DPI|Screen coordinates and display scaling (DPI)]] · [[06 - Concepts/Input validation|Input validation]] · [[06 - Concepts/Standalone file and demo guard|The standalone file and its demo guard]]

### 1. Pillow (images and screenshots)

**What it is.** Pillow is the Python imaging library (imported as `PIL`). `ImageGrab.grab(bbox)` copies the pixels of a rectangle from the screen into an *image object*. That object can be converted (`.convert("RGB")`), resized, saved to a file (the format follows the file extension: `.png`, `.jpg`) or handed to other tools such as OpenCV. All screenshot and OCR features start here.

**How this file uses it.** `ImageGrab.grab(...)` provides the screen picture that OpenCV searches; `np.array(shot)` turns it into numbers.

**In the code:**

```python
# line 17
from PIL import ImageGrab

# line 50
    shot = ImageGrab.grab(bbox=(rx, ry, rx + rw, ry + rh), all_screens=True).convert("RGB")
```

*Full explanation with example and common mistakes: [[06 - Concepts/Pillow|Pillow]].*

### 2. OpenCV and NumPy (finding a picture on the screen)

**What it is.** `find_image` searches the screen for a small picture (an icon or a button) using OpenCV's *template matching*. The screen and the template are turned into arrays of numbers by NumPy; `cv2.matchTemplate` slides the template over every position of the screenshot and scores how well they match (0 = no match, 1 = perfect); `cv2.minMaxLoc` finds the best position. If the best score reaches the `threshold` (default 0.8) the centre of that spot is returned.

**How this file uses it.** Reads the template with `cv2.imdecode(np.fromfile(path, dtype=np.uint8), cv2.IMREAD_COLOR)`, converts the screenshot to BGR with `cv2.cvtColor`, runs `cv2.matchTemplate(screen, template, cv2.TM_CCOEFF_NORMED)` and `cv2.minMaxLoc` to get the best score and its top-left corner. If the best score reaches `threshold` it returns the centre of the match in screen pixels; otherwise `None`. An unreadable file raises `FileNotFoundError`.

**In the code:**

```python
# line 46
    template = cv2.imdecode(np.fromfile(template_path, dtype=np.uint8), cv2.IMREAD_COLOR)

# line 51
    screen = cv2.cvtColor(np.array(shot), cv2.COLOR_RGB2BGR)

# line 56
    scores = cv2.matchTemplate(screen, template, cv2.TM_CCOEFF_NORMED)

# line 57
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
# line 19
user32 = ctypes.windll.user32

# line 21
    ctypes.windll.shcore.SetProcessDpiAwareness(2)  # real pixels on high-DPI screens
```

*Full explanation with example and common mistakes: [[06 - Concepts/ctypes|ctypes]].*

### 5. Screen coordinates and display scaling (DPI)

**What it is.** Positions on the screen are counted in **pixels** from the top-left corner: x grows to the right, y grows **down**. On a PC with display scaling (for example 125 %), Windows can lie to a program and report "scaled" coordinates. The files in this project therefore call `SetProcessDpiAwareness(2)` first, which tells Windows: *give me the real pixels*. After that, every number from `GetSystemMetrics`, `GetCursorPos`, `GetWindowRect` or a screenshot refers to the same real pixel grid.

**How this file uses it.** At load time it calls `SetProcessDpiAwareness(2)` (inside `try/except`, because it can only be set once), so every position it reads or uses is a real pixel. `GetSystemMetrics` gives the size or position of the screen (0 and 1: main screen width and height; 76-79: the whole multi-monitor desktop).

**In the code:**

```python
# line 21
    ctypes.windll.shcore.SetProcessDpiAwareness(2)  # real pixels on high-DPI screens

# line 42
        region = (user32.GetSystemMetrics(76), user32.GetSystemMetrics(77),
                  user32.GetSystemMetrics(78), user32.GetSystemMetrics(79))
```

*Full explanation with example and common mistakes: [[06 - Concepts/Screen coordinates and DPI|Screen coordinates and DPI]].*

### 6. Input validation

**What it is.** *Check first, act second.* Before a function presses a key, moves the cursor, deletes a file or starts a program, it checks that every argument makes sense. A wrong command then stops with a clear error message instead of doing something half-way or something unwanted. The checks use `isinstance(...)` and `raise TypeError(...)` / `raise ValueError(...)`.

**How this file uses it.** Before anything is done, the file checks its arguments and raises a clear error for a wrong one. The errors it can raise by itself are listed below.

- line 32: `TypeError` - region must be (x, y, width, height), got ...
- line 34: `ValueError` - region width and height must be above 0, got ...
- line 39: `ValueError` - threshold must be between 0 and 1, got ...
- line 48: `FileNotFoundError` - cannot read image: ...

*Full explanation with example and common mistakes: [[06 - Concepts/Input validation|Input validation]].*

### 7. The standalone file and its demo guard

**What it is.** Every project file ends with `if __name__ == "__main__":` followed by a small demo. Python sets the special name `__name__` to `"__main__"` only when the file is **run directly** (`python click.py`). When another program loads the file, `__name__` is the module's name and the block is skipped. So one file can be both a **library** (other code calls its functions) and a **runnable demo**.

**How this file uses it.** The file ends with a demo that runs only when you start the file directly. Because the file imports no other project file, it works alone.

```python
# line 63
if __name__ == "__main__":
    import sys
    path = sys.argv[1] if len(sys.argv) > 1 else "template.png"
    print("looking for", path)
    print("found at:", find_image(path))
```

*Full explanation with example and common mistakes: [[06 - Concepts/Standalone file and demo guard|Standalone file and demo guard]].*

<!-- concepts:end -->

## Windows API and libraries used
- **Windows functions called** (through Python's built-in `ctypes`): `GetSystemMetrics`, `SetProcessDpiAwareness`
- **Third-party libraries:** `PIL`, `cv2`, `numpy`
- No network call is made by the code in this file.

## Errors it handles
An unreadable file raises FileNotFoundError; a threshold outside 0-1 or a bad region raises ValueError/TypeError; a template bigger than the region simply returns None.

## How to call it
```python
spot = pc.screen.find_image('send_button.png', threshold=0.9)
if spot:
    pc.mouse.click(*spot)
```

Names in [[04 - pc_control/pc_control|pc_control.py]]:

| Direct call | Guarded call with logging | Function in this file |
|---|---|---|
| `pc.screen.find_image(...)` | `pc.run("screen.find_image", ...)` | `find_image()` |

## Run this file alone
```powershell
cd screen
python find_image.py
```
Most demos wait 3 seconds first, so you can click into a text box; the demo then uses the real mouse, keyboard or screen.

## Core code
```python
def find_image(template_path, region=None, threshold=0.8):
    if isinstance(threshold, bool) or not isinstance(threshold, (int, float)) or not 0 <= threshold <= 1:
        raise ValueError("threshold must be between 0 and 1, got %r" % (threshold,))
    check_region(region)
    if region is None:
        region = (user32.GetSystemMetrics(76), user32.GetSystemMetrics(77),
                  user32.GetSystemMetrics(78), user32.GetSystemMetrics(79))
    rx, ry, rw, rh = region

    template = cv2.imdecode(np.fromfile(template_path, dtype=np.uint8), cv2.IMREAD_COLOR)
    if template is None:
        raise FileNotFoundError("cannot read image: %s" % template_path)

    shot = ImageGrab.grab(bbox=(rx, ry, rx + rw, ry + rh), all_screens=True).convert("RGB")
    screen = cv2.cvtColor(np.array(shot), cv2.COLOR_RGB2BGR)
    th, tw = template.shape[:2]
    if th > screen.shape[0] or tw > screen.shape[1]:
        return None

    scores = cv2.matchTemplate(screen, template, cv2.TM_CCOEFF_NORMED)
    _, best, _, (left, top) = cv2.minMaxLoc(scores)
    if best < threshold:
        return None
    return rx + left + tw // 2, ry + top + th // 2
```

> [!example]- Full code of find_image.py (67 lines)
> ```python
> """find_image.py - find an icon or button picture on the screen.
>
> Standalone file. Run it with:  python find_image.py
> Needs numpy, opencv-python and Pillow (all already installed).
> Fully offline: it compares pixels on your own PC.
>
> find_image("send_button.png")                       -> (x, y) centre of the best match, or None
> find_image("send_button.png", threshold=0.9)        -> stricter match (0 to 1, default 0.8)
> find_image("send_button.png", region=(x, y, w, h)) -> search only inside that rectangle
> The template must be the same size as it appears on screen (take it with screenshot()).
> x, y are SCREEN pixels, ready for click(x, y).
> """
> import ctypes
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
> if __name__ == "__main__":
>     import sys
>     path = sys.argv[1] if len(sys.argv) > 1 else "template.png"
>     print("looking for", path)
>     print("found at:", find_image(path))
> ```

## Tests
Checked by [[tests/test_screen|test_screen.py]], [[tests/test_pc_control|test_pc_control.py]]. See [[02 - Overview/Tests overview]].

## Related
- [[screen/screenshot]] - take the template picture
- [[screen/wait_for_image]] - wait until it appears
- Same folder: [[screen/get_screen_size]], [[screen/screenshot]], [[screen/get_pixel_color]], [[screen/read_text]], [[screen/find_text]], [[screen/wait_for_text]], [[screen/wait_for_image]]
- Folder overview: [[03 - Folder overviews/Folder - screen]] · Home: [[00 - MAIN INFO]]
