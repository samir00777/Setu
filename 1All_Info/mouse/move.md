---
title: "move.py"
aliases:
  - "move.py"
  - "move"
type: "code-file"
project-folder: "mouse"
path: "mouse/move.py"
source: "C:\\Users\\samir\\OneDrive\\Desktop\\BBT\\Voice-Controlled PC Assistant\\mouse\\move.py"
lines: 61
functions:
  - "get_position"
  - "move"
windows-api:
  - "GetCursorPos"
  - "SetCursorPos"
  - "SetProcessDpiAwareness"
libraries: []
tested-by:
  - "[[tests/test_mouse]]"
  - "[[tests/test_pc_control]]"
concepts:
  - "[[06 - Concepts/Smoothstep movement]]"
  - "[[06 - Concepts/Windows API]]"
  - "[[06 - Concepts/ctypes]]"
  - "[[06 - Concepts/Screen coordinates and DPI]]"
  - "[[06 - Concepts/time - pausing and polling]]"
  - "[[06 - Concepts/Input validation]]"
  - "[[06 - Concepts/Standalone file and demo guard]]"
tags:
  - "voice-pc-assistant"
  - "code"
  - "folder/mouse"
---
# move.py

> Moves the cursor to a point, instantly or smoothly, and reports where the cursor is.

Part of [[03 - Folder overviews/Folder - mouse|the mouse folder]] · Project path `mouse/move.py` · Python 3.11 · 61 lines · **standalone file**: it imports no other project file.

## What it does
Moves the cursor to a point, instantly or smoothly, and reports where the cursor is.

## Functions
| Function | Signature | Meaning |
|---|---|---|
| `move` | `move(x, y, duration=0.0)` | jump to the point, or glide there over `duration` seconds. |
| `get_position` | `get_position()` | returns the cursor position as (x, y). |

## How it works
The cursor is only a point on the pixel grid. An instant move tells Windows the new point once (SetCursorPos). A smooth move tells Windows many points along the straight line from the start to the target, about 100 per second. A human hand starts slowly, is fastest in the middle and slows down at the end, so the code bends the progress value t with the smoothstep curve t\*t\*(3-2t). This matters because drag-and-drop, hover menus and sliders only react correctly when they see the cursor travel instead of jump. Float coordinates are cut to whole pixels.

<!-- concepts:start -->
## Concepts explained

> [!info] What this section is
> It explains, in plain language, every tool, library and Windows idea this file relies on. For each one you get **what it is**, then **exactly how this file uses it**, with the real lines of code. Longer versions with examples and common mistakes are in the concept notes (folder `06 - Concepts`).

**In this file:** [[06 - Concepts/Smoothstep movement|Smooth movement (the smoothstep curve)]] · [[06 - Concepts/Windows API|The Windows API (user32, kernel32, gdi32 ...)]] · [[06 - Concepts/ctypes|ctypes (calling Windows from Python)]] · [[06 - Concepts/Screen coordinates and DPI|Screen coordinates and display scaling (DPI)]] · [[06 - Concepts/time - pausing and polling|time: pausing and polling]] · [[06 - Concepts/Input validation|Input validation]] · [[06 - Concepts/Standalone file and demo guard|The standalone file and its demo guard]]

### 1. Smooth movement (the smoothstep curve)

**What it is.** A human hand does not move at constant speed: it starts slowly, is fastest in the middle and slows down at the end. To look and behave the same way, `move` and `drag` do not step the cursor in equal jumps. They bend the progress value `t` (which goes from 0 to 1) with the **smoothstep** formula `t*t*(3 - 2*t)`. Drag-and-drop, hover menus and sliders only react correctly when they see the cursor *travel*, not jump.

**How this file uses it.** With `duration > 0`: `steps = max(2, int(duration * 100))`, and in each step `t = i / steps; t = t * t * (3 - 2 * t)` bends the progress. The point is `start + (target - start) * t`, set with `SetCursorPos`, then the code sleeps `duration / steps`. With `duration == 0` the cursor jumps once.

**In the code:**

```python
# line 45
    steps = max(2, int(duration * 100))  # about 100 updates per second

# line 46
    for i in range(1, steps + 1):

# line 47
        t = i / steps
```

*Full explanation with example and common mistakes: [[06 - Concepts/Smoothstep movement|Smoothstep movement]].*

### 2. The Windows API (user32, kernel32, gdi32 ...)

**What it is.** The *Windows API* (also called Win32) is the set of thousands of functions Windows offers to programs: open windows, read keys, draw pixels, query processes, change power state. They live in system libraries. This project calls only the handful it needs, always through `ctypes`, and every call is explained in the table of each file.

**How this file uses it.** This file calls the Windows functions listed below (libraries: `shcore`, `user32`). Each call goes through `ctypes`; the table says what every function does.

| Windows function | Library | What it does |
|---|---|---|
| `GetCursorPos` | user32 | Reads where the cursor is now into a POINT record. |
| `SetCursorPos` | user32 | Moves the mouse cursor to the screen point (x, y). |
| `SetProcessDpiAwareness` | shcore | Tells Windows this program wants real pixels, not scaled ones (value 2 = aware of each monitor's scaling). |

*Full explanation with example and common mistakes: [[06 - Concepts/Windows API|Windows API]].*

### 3. ctypes (calling Windows from Python)

**What it is.** `ctypes` lets Python call functions that live in Windows' own system libraries (DLL files such as `user32.dll`) without installing anything. `ctypes.windll.user32` loads `user32.dll`; after that `user32.SetCursorPos(100, 200)` is an ordinary-looking Python call that moves the real cursor. This is how the mouse, keyboard, window, clipboard and screen files work.

**How this file uses it.** The file loads `shcore`, `user32` with `ctypes.windll` and calls their functions like Python functions. `ctypes.byref(...)` passes the address of a record that Windows fills in.

**In the code:**

```python
# line 12
user32 = ctypes.windll.user32

# line 16
    ctypes.windll.shcore.SetProcessDpiAwareness(2)

# line 24
    user32.GetCursorPos(ctypes.byref(pt))
```

*Full explanation with example and common mistakes: [[06 - Concepts/ctypes|ctypes]].*

### 4. Screen coordinates and display scaling (DPI)

**What it is.** Positions on the screen are counted in **pixels** from the top-left corner: x grows to the right, y grows **down**. On a PC with display scaling (for example 125 %), Windows can lie to a program and report "scaled" coordinates. The files in this project therefore call `SetProcessDpiAwareness(2)` first, which tells Windows: *give me the real pixels*. After that, every number from `GetSystemMetrics`, `GetCursorPos`, `GetWindowRect` or a screenshot refers to the same real pixel grid.

**How this file uses it.** At load time it calls `SetProcessDpiAwareness(2)` (inside `try/except`, because it can only be set once), so every position it reads or uses is a real pixel.

**In the code:**

```python
# line 16
    ctypes.windll.shcore.SetProcessDpiAwareness(2)
```

*Full explanation with example and common mistakes: [[06 - Concepts/Screen coordinates and DPI|Screen coordinates and DPI]].*

### 5. time: pausing and polling

**What it is.** `time.sleep(seconds)` pauses the program, and `time.time()` reads the clock. Together they make two patterns used all over this project: a **short pause** so another program has time to react (for example 0.05 s after moving the cursor), and **polling** - checking something again and again until it is true or a deadline passes (for example waiting for a window to open).

**How this file uses it.** `time.sleep(duration / steps)` after every small step of a smooth move. With about 100 steps per second, the whole move takes `duration` seconds. An instant move (`duration` 0) has no pause at all.

**In the code:**

```python
# line 53
        time.sleep(duration / steps)
```

*Full explanation with example and common mistakes: [[06 - Concepts/time - pausing and polling|time - pausing and polling]].*

### 6. Input validation

**What it is.** *Check first, act second.* Before a function presses a key, moves the cursor, deletes a file or starts a program, it checks that every argument makes sense. A wrong command then stops with a clear error message instead of doing something half-way or something unwanted. The checks use `isinstance(...)` and `raise TypeError(...)` / `raise ValueError(...)`.

**How this file uses it.** Before anything is done, the file checks its arguments and raises a clear error for a wrong one. The errors it can raise by itself are listed below.

- line 36: `TypeError` - ... must be a number, got ...
- line 38: `ValueError` - duration cannot be negative

*Full explanation with example and common mistakes: [[06 - Concepts/Input validation|Input validation]].*

### 7. The standalone file and its demo guard

**What it is.** Every project file ends with `if __name__ == "__main__":` followed by a small demo. Python sets the special name `__name__` to `"__main__"` only when the file is **run directly** (`python click.py`). When another program loads the file, `__name__` is the module's name and the block is skipped. So one file can be both a **library** (other code calls its functions) and a **runnable demo**.

**How this file uses it.** The file ends with a demo that runs only when you start the file directly. Because the file imports no other project file, it works alone.

```python
# line 56
if __name__ == "__main__":
    print("Start:", get_position())
    move(300, 300, duration=1)
    print("After smooth move:", get_position())
    move(600, 400)
    print("After instant move:", get_position())
```

*Full explanation with example and common mistakes: [[06 - Concepts/Standalone file and demo guard|Standalone file and demo guard]].*

<!-- concepts:end -->

## Windows API and libraries used
- **Windows functions called** (through Python's built-in `ctypes`): `GetCursorPos`, `SetCursorPos`, `SetProcessDpiAwareness`
- No network call is made by the code in this file.

## Errors it handles
Text, None, True or NaN as x, y or duration raises TypeError. A negative duration raises ValueError. A point outside the screen is pulled to the nearest edge by Windows (not an error).

## How to call it
```python
pc.mouse.move(960, 540)                  # centre of a 1920x1080 screen
pc.mouse.move(700, 500, duration=0.5)   # glide there in half a second
print(pc.mouse.get_position())          # (700, 500)
```

Names in [[04 - pc_control/pc_control|pc_control.py]]:

| Direct call | Guarded call with logging | Function in this file |
|---|---|---|
| `pc.mouse.move(...)` | `pc.run("mouse.move", ...)` | `move()` |
| `pc.mouse.get_position(...)` | `pc.run("mouse.get_position", ...)` | `get_position()` |

## Run this file alone
```powershell
cd mouse
python move.py
```
Most demos wait 3 seconds first, so you can click into a text box; the demo then uses the real mouse, keyboard or screen.

## Core code
```python
def get_position():
    pt = wintypes.POINT()
    user32.GetCursorPos(ctypes.byref(pt))
    return pt.x, pt.y

def move(x, y, duration=0.0):
    for name, value in (("x", x), ("y", y), ("duration", duration)):
        if isinstance(value, bool) or not isinstance(value, (int, float)) or value != value:
            raise TypeError("%s must be a number, got %r" % (name, value))
    if duration < 0:
        raise ValueError("duration cannot be negative")
    x, y = int(x), int(y)
    if duration == 0:
        user32.SetCursorPos(x, y)
        return

    start_x, start_y = get_position()
    steps = max(2, int(duration * 100))  # about 100 updates per second
    for i in range(1, steps + 1):
        t = i / steps
        t = t * t * (3 - 2 * t)  # ease in / ease out
        user32.SetCursorPos(
            round(start_x + (x - start_x) * t),
            round(start_y + (y - start_y) * t),
        )
        time.sleep(duration / steps)
```

> [!example]- Full code of move.py (61 lines)
> ```python
> """move.py - move the mouse cursor (instantly or smoothly).
>
> Standalone file. Run it with:  python move.py
> Needs nothing except Python (Windows API through ctypes).
> Coordinates are screen pixels, (0, 0) = top-left of the main monitor.
> A point outside the screen is pulled to the nearest screen edge by Windows.
> """
> import ctypes
> import time
> from ctypes import wintypes
>
> user32 = ctypes.windll.user32
>
> # Make Windows report real pixels (not scaled) on high-DPI screens.
> try:
>     ctypes.windll.shcore.SetProcessDpiAwareness(2)
> except Exception:
>     pass
>
>
> def get_position():
>     """Return the current cursor position as (x, y)."""
>     pt = wintypes.POINT()
>     user32.GetCursorPos(ctypes.byref(pt))
>     return pt.x, pt.y
>
>
> def move(x, y, duration=0.0):
>     """Move the cursor to (x, y).
>
>     duration = 0   -> jump there instantly
>     duration > 0   -> glide there smoothly over that many seconds
>     """
>     for name, value in (("x", x), ("y", y), ("duration", duration)):
>         if isinstance(value, bool) or not isinstance(value, (int, float)) or value != value:
>             raise TypeError("%s must be a number, got %r" % (name, value))
>     if duration < 0:
>         raise ValueError("duration cannot be negative")
>     x, y = int(x), int(y)
>     if duration == 0:
>         user32.SetCursorPos(x, y)
>         return
>
>     start_x, start_y = get_position()
>     steps = max(2, int(duration * 100))  # about 100 updates per second
>     for i in range(1, steps + 1):
>         t = i / steps
>         t = t * t * (3 - 2 * t)  # ease in / ease out
>         user32.SetCursorPos(
>             round(start_x + (x - start_x) * t),
>             round(start_y + (y - start_y) * t),
>         )
>         time.sleep(duration / steps)
>
>
> if __name__ == "__main__":
>     print("Start:", get_position())
>     move(300, 300, duration=1)
>     print("After smooth move:", get_position())
>     move(600, 400)
>     print("After instant move:", get_position())
> ```

## Tests
Checked by [[tests/test_mouse|test_mouse.py]], [[tests/test_pc_control|test_pc_control.py]]. See [[02 - Overview/Tests overview]].

## Related
- [[screen/get_screen_size]] - the screen size limits x and y
- [[screen/get_pixel_color]] - read the colour where the cursor is
- Same folder: [[mouse/click]], [[mouse/drag]], [[mouse/hold_release]], [[mouse/scroll]]
- Folder overview: [[03 - Folder overviews/Folder - mouse]] · Home: [[00 - MAIN INFO]]
