---
title: "scroll.py"
aliases:
  - "scroll.py"
  - "scroll"
type: "code-file"
project-folder: "mouse"
path: "mouse/scroll.py"
source: "C:\\Users\\samir\\OneDrive\\Desktop\\BBT\\Voice-Controlled PC Assistant\\mouse\\scroll.py"
lines: 60
functions:
  - "scroll"
  - "scroll_up"
  - "scroll_down"
  - "scroll_left"
  - "scroll_right"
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
# scroll.py

> Scrolls up, down, left or right with the mouse wheel.

Part of [[03 - Folder overviews/Folder - mouse|the mouse folder]] · Project path `mouse/scroll.py` · Python 3.11 · 60 lines · **standalone file**: it imports no other project file.

## What it does
Scrolls up, down, left or right with the mouse wheel.

## Functions
| Function | Signature | Meaning |
|---|---|---|
| `scroll` | `scroll(amount, horizontal=False, x=None, y=None)` | positive = up/right, negative = down/left. |
| `scroll_up` | `scroll_up(amount=3, x=None, y=None)` | always up; the sign you pass is ignored. |
| `scroll_down` | `scroll_down(amount=3, x=None, y=None)` | always down. |
| `scroll_left` | `scroll_left(amount=3, x=None, y=None)` | horizontal wheel, left. |
| `scroll_right` | `scroll_right(amount=3, x=None, y=None)` | horizontal wheel, right. |

## How it works
The wheel is a separate event that carries a number called the delta: 120 units are one notch. Windows delivers it to the window under the cursor, so x and y can move the cursor over the right window first. Fractions such as 0.5 are allowed, but many programs ignore anything smaller than one notch. The expression `& 0xFFFFFFFF` turns a negative number into the unsigned 32-bit form Windows expects (-360 becomes 0xFFFFFE98). A limit of 1000 notches per call protects against a typo.

<!-- concepts:start -->
## Concepts explained

> [!info] What this section is
> It explains, in plain language, every tool, library and Windows idea this file relies on. For each one you get **what it is**, then **exactly how this file uses it**, with the real lines of code. Longer versions with examples and common mistakes are in the concept notes (folder `06 - Concepts`).

**In this file:** [[06 - Concepts/Mouse events|Mouse events (mouse_event)]] · [[06 - Concepts/Windows API|The Windows API (user32, kernel32, gdi32 ...)]] · [[06 - Concepts/ctypes|ctypes (calling Windows from Python)]] · [[06 - Concepts/Screen coordinates and DPI|Screen coordinates and display scaling (DPI)]] · [[06 - Concepts/Input validation|Input validation]] · [[06 - Concepts/Standalone file and demo guard|The standalone file and its demo guard]]

### 1. Mouse events (mouse_event)

**What it is.** `mouse_event` tells Windows that something happened with the mouse: a button went down, a button went up, or the wheel turned. Windows delivers it to the window under the cursor exactly like a real mouse, so the target program cannot tell the difference. A click is two events (down, then up); a drag is down, movement, up; a scroll is one wheel event. The cursor itself is moved separately with `SetCursorPos`.

**How this file uses it.** Scrolling is a different event: `user32.mouse_event(flag, 0, 0, int(amount * 120) & 0xFFFFFFFF, 0)` with `WHEEL = 0x0800` for vertical and `HWHEEL = 0x1000` for horizontal scrolling. 120 units are one wheel notch; the `& 0xFFFFFFFF` turns a negative amount into the unsigned 32-bit number Windows expects (-360 becomes `0xFFFFFE98`). `scroll_up/down/left/right` just choose the sign and the direction.

**In the code:**

```python
# line 35
        user32.SetCursorPos(int(x), int(y))

# line 39
    user32.mouse_event(flag, 0, 0, int(amount * NOTCH) & 0xFFFFFFFF, 0)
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
# line 10
user32 = ctypes.windll.user32

# line 12
    ctypes.windll.shcore.SetProcessDpiAwareness(2)  # real pixels on high-DPI screens
```

*Full explanation with example and common mistakes: [[06 - Concepts/ctypes|ctypes]].*

### 4. Screen coordinates and display scaling (DPI)

**What it is.** Positions on the screen are counted in **pixels** from the top-left corner: x grows to the right, y grows **down**. On a PC with display scaling (for example 125 %), Windows can lie to a program and report "scaled" coordinates. The files in this project therefore call `SetProcessDpiAwareness(2)` first, which tells Windows: *give me the real pixels*. After that, every number from `GetSystemMetrics`, `GetCursorPos`, `GetWindowRect` or a screenshot refers to the same real pixel grid.

**How this file uses it.** At load time it calls `SetProcessDpiAwareness(2)` (inside `try/except`, because it can only be set once), so every position it reads or uses is a real pixel.

**In the code:**

```python
# line 12
    ctypes.windll.shcore.SetProcessDpiAwareness(2)  # real pixels on high-DPI screens
```

*Full explanation with example and common mistakes: [[06 - Concepts/Screen coordinates and DPI|Screen coordinates and DPI]].*

### 5. Input validation

**What it is.** *Check first, act second.* Before a function presses a key, moves the cursor, deletes a file or starts a program, it checks that every argument makes sense. A wrong command then stops with a clear error message instead of doing something half-way or something unwanted. The checks use `isinstance(...)` and `raise TypeError(...)` / `raise ValueError(...)`.

**How this file uses it.** Before anything is done, the file checks its arguments and raises a clear error for a wrong one. The errors it can raise by itself are listed below.

- line 26: `TypeError` - amount must be a number, got ...
- line 28: `ValueError` - amount is too large (limit ... notches)
- line 30: `ValueError` - give both x and y, or neither
- line 33: `TypeError` - ... must be a number, got ...

*Full explanation with example and common mistakes: [[06 - Concepts/Input validation|Input validation]].*

### 6. The standalone file and its demo guard

**What it is.** Every project file ends with `if __name__ == "__main__":` followed by a small demo. Python sets the special name `__name__` to `"__main__"` only when the file is **run directly** (`python click.py`). When another program loads the file, `__name__` is the module's name and the block is skipped. So one file can be both a **library** (other code calls its functions) and a **runnable demo**.

**How this file uses it.** The file ends with a demo that runs only when you start the file directly. Because the file imports no other project file, it works alone.

```python
# line 58
if __name__ == "__main__":
    scroll_down(5)
    print("scrolled down 5 notches")
```

*Full explanation with example and common mistakes: [[06 - Concepts/Standalone file and demo guard|Standalone file and demo guard]].*

<!-- concepts:end -->

## Windows API and libraries used
- **Windows functions called** (through Python's built-in `ctypes`): `SetCursorPos`, `SetProcessDpiAwareness`, `mouse_event`
- No network call is made by the code in this file.

## Errors it handles
An amount that is not a number raises TypeError; more than 1000 notches, or x without y, raises ValueError. Validation runs before the cursor moves, so a refused scroll leaves the cursor where it was.

## How to call it
```python
pc.mouse.scroll(-5)                       # down 5 notches at the current position
pc.mouse.scroll(2, x=960, y=540)         # up 2 notches over the middle of the screen
pc.mouse.scroll_right(3)
```

Names in [[04 - pc_control/pc_control|pc_control.py]]:

| Direct call | Guarded call with logging | Function in this file |
|---|---|---|
| `pc.mouse.scroll(...)` | `pc.run("mouse.scroll", ...)` | `scroll()` |
| `pc.mouse.scroll_up(...)` | `pc.run("mouse.scroll_up", ...)` | `scroll_up()` |
| `pc.mouse.scroll_down(...)` | `pc.run("mouse.scroll_down", ...)` | `scroll_down()` |
| `pc.mouse.scroll_left(...)` | `pc.run("mouse.scroll_left", ...)` | `scroll_left()` |
| `pc.mouse.scroll_right(...)` | `pc.run("mouse.scroll_right", ...)` | `scroll_right()` |

## Run this file alone
```powershell
cd mouse
python scroll.py
```
Most demos wait 3 seconds first, so you can click into a text box; the demo then uses the real mouse, keyboard or screen.

## Core code
```python
def scroll(amount, horizontal=False, x=None, y=None):
    if isinstance(amount, bool) or not isinstance(amount, (int, float)) or amount != amount:
        raise TypeError("amount must be a number, got %r" % (amount,))
    if abs(amount) > MAX_NOTCHES:
        raise ValueError("amount is too large (limit %d notches)" % MAX_NOTCHES)
    if (x is None) != (y is None):
        raise ValueError("give both x and y, or neither")
    for name, value in (("x", x), ("y", y)):
        if value is not None and (isinstance(value, bool) or not isinstance(value, (int, float)) or value != value):
            raise TypeError("%s must be a number, got %r" % (name, value))
    if x is not None:
        user32.SetCursorPos(int(x), int(y))
    if amount == 0:
        return
    flag = HWHEEL if horizontal else WHEEL
    user32.mouse_event(flag, 0, 0, int(amount * NOTCH) & 0xFFFFFFFF, 0)

def scroll_up(amount=3, x=None, y=None):
    scroll(abs(amount), x=x, y=y)

def scroll_down(amount=3, x=None, y=None):
    scroll(-abs(amount), x=x, y=y)

def scroll_left(amount=3, x=None, y=None):
    scroll(-abs(amount), horizontal=True, x=x, y=y)

def scroll_right(amount=3, x=None, y=None):
    scroll(abs(amount), horizontal=True, x=x, y=y)
```

> [!example]- Full code of scroll.py (60 lines)
> ```python
> """scroll.py - scroll up, down, left or right with the mouse wheel.
>
> Standalone file: needs nothing except Python. Run it with:  python scroll.py
> amount > 0  -> up (or right when horizontal=True)
> amount < 0  -> down (or left when horizontal=True)
> One unit = one wheel notch (about 3 lines in most apps). Fractions are allowed (0.5).
> """
> import ctypes
>
> user32 = ctypes.windll.user32
> try:
>     ctypes.windll.shcore.SetProcessDpiAwareness(2)  # real pixels on high-DPI screens
> except Exception:
>     pass
>
> WHEEL = 0x0800    # vertical wheel
> HWHEEL = 0x1000   # horizontal wheel
> NOTCH = 120       # Windows value for one wheel notch
> MAX_NOTCHES = 1000  # safety limit for one call
>
>
> def scroll(amount, horizontal=False, x=None, y=None):
>     """Scroll `amount` notches. Windows scrolls whatever is under the cursor,
>     so give x, y (or move the cursor first) to pick the window."""
>     if isinstance(amount, bool) or not isinstance(amount, (int, float)) or amount != amount:
>         raise TypeError("amount must be a number, got %r" % (amount,))
>     if abs(amount) > MAX_NOTCHES:
>         raise ValueError("amount is too large (limit %d notches)" % MAX_NOTCHES)
>     if (x is None) != (y is None):
>         raise ValueError("give both x and y, or neither")
>     for name, value in (("x", x), ("y", y)):
>         if value is not None and (isinstance(value, bool) or not isinstance(value, (int, float)) or value != value):
>             raise TypeError("%s must be a number, got %r" % (name, value))
>     if x is not None:
>         user32.SetCursorPos(int(x), int(y))
>     if amount == 0:
>         return
>     flag = HWHEEL if horizontal else WHEEL
>     user32.mouse_event(flag, 0, 0, int(amount * NOTCH) & 0xFFFFFFFF, 0)
>
>
> def scroll_up(amount=3, x=None, y=None):
>     scroll(abs(amount), x=x, y=y)
>
>
> def scroll_down(amount=3, x=None, y=None):
>     scroll(-abs(amount), x=x, y=y)
>
>
> def scroll_left(amount=3, x=None, y=None):
>     scroll(-abs(amount), horizontal=True, x=x, y=y)
>
>
> def scroll_right(amount=3, x=None, y=None):
>     scroll(abs(amount), horizontal=True, x=x, y=y)
>
>
> if __name__ == "__main__":
>     scroll_down(5)
>     print("scrolled down 5 notches")
> ```

## Tests
Checked by [[tests/test_mouse|test_mouse.py]], [[tests/test_pc_control|test_pc_control.py]]. See [[02 - Overview/Tests overview]].

## Related
- [[keyboard/press_key]] - page up / page down keys as an alternative
- [[screen/wait_for_text]] - wait for new content after scrolling
- Same folder: [[mouse/move]], [[mouse/click]], [[mouse/drag]], [[mouse/hold_release]]
- Folder overview: [[03 - Folder overviews/Folder - mouse]] · Home: [[00 - MAIN INFO]]
