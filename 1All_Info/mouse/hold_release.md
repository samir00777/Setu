---
title: "hold_release.py"
aliases:
  - "hold_release.py"
  - "hold_release"
type: "code-file"
project-folder: "mouse"
path: "mouse/hold_release.py"
source: "C:\\Users\\samir\\OneDrive\\Desktop\\BBT\\Voice-Controlled PC Assistant\\mouse\\hold_release.py"
lines: 49
functions:
  - "check"
  - "hold"
  - "release"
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
  - "[[06 - Concepts/Windows API]]"
  - "[[06 - Concepts/ctypes]]"
  - "[[06 - Concepts/Screen coordinates and DPI]]"
  - "[[06 - Concepts/Input validation]]"
  - "[[06 - Concepts/Standalone file and demo guard]]"
tags:
  - "voice-pc-assistant"
  - "code"
  - "folder/mouse"
---
# hold_release.py

> Presses a mouse button and keeps it held (hold), or lets it go (release) - the two halves of a click.

Part of [[03 - Folder overviews/Folder - mouse|the mouse folder]] · Project path `mouse/hold_release.py` · Python 3.11 · 49 lines · **standalone file**: it imports no other project file.

## What it does
Presses a mouse button and keeps it held (hold), or lets it go (release) - the two halves of a click.

## Functions
| Function | Signature | Meaning |
|---|---|---|
| `hold` | `hold(button='left', x=None, y=None)` | button down, stays down. |
| `release` | `release(button='left', x=None, y=None)` | button up. |

## How it works
Needed for gestures where a button stays pressed while your own code does something in between: drawing, custom drags, games. The danger is a button that is pressed and never released, so every hold must be matched by a release; the kill switch (control/kill_switch.py) calls release_everything() as a safety net. Releasing a button that is not held is harmless.

<!-- concepts:start -->
## Concepts explained

> [!info] What this section is
> It explains, in plain language, every tool, library and Windows idea this file relies on. For each one you get **what it is**, then **exactly how this file uses it**, with the real lines of code. Longer versions with examples and common mistakes are in the concept notes (folder `06 - Concepts`).

**In this file:** [[06 - Concepts/Mouse events|Mouse events (mouse_event)]] · [[06 - Concepts/Windows API|The Windows API (user32, kernel32, gdi32 ...)]] · [[06 - Concepts/ctypes|ctypes (calling Windows from Python)]] · [[06 - Concepts/Screen coordinates and DPI|Screen coordinates and display scaling (DPI)]] · [[06 - Concepts/Input validation|Input validation]] · [[06 - Concepts/Standalone file and demo guard|The standalone file and its demo guard]]

### 1. Mouse events (mouse_event)

**What it is.** `mouse_event` tells Windows that something happened with the mouse: a button went down, a button went up, or the wheel turned. Windows delivers it to the window under the cursor exactly like a real mouse, so the target program cannot tell the difference. A click is two events (down, then up); a drag is down, movement, up; a scroll is one wheel event. The cursor itself is moved separately with `SetCursorPos`.

**How this file uses it.** `hold` sends only the button-down event, `release` only the button-up event, using the same `DOWN` / `UP` flag tables. This is how a button can stay pressed while your own code does something in between.

**In the code:**

```python
# line 33
        user32.SetCursorPos(int(x), int(y))

# line 34
    user32.mouse_event(DOWN[button], 0, 0, 0, 0)

# line 42
        user32.SetCursorPos(int(x), int(y))

# line 43
    user32.mouse_event(UP[button], 0, 0, 0, 0)
```

*Full explanation with example and common mistakes: [[06 - Concepts/Mouse events|Mouse events]].*

### 2. The Windows API (user32, kernel32, gdi32 ...)

**What it is.** The *Windows API* (also called Win32) is the set of thousands of functions Windows offers to programs: open windows, read keys, draw pixels, query processes, change power state. They live in system libraries. This project calls only the handful it needs, always through `ctypes`, and every call is explained in the table of each file.

**How this file uses it.** This file calls the Windows functions listed below (libraries: `shcore`, `user32`). Each call goes through `ctypes`; the table says what every function does.

| Windows function | Library | What it does |
|---|---|---|
| `SetCursorPos` | user32 | Moves the mouse cursor to the screen point (x, y). |
| `SetProcessDpiAwareness` | shcore | Tells Windows this program wants real pixels, not scaled ones (value 2 = aware of each monitor's scaling). |
| `mouse_event` | user32 | Sends a mouse event: button down/up or wheel turn. The first argument is the flag (0x0002 left down, 0x0004 left up, 0x0800 wheel ...). |

*Full explanation with example and common mistakes: [[06 - Concepts/Windows API|Windows API]].*

### 3. ctypes (calling Windows from Python)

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

### 4. Screen coordinates and display scaling (DPI)

**What it is.** Positions on the screen are counted in **pixels** from the top-left corner: x grows to the right, y grows **down**. On a PC with display scaling (for example 125 %), Windows can lie to a program and report "scaled" coordinates. The files in this project therefore call `SetProcessDpiAwareness(2)` first, which tells Windows: *give me the real pixels*. After that, every number from `GetSystemMetrics`, `GetCursorPos`, `GetWindowRect` or a screenshot refers to the same real pixel grid.

**How this file uses it.** At load time it calls `SetProcessDpiAwareness(2)` (inside `try/except`, because it can only be set once), so every position it reads or uses is a real pixel.

**In the code:**

```python
# line 10
    ctypes.windll.shcore.SetProcessDpiAwareness(2)  # real pixels on high-DPI screens
```

*Full explanation with example and common mistakes: [[06 - Concepts/Screen coordinates and DPI|Screen coordinates and DPI]].*

### 5. Input validation

**What it is.** *Check first, act second.* Before a function presses a key, moves the cursor, deletes a file or starts a program, it checks that every argument makes sense. A wrong command then stops with a clear error message instead of doing something half-way or something unwanted. The checks use `isinstance(...)` and `raise TypeError(...)` / `raise ValueError(...)`.

**How this file uses it.** Before anything is done, the file checks its arguments and raises a clear error for a wrong one. The errors it can raise by itself are listed below.

- line 20: `ValueError` - button must be 'left', 'right' or 'middle', got ...
- line 22: `ValueError` - give both x and y, or neither
- line 25: `TypeError` - ... must be a number, got ...

*Full explanation with example and common mistakes: [[06 - Concepts/Input validation|Input validation]].*

### 6. The standalone file and its demo guard

**What it is.** Every project file ends with `if __name__ == "__main__":` followed by a small demo. Python sets the special name `__name__` to `"__main__"` only when the file is **run directly** (`python click.py`). When another program loads the file, `__name__` is the module's name and the block is skipped. So one file can be both a **library** (other code calls its functions) and a **runnable demo**.

**How this file uses it.** The file ends with a demo that runs only when you start the file directly. Because the file imports no other project file, it works alone.

```python
# line 46
if __name__ == "__main__":
    hold("left")
    release("left")
    print("hold + release done")
```

*Full explanation with example and common mistakes: [[06 - Concepts/Standalone file and demo guard|Standalone file and demo guard]].*

<!-- concepts:end -->

## Windows API and libraries used
- **Windows functions called** (through Python's built-in `ctypes`): `SetCursorPos`, `SetProcessDpiAwareness`, `mouse_event`
- No network call is made by the code in this file.

## Errors it handles
An unknown button raises ValueError, non-numbers raise TypeError, only one of x and y raises ValueError.

## How to call it
```python
pc.mouse.hold('left', 300, 300)
pc.mouse.move(600, 400, duration=1)
pc.mouse.release('left')
```

Names in [[04 - pc_control/pc_control|pc_control.py]]:

| Direct call | Guarded call with logging | Function in this file |
|---|---|---|
| `pc.mouse.hold(...)` | `pc.run("mouse.hold", ...)` | `hold()` |
| `pc.mouse.release(...)` | `pc.run("mouse.release", ...)` | `release()` |

## Run this file alone
```powershell
cd mouse
python hold_release.py
```
Most demos wait 3 seconds first, so you can click into a text box; the demo then uses the real mouse, keyboard or screen.

## Core code
```python
def check(button, x, y):
    if button not in DOWN:
        raise ValueError("button must be 'left', 'right' or 'middle', got %r" % (button,))
    if (x is None) != (y is None):
        raise ValueError("give both x and y, or neither")
    for name, value in (("x", x), ("y", y)):
        if value is not None and (isinstance(value, bool) or not isinstance(value, (int, float)) or value != value):
            raise TypeError("%s must be a number, got %r" % (name, value))

def hold(button="left", x=None, y=None):
    check(button, x, y)
    if x is not None:
        user32.SetCursorPos(int(x), int(y))
    user32.mouse_event(DOWN[button], 0, 0, 0, 0)

def release(button="left", x=None, y=None):
    check(button, x, y)
    if x is not None:
        user32.SetCursorPos(int(x), int(y))
    user32.mouse_event(UP[button], 0, 0, 0, 0)
```

> [!example]- Full code of hold_release.py (49 lines)
> ```python
> """hold_release.py - hold down or release a mouse button.
>
> Standalone file: needs nothing except Python. Run it with:  python hold_release.py
> Buttons: "left", "right", "middle".
> """
> import ctypes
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
> def check(button, x, y):
>     if button not in DOWN:
>         raise ValueError("button must be 'left', 'right' or 'middle', got %r" % (button,))
>     if (x is None) != (y is None):
>         raise ValueError("give both x and y, or neither")
>     for name, value in (("x", x), ("y", y)):
>         if value is not None and (isinstance(value, bool) or not isinstance(value, (int, float)) or value != value):
>             raise TypeError("%s must be a number, got %r" % (name, value))
>
>
> def hold(button="left", x=None, y=None):
>     """Press a mouse button and keep it held down.
>     If x and y are given, the cursor moves there first."""
>     check(button, x, y)
>     if x is not None:
>         user32.SetCursorPos(int(x), int(y))
>     user32.mouse_event(DOWN[button], 0, 0, 0, 0)
>
>
> def release(button="left", x=None, y=None):
>     """Release a mouse button that was held down.
>     If x and y are given, the cursor moves there first."""
>     check(button, x, y)
>     if x is not None:
>         user32.SetCursorPos(int(x), int(y))
>     user32.mouse_event(UP[button], 0, 0, 0, 0)
>
>
> if __name__ == "__main__":
>     hold("left")
>     release("left")
>     print("hold + release done")
> ```

## Tests
Checked by [[tests/test_mouse|test_mouse.py]], [[tests/test_pc_control|test_pc_control.py]]. See [[02 - Overview/Tests overview]].

## Related
- [[mouse/click]] - built from the same events
- [[mouse/drag]] - uses hold and release
- [[control/kill_switch]] - its release_everything() lets go of stuck buttons
- Same folder: [[mouse/move]], [[mouse/click]], [[mouse/drag]], [[mouse/scroll]]
- Folder overview: [[03 - Folder overviews/Folder - mouse]] · Home: [[00 - MAIN INFO]]
