---
title: "drag.py"
aliases:
  - "drag.py"
  - "drag"
type: "code-file"
project-folder: "mouse"
path: "mouse/drag.py"
source: "C:\\Users\\samir\\OneDrive\\Desktop\\BBT\\Voice-Controlled PC Assistant\\mouse\\drag.py"
lines: 46
functions:
  - "drag"
windows-api:
  - "SetCursorPos"
  - "SetProcessDpiAwareness"
  - "mouse_event"
libraries: []
tested-by:
  - "[[tests/test_mouse]]"
  - "[[tests/test_pc_control]]"
concepts:
  - "[[06 - Concepts/Mouse events]]"
  - "[[06 - Concepts/Smoothstep movement]]"
  - "[[06 - Concepts/Windows API]]"
  - "[[06 - Concepts/ctypes]]"
  - "[[06 - Concepts/Screen coordinates and DPI]]"
  - "[[06 - Concepts/time - pausing and polling]]"
  - "[[06 - Concepts/try except finally]]"
  - "[[06 - Concepts/Input validation]]"
  - "[[06 - Concepts/Standalone file and demo guard]]"
tags:
  - "voice-pc-assistant"
  - "code"
  - "folder/mouse"
---
# drag.py

> Press at one point, drag to another and release - for moving windows, selecting text, sliders and drawing.

Part of [[03 - Folder overviews/Folder - mouse|the mouse folder]] · Project path `mouse/drag.py` · Python 3.11 · 46 lines · **standalone file**: it imports no other project file.

## What it does
Press at one point, drag to another and release - for moving windows, selecting text, sliders and drawing.

## Functions
| Function | Signature | Meaning |
|---|---|---|
| `drag` | `drag(x1, y1, x2, y2, duration=0.5, button='left')` | press, glide, release. |

## How it works
Drag and drop is: press the button at the start, keep it held while the cursor travels, release it at the end. Programs need the movement in between to learn that something is being dragged, so jumping straight to the end usually does nothing. The code moves to the start, waits 0.05 s so the target window notices the cursor, presses, glides with the same smooth movement as move(), then releases. The release sits in a try/finally block: whatever goes wrong in the middle, the button is always let go, otherwise the whole PC would act as if a finger were still pressing the mouse.

<!-- concepts:start -->
## Concepts explained

> [!info] What this section is
> It explains, in plain language, every tool, library and Windows idea this file relies on. For each one you get **what it is**, then **exactly how this file uses it**, with the real lines of code. Longer versions with examples and common mistakes are in the concept notes (folder `06 - Concepts`).

**In this file:** [[06 - Concepts/Mouse events|Mouse events (mouse_event)]] · [[06 - Concepts/Smoothstep movement|Smooth movement (the smoothstep curve)]] · [[06 - Concepts/Windows API|The Windows API (user32, kernel32, gdi32 ...)]] · [[06 - Concepts/ctypes|ctypes (calling Windows from Python)]] · [[06 - Concepts/Screen coordinates and DPI|Screen coordinates and display scaling (DPI)]] · [[06 - Concepts/time - pausing and polling|time: pausing and polling]] · [[06 - Concepts/try except finally|try / except / finally]] · [[06 - Concepts/Input validation|Input validation]] · [[06 - Concepts/Standalone file and demo guard|The standalone file and its demo guard]]

### 1. Mouse events (mouse_event)

**What it is.** `mouse_event` tells Windows that something happened with the mouse: a button went down, a button went up, or the wheel turned. Windows delivers it to the window under the cursor exactly like a real mouse, so the target program cannot tell the difference. A click is two events (down, then up); a drag is down, movement, up; a scroll is one wheel event. The cursor itself is moved separately with `SetCursorPos`.

**How this file uses it.** Presses with `mouse_event(DOWN[button], ...)` at the start point, moves the cursor in small steps with `SetCursorPos`, and releases with `mouse_event(UP[button], ...)` inside `finally`, so the button is let go even when something fails in the middle.

**In the code:**

```python
# line 28
    user32.SetCursorPos(int(x1), int(y1))

# line 30
    user32.mouse_event(DOWN[button], 0, 0, 0, 0)

# line 37
            user32.SetCursorPos(round(x1 + (x2 - x1) * t), round(y1 + (y2 - y1) * t))

# line 41
        user32.mouse_event(UP[button], 0, 0, 0, 0)
```

*Full explanation with example and common mistakes: [[06 - Concepts/Mouse events|Mouse events]].*

### 2. Smooth movement (the smoothstep curve)

**What it is.** A human hand does not move at constant speed: it starts slowly, is fastest in the middle and slows down at the end. To look and behave the same way, `move` and `drag` do not step the cursor in equal jumps. They bend the progress value `t` (which goes from 0 to 1) with the **smoothstep** formula `t*t*(3 - 2*t)`. Drag-and-drop, hover menus and sliders only react correctly when they see the cursor *travel*, not jump.

**How this file uses it.** The drag uses the same smooth movement as `move`: about 100 steps per second with `t = t * t * (3 - 2 * t)` between the press and the release.

**In the code:**

```python
# line 33
        steps = max(2, int(duration * 100))

# line 34
        for i in range(1, steps + 1):

# line 35
            t = i / steps
```

*Full explanation with example and common mistakes: [[06 - Concepts/Smoothstep movement|Smoothstep movement]].*

### 3. The Windows API (user32, kernel32, gdi32 ...)

**What it is.** The *Windows API* (also called Win32) is the set of thousands of functions Windows offers to programs: open windows, read keys, draw pixels, query processes, change power state. They live in system libraries. This project calls only the handful it needs, always through `ctypes`, and every call is explained in the table of each file.

**How this file uses it.** This file calls the Windows functions listed below (libraries: `shcore`, `user32`). Each call goes through `ctypes`; the table says what every function does.

| Windows function | Library | What it does |
|---|---|---|
| `SetCursorPos` | user32 | Moves the mouse cursor to the screen point (x, y). |
| `SetProcessDpiAwareness` | shcore | Tells Windows this program wants real pixels, not scaled ones (value 2 = aware of each monitor's scaling). |
| `mouse_event` | user32 | Sends a mouse event: button down/up or wheel turn. The first argument is the flag (0x0002 left down, 0x0004 left up, 0x0800 wheel ...). |

*Full explanation with example and common mistakes: [[06 - Concepts/Windows API|Windows API]].*

### 4. ctypes (calling Windows from Python)

**What it is.** `ctypes` lets Python call functions that live in Windows' own system libraries (DLL files such as `user32.dll`) without installing anything. `ctypes.windll.user32` loads `user32.dll`; after that `user32.SetCursorPos(100, 200)` is an ordinary-looking Python call that moves the real cursor. This is how the mouse, keyboard, window, clipboard and screen files work.

**How this file uses it.** The file loads `shcore`, `user32` with `ctypes.windll` and calls their functions like Python functions.

**In the code:**

```python
# line 8
user32 = ctypes.windll.user32

# line 10
    ctypes.windll.shcore.SetProcessDpiAwareness(2)  # real pixels on high-DPI screens
```

*Full explanation with example and common mistakes: [[06 - Concepts/ctypes|ctypes]].*

### 5. Screen coordinates and display scaling (DPI)

**What it is.** Positions on the screen are counted in **pixels** from the top-left corner: x grows to the right, y grows **down**. On a PC with display scaling (for example 125 %), Windows can lie to a program and report "scaled" coordinates. The files in this project therefore call `SetProcessDpiAwareness(2)` first, which tells Windows: *give me the real pixels*. After that, every number from `GetSystemMetrics`, `GetCursorPos`, `GetWindowRect` or a screenshot refers to the same real pixel grid.

**How this file uses it.** At load time it calls `SetProcessDpiAwareness(2)` (inside `try/except`, because it can only be set once), so every position it reads or uses is a real pixel.

**In the code:**

```python
# line 10
    ctypes.windll.shcore.SetProcessDpiAwareness(2)  # real pixels on high-DPI screens
```

*Full explanation with example and common mistakes: [[06 - Concepts/Screen coordinates and DPI|Screen coordinates and DPI]].*

### 6. time: pausing and polling

**What it is.** `time.sleep(seconds)` pauses the program, and `time.time()` reads the clock. Together they make two patterns used all over this project: a **short pause** so another program has time to react (for example 0.05 s after moving the cursor), and **polling** - checking something again and again until it is true or a deadline passes (for example waiting for a window to open).

**How this file uses it.** Four pauses: 0.05 s after moving to the start point (so the target window notices the cursor), 0.05 s after pressing the button, `duration / steps` seconds between the small movement steps (this is what makes the drag take `duration` seconds in total), and 0.05 s before the button is released.

**In the code:**

```python
# line 29
    time.sleep(0.05)

# line 32
        time.sleep(0.05)

# line 38
            time.sleep(duration / steps)

# line 39
        time.sleep(0.05)
```

*Full explanation with example and common mistakes: [[06 - Concepts/time - pausing and polling|time - pausing and polling]].*

### 7. try / except / finally

**What it is.** `try` runs code that might fail. `except` catches a failure, and `finally` is a block that runs **no matter what** - whether the code succeeded, failed or returned early. This project relies on `finally` for one important promise: *whatever you pressed, you let go*. A key, a mouse button, a clipboard, a temporary file or a browser connection is always released, even if an error happens in the middle.

**How this file uses it.** The `try ... finally` blocks below make sure something is always put back or cleaned up - a pressed key or button, a clipboard, a temporary file, a debugging session - even when an error happens in the middle.

```python
# line 31
    try:
        time.sleep(0.05)
        steps = max(2, int(duration * 100))
        for i in range(1, steps + 1):
            t = i / steps
            t = t * t * (3 - 2 * t)  # ease in / ease out
            user32.SetCursorPos(round(x1 + (x2 - x1) * t), round(y1 + (y2 - y1) * t))
            time.sleep(duration / steps)
        time.sleep(0.05)
    finally:
        user32.mouse_event(UP[button], 0, 0, 0, 0)
```

*Full explanation with example and common mistakes: [[06 - Concepts/try except finally|try except finally]].*

### 8. Input validation

**What it is.** *Check first, act second.* Before a function presses a key, moves the cursor, deletes a file or starts a program, it checks that every argument makes sense. A wrong command then stops with a clear error message instead of doing something half-way or something unwanted. The checks use `isinstance(...)` and `raise TypeError(...)` / `raise ValueError(...)`.

**How this file uses it.** Before anything is done, the file checks its arguments and raises a clear error for a wrong one. The errors it can raise by itself are listed below.

- line 23: `TypeError` - ... must be a number, got ...
- line 25: `ValueError` - duration cannot be negative
- line 27: `ValueError` - button must be 'left', 'right' or 'middle', got ...

*Full explanation with example and common mistakes: [[06 - Concepts/Input validation|Input validation]].*

### 9. The standalone file and its demo guard

**What it is.** Every project file ends with `if __name__ == "__main__":` followed by a small demo. Python sets the special name `__name__` to `"__main__"` only when the file is **run directly** (`python click.py`). When another program loads the file, `__name__` is the module's name and the block is skipped. So one file can be both a **library** (other code calls its functions) and a **runnable demo**.

**How this file uses it.** The file ends with a demo that runs only when you start the file directly. Because the file imports no other project file, it works alone.

```python
# line 44
if __name__ == "__main__":
    drag(300, 300, 600, 400, duration=1)
    print("drag done")
```

*Full explanation with example and common mistakes: [[06 - Concepts/Standalone file and demo guard|Standalone file and demo guard]].*

<!-- concepts:end -->

## Windows API and libraries used
- **Windows functions called** (through Python's built-in `ctypes`): `SetCursorPos`, `SetProcessDpiAwareness`, `mouse_event`
- No network call is made by the code in this file.

## Errors it handles
Bad numbers raise TypeError; a negative duration or an unknown button raises ValueError, and nothing is pressed. If an error happens during the movement the button is still released (a test simulates exactly this). Windows merges queued mouse-move messages, so an app may see fewer move events than steps; that is normal.

## How to call it
```python
pc.mouse.drag(300, 300, 700, 400)                   # e.g. move a window by its title bar
pc.mouse.drag(100, 500, 400, 500, duration=2, button='right')
```

Names in [[04 - pc_control/pc_control|pc_control.py]]:

| Direct call | Guarded call with logging | Function in this file |
|---|---|---|
| `pc.mouse.drag(...)` | `pc.run("mouse.drag", ...)` | `drag()` |

## Run this file alone
```powershell
cd mouse
python drag.py
```
Most demos wait 3 seconds first, so you can click into a text box; the demo then uses the real mouse, keyboard or screen.

## Core code
```python
def drag(x1, y1, x2, y2, duration=0.5, button="left"):
    for name, value in (("x1", x1), ("y1", y1), ("x2", x2), ("y2", y2), ("duration", duration)):
        if isinstance(value, bool) or not isinstance(value, (int, float)) or value != value:
            raise TypeError("%s must be a number, got %r" % (name, value))
    if duration < 0:
        raise ValueError("duration cannot be negative")
    if button not in DOWN:
        raise ValueError("button must be 'left', 'right' or 'middle', got %r" % (button,))
    user32.SetCursorPos(int(x1), int(y1))
    time.sleep(0.05)
    user32.mouse_event(DOWN[button], 0, 0, 0, 0)
    try:
        time.sleep(0.05)
        steps = max(2, int(duration * 100))
        for i in range(1, steps + 1):
            t = i / steps
            t = t * t * (3 - 2 * t)  # ease in / ease out
            user32.SetCursorPos(round(x1 + (x2 - x1) * t), round(y1 + (y2 - y1) * t))
            time.sleep(duration / steps)
        time.sleep(0.05)
    finally:
        user32.mouse_event(UP[button], 0, 0, 0, 0)
```

> [!example]- Full code of drag.py (46 lines)
> ```python
> """drag.py - press, drag and release the mouse from one point to another.
>
> Standalone file: needs nothing except Python. Run it with:  python drag.py
> """
> import ctypes
> import time
>
> user32 = ctypes.windll.user32
> try:
>     ctypes.windll.shcore.SetProcessDpiAwareness(2)  # real pixels on high-DPI screens
> except Exception:
>     pass
>
> DOWN = {"left": 0x0002, "right": 0x0008, "middle": 0x0020}
> UP = {"left": 0x0004, "right": 0x0010, "middle": 0x0040}
>
>
> def drag(x1, y1, x2, y2, duration=0.5, button="left"):
>     """Press at (x1, y1), glide to (x2, y2), then release.
>     The button is always released at the end, even if something goes wrong."""
>     for name, value in (("x1", x1), ("y1", y1), ("x2", x2), ("y2", y2), ("duration", duration)):
>         if isinstance(value, bool) or not isinstance(value, (int, float)) or value != value:
>             raise TypeError("%s must be a number, got %r" % (name, value))
>     if duration < 0:
>         raise ValueError("duration cannot be negative")
>     if button not in DOWN:
>         raise ValueError("button must be 'left', 'right' or 'middle', got %r" % (button,))
>     user32.SetCursorPos(int(x1), int(y1))
>     time.sleep(0.05)
>     user32.mouse_event(DOWN[button], 0, 0, 0, 0)
>     try:
>         time.sleep(0.05)
>         steps = max(2, int(duration * 100))
>         for i in range(1, steps + 1):
>             t = i / steps
>             t = t * t * (3 - 2 * t)  # ease in / ease out
>             user32.SetCursorPos(round(x1 + (x2 - x1) * t), round(y1 + (y2 - y1) * t))
>             time.sleep(duration / steps)
>         time.sleep(0.05)
>     finally:
>         user32.mouse_event(UP[button], 0, 0, 0, 0)
>
>
> if __name__ == "__main__":
>     drag(300, 300, 600, 400, duration=1)
>     print("drag done")
> ```

## Tests
Checked by [[tests/test_mouse|test_mouse.py]], [[tests/test_pc_control|test_pc_control.py]]. See [[02 - Overview/Tests overview]].

## Related
- [[mouse/move]] - the same smooth movement
- [[mouse/hold_release]] - manual press and release
- [[window/move_window]] - moves a window directly instead of dragging
- Same folder: [[mouse/move]], [[mouse/click]], [[mouse/hold_release]], [[mouse/scroll]]
- Folder overview: [[03 - Folder overviews/Folder - mouse]] · Home: [[00 - MAIN INFO]]
