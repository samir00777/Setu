---
title: "click.py"
aliases:
  - "click.py"
  - "click"
type: "code-file"
project-folder: "mouse"
path: "mouse/click.py"
source: "C:\\Users\\samir\\OneDrive\\Desktop\\BBT\\Voice-Controlled PC Assistant\\mouse\\click.py"
lines: 53
functions:
  - "click"
  - "double_click"
  - "right_click"
  - "middle_click"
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
  - "[[06 - Concepts/time - pausing and polling]]"
  - "[[06 - Concepts/Input validation]]"
  - "[[06 - Concepts/Standalone file and demo guard]]"
tags:
  - "voice-pc-assistant"
  - "code"
  - "folder/mouse"
---
# click.py

> Left, double, right and middle click at the current position or at a given point.

Part of [[03 - Folder overviews/Folder - mouse|the mouse folder]] · Project path `mouse/click.py` · Python 3.11 · 53 lines · **standalone file**: it imports no other project file.

## What it does
Left, double, right and middle click at the current position or at a given point.

## Functions
| Function | Signature | Meaning |
|---|---|---|
| `click` | `click(x=None, y=None, button='left', clicks=1, interval=0.05)` | the general click. |
| `double_click` | `double_click(x=None, y=None)` | two quick left clicks. |
| `right_click` | `right_click(x=None, y=None)` | opens the context menu. |
| `middle_click` | `middle_click(x=None, y=None)` | presses the wheel (closes browser tabs). |

## How it works
A click is two events at the same spot: button down, then button up. The receiving program decides what a click means. A double click is two clicks closer together than the Windows double-click time (about half a second), so the code waits only 0.05 s between them. Each button has its own pair of event codes (left 0x0002/0x0004, right 0x0008/0x0010, middle 0x0020/0x0040). If x and y are given the cursor is moved there first; otherwise the click happens wherever the cursor is.

<!-- concepts:start -->
## Concepts explained

> [!info] What this section is
> It explains, in plain language, every tool, library and Windows idea this file relies on. For each one you get **what it is**, then **exactly how this file uses it**, with the real lines of code. Longer versions with examples and common mistakes are in the concept notes (folder `06 - Concepts`).

**In this file:** [[06 - Concepts/Mouse events|Mouse events (mouse_event)]] · [[06 - Concepts/Windows API|The Windows API (user32, kernel32, gdi32 ...)]] · [[06 - Concepts/ctypes|ctypes (calling Windows from Python)]] · [[06 - Concepts/Screen coordinates and DPI|Screen coordinates and display scaling (DPI)]] · [[06 - Concepts/time - pausing and polling|time: pausing and polling]] · [[06 - Concepts/Input validation|Input validation]] · [[06 - Concepts/Standalone file and demo guard|The standalone file and its demo guard]]

### 1. Mouse events (mouse_event)

**What it is.** `mouse_event` tells Windows that something happened with the mouse: a button went down, a button went up, or the wheel turned. Windows delivers it to the window under the cursor exactly like a real mouse, so the target program cannot tell the difference. A click is two events (down, then up); a drag is down, movement, up; a scroll is one wheel event. The cursor itself is moved separately with `SetCursorPos`.

**How this file uses it.** A click is `user32.mouse_event(DOWN[button], 0, 0, 0, 0)` followed by `user32.mouse_event(UP[button], 0, 0, 0, 0)`. The two dictionaries hold the flags: left `0x0002`/`0x0004`, right `0x0008`/`0x0010`, middle `0x0020`/`0x0040`. With `clicks` above 1 the pair is repeated with `interval` seconds between (0.05 s by default), which makes a double or triple click. If `x` and `y` are given, `SetCursorPos` moves the cursor first.

**In the code:**

```python
# line 31
        user32.SetCursorPos(int(x), int(y))

# line 33
        user32.mouse_event(DOWN[button], 0, 0, 0, 0)

# line 34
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
# line 9
user32 = ctypes.windll.user32

# line 11
    ctypes.windll.shcore.SetProcessDpiAwareness(2)  # real pixels on high-DPI screens
```

*Full explanation with example and common mistakes: [[06 - Concepts/ctypes|ctypes]].*

### 4. Screen coordinates and display scaling (DPI)

**What it is.** Positions on the screen are counted in **pixels** from the top-left corner: x grows to the right, y grows **down**. On a PC with display scaling (for example 125 %), Windows can lie to a program and report "scaled" coordinates. The files in this project therefore call `SetProcessDpiAwareness(2)` first, which tells Windows: *give me the real pixels*. After that, every number from `GetSystemMetrics`, `GetCursorPos`, `GetWindowRect` or a screenshot refers to the same real pixel grid.

**How this file uses it.** At load time it calls `SetProcessDpiAwareness(2)` (inside `try/except`, because it can only be set once), so every position it reads or uses is a real pixel.

**In the code:**

```python
# line 11
    ctypes.windll.shcore.SetProcessDpiAwareness(2)  # real pixels on high-DPI screens
```

*Full explanation with example and common mistakes: [[06 - Concepts/Screen coordinates and DPI|Screen coordinates and DPI]].*

### 5. time: pausing and polling

**What it is.** `time.sleep(seconds)` pauses the program, and `time.time()` reads the clock. Together they make two patterns used all over this project: a **short pause** so another program has time to react (for example 0.05 s after moving the cursor), and **polling** - checking something again and again until it is true or a deadline passes (for example waiting for a window to open).

**How this file uses it.** `time.sleep(interval)` waits 0.05 s between the clicks of a repeated click (`clicks` above 1). That gap is shorter than the Windows double-click time (about half a second), so two clicks count as a **double click**. There is no pause after a single click.

**In the code:**

```python
# line 36
            time.sleep(interval)
```

*Full explanation with example and common mistakes: [[06 - Concepts/time - pausing and polling|time - pausing and polling]].*

### 6. Input validation

**What it is.** *Check first, act second.* Before a function presses a key, moves the cursor, deletes a file or starts a program, it checks that every argument makes sense. A wrong command then stops with a clear error message instead of doing something half-way or something unwanted. The checks use `isinstance(...)` and `raise TypeError(...)` / `raise ValueError(...)`.

**How this file uses it.** Before anything is done, the file checks its arguments and raises a clear error for a wrong one. The errors it can raise by itself are listed below.

- line 22: `ValueError` - button must be 'left', 'right' or 'middle', got ...
- line 24: `ValueError` - give both x and y, or neither
- line 27: `TypeError` - ... must be a number, got ...
- line 29: `ValueError` - clicks must be a whole number of 1 or more, got ...

*Full explanation with example and common mistakes: [[06 - Concepts/Input validation|Input validation]].*

### 7. The standalone file and its demo guard

**What it is.** Every project file ends with `if __name__ == "__main__":` followed by a small demo. Python sets the special name `__name__` to `"__main__"` only when the file is **run directly** (`python click.py`). When another program loads the file, `__name__` is the module's name and the block is skipped. So one file can be both a **library** (other code calls its functions) and a **runnable demo**.

**How this file uses it.** The file ends with a demo that runs only when you start the file directly. Because the file imports no other project file, it works alone.

```python
# line 51
if __name__ == "__main__":
    click()
    print("clicked at the current position")
```

*Full explanation with example and common mistakes: [[06 - Concepts/Standalone file and demo guard|Standalone file and demo guard]].*

<!-- concepts:end -->

## Windows API and libraries used
- **Windows functions called** (through Python's built-in `ctypes`): `SetCursorPos`, `SetProcessDpiAwareness`, `mouse_event`
- No network call is made by the code in this file.

## Errors it handles
An unknown button name, a click count of 0, -1, 2.5 or True, or giving only x without y raises ValueError. Non-numeric coordinates raise TypeError. All checks run first, so a refused click never presses anything.

## How to call it
```python
pc.mouse.click(500, 300)
pc.mouse.double_click(960, 540)
pc.mouse.right_click()
pc.mouse.click(500, 300, clicks=3)   # triple click selects a whole paragraph
```

Names in [[04 - pc_control/pc_control|pc_control.py]]:

| Direct call | Guarded call with logging | Function in this file |
|---|---|---|
| `pc.mouse.click(...)` | `pc.run("mouse.click", ...)` | `click()` |
| `pc.mouse.double_click(...)` | `pc.run("mouse.double_click", ...)` | `double_click()` |
| `pc.mouse.right_click(...)` | `pc.run("mouse.right_click", ...)` | `right_click()` |
| `pc.mouse.middle_click(...)` | `pc.run("mouse.middle_click", ...)` | `middle_click()` |

## Run this file alone
```powershell
cd mouse
python click.py
```
Most demos wait 3 seconds first, so you can click into a text box; the demo then uses the real mouse, keyboard or screen.

## Core code
```python
def click(x=None, y=None, button="left", clicks=1, interval=0.05):
    if button not in DOWN:
        raise ValueError("button must be 'left', 'right' or 'middle', got %r" % (button,))
    if (x is None) != (y is None):
        raise ValueError("give both x and y, or neither")
    for name, value in (("x", x), ("y", y)):
        if value is not None and (isinstance(value, bool) or not isinstance(value, (int, float)) or value != value):
            raise TypeError("%s must be a number, got %r" % (name, value))
    if isinstance(clicks, bool) or not isinstance(clicks, int) or clicks < 1:
        raise ValueError("clicks must be a whole number of 1 or more, got %r" % (clicks,))
    if x is not None:
        user32.SetCursorPos(int(x), int(y))
    for i in range(clicks):
        user32.mouse_event(DOWN[button], 0, 0, 0, 0)
        user32.mouse_event(UP[button], 0, 0, 0, 0)
        if i < clicks - 1:
            time.sleep(interval)

def double_click(x=None, y=None):
    click(x, y, clicks=2)

def right_click(x=None, y=None):
    click(x, y, button="right")

def middle_click(x=None, y=None):
    click(x, y, button="middle")
```

> [!example]- Full code of click.py (53 lines)
> ```python
> """click.py - click, double click, right click and middle click.
>
> Standalone file: needs nothing except Python. Run it with:  python click.py
> Every function clicks at the current cursor position, or at (x, y) if given.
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
> def click(x=None, y=None, button="left", clicks=1, interval=0.05):
>     """Click a mouse button `clicks` times (default: one left click)."""
>     if button not in DOWN:
>         raise ValueError("button must be 'left', 'right' or 'middle', got %r" % (button,))
>     if (x is None) != (y is None):
>         raise ValueError("give both x and y, or neither")
>     for name, value in (("x", x), ("y", y)):
>         if value is not None and (isinstance(value, bool) or not isinstance(value, (int, float)) or value != value):
>             raise TypeError("%s must be a number, got %r" % (name, value))
>     if isinstance(clicks, bool) or not isinstance(clicks, int) or clicks < 1:
>         raise ValueError("clicks must be a whole number of 1 or more, got %r" % (clicks,))
>     if x is not None:
>         user32.SetCursorPos(int(x), int(y))
>     for i in range(clicks):
>         user32.mouse_event(DOWN[button], 0, 0, 0, 0)
>         user32.mouse_event(UP[button], 0, 0, 0, 0)
>         if i < clicks - 1:
>             time.sleep(interval)
>
>
> def double_click(x=None, y=None):
>     click(x, y, clicks=2)
>
>
> def right_click(x=None, y=None):
>     click(x, y, button="right")
>
>
> def middle_click(x=None, y=None):
>     click(x, y, button="middle")
>
>
> if __name__ == "__main__":
>     click()
>     print("clicked at the current position")
> ```

## Tests
Checked by [[tests/test_mouse|test_mouse.py]], [[tests/test_pc_control|test_pc_control.py]]. See [[02 - Overview/Tests overview]].

## Related
- [[mouse/hold_release]] - the two halves of a click
- [[screen/find_text]] - finds the x, y to click
- [[ui_control/click_control]] - presses a control by name, no coordinates
- Same folder: [[mouse/move]], [[mouse/drag]], [[mouse/hold_release]], [[mouse/scroll]]
- Folder overview: [[03 - Folder overviews/Folder - mouse]] · Home: [[00 - MAIN INFO]]
