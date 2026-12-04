---
title: "hotkey.py"
aliases:
  - "hotkey.py"
  - "hotkey"
type: "code-file"
project-folder: "keyboard"
path: "keyboard/hotkey.py"
source: "C:\\Users\\samir\\OneDrive\\Desktop\\BBT\\Voice-Controlled PC Assistant\\keyboard\\hotkey.py"
lines: 63
functions:
  - "key_code"
  - "key_event"
  - "hotkey"
windows-api:
  - "VkKeyScanW"
  - "keybd_event"
libraries: []
tested-by:
  - "[[tests/test_keyboard]]"
  - "[[tests/test_pc_control]]"
concepts:
  - "[[06 - Concepts/Keyboard events]]"
  - "[[06 - Concepts/Windows API]]"
  - "[[06 - Concepts/ctypes]]"
  - "[[06 - Concepts/time - pausing and polling]]"
  - "[[06 - Concepts/try except finally]]"
  - "[[06 - Concepts/Input validation]]"
  - "[[06 - Concepts/Standalone file and demo guard]]"
tags:
  - "voice-pc-assistant"
  - "code"
  - "folder/keyboard"
---
# hotkey.py

> Presses key combinations such as Ctrl+C, Alt+Tab, Win+D or Ctrl+Shift+Esc.

Part of [[03 - Folder overviews/Folder - keyboard|the keyboard folder]] · Project path `keyboard/hotkey.py` · Python 3.11 · 63 lines · **standalone file**: it imports no other project file.

## What it does
Presses key combinations such as Ctrl+C, Alt+Tab, Win+D or Ctrl+Shift+Esc.

## Functions
| Function | Signature | Meaning |
|---|---|---|
| `hotkey` | `hotkey(*keys)` | hold the keys down in the order given, release in reverse order. |

## How it works
All key names are converted to codes FIRST, so one unknown key means nothing at all is pressed (no modifier is left stuck). Then the keys are pressed in order and released in reverse order inside try/finally, so even a failure halfway releases whatever was pressed.

<!-- concepts:start -->
## Concepts explained

> [!info] What this section is
> It explains, in plain language, every tool, library and Windows idea this file relies on. For each one you get **what it is**, then **exactly how this file uses it**, with the real lines of code. Longer versions with examples and common mistakes are in the concept notes (folder `06 - Concepts`).

**In this file:** [[06 - Concepts/Keyboard events|Keyboard events (keybd_event and virtual-key codes)]] · [[06 - Concepts/Windows API|The Windows API (user32, kernel32, gdi32 ...)]] · [[06 - Concepts/ctypes|ctypes (calling Windows from Python)]] · [[06 - Concepts/time - pausing and polling|time: pausing and polling]] · [[06 - Concepts/try except finally|try / except / finally]] · [[06 - Concepts/Input validation|Input validation]] · [[06 - Concepts/Standalone file and demo guard|The standalone file and its demo guard]]

### 1. Keyboard events (keybd_event and virtual-key codes)

**What it is.** `keybd_event(vk, scan, flags, extra)` tells Windows that a keyboard key went down or up. The key is named by a **virtual-key code** - a number such as `0x0D` for Enter, `0x1B` for Esc or `0x74` for F5. Letters use the code of the capital letter (`A` is `0x41`), digits use their ASCII code. Windows delivers the event to the window that has the keyboard focus, so the target program sees a real key press.

**How this file uses it.** `key_event(vk, up=False)` sends a down or up event. `hotkey('ctrl', 'c')` converts every name to a code first, presses the keys in order, and releases them in reverse order inside `finally`.

**In the code:**

```python
# line 11
user32.VkKeyScanW.restype = ctypes.c_short

# line 33
        code = user32.VkKeyScanW(ord(name))

# line 42
    user32.keybd_event(vk, 0, flags, 0)
```

*Full explanation with example and common mistakes: [[06 - Concepts/Keyboard events|Keyboard events]].*

### 2. The Windows API (user32, kernel32, gdi32 ...)

**What it is.** The *Windows API* (also called Win32) is the set of thousands of functions Windows offers to programs: open windows, read keys, draw pixels, query processes, change power state. They live in system libraries. This project calls only the handful it needs, always through `ctypes`, and every call is explained in the table of each file.

**How this file uses it.** This file calls the Windows functions listed below (libraries: `user32`). Each call goes through `ctypes`; the table says what every function does.

| Windows function | Library | What it does |
|---|---|---|
| `VkKeyScanW` | user32 | Finds which key (and Shift state) types a given character on the current keyboard layout; returns -1 when no key does. |
| `keybd_event` | user32 | Sends a keyboard event: arguments are the virtual-key code, a scan code (0), flags (0x0001 extended key, 0x0002 key up) and extra info (0). |

*Full explanation with example and common mistakes: [[06 - Concepts/Windows API|Windows API]].*

### 3. ctypes (calling Windows from Python)

**What it is.** `ctypes` lets Python call functions that live in Windows' own system libraries (DLL files such as `user32.dll`) without installing anything. `ctypes.windll.user32` loads `user32.dll`; after that `user32.SetCursorPos(100, 200)` is an ordinary-looking Python call that moves the real cursor. This is how the mouse, keyboard, window, clipboard and screen files work.

**How this file uses it.** The file loads `user32` with `ctypes.windll` and calls its functions like Python functions.

**In the code:**

```python
# line 10
user32 = ctypes.windll.user32

# line 11
user32.VkKeyScanW.restype = ctypes.c_short
```

*Full explanation with example and common mistakes: [[06 - Concepts/ctypes|ctypes]].*

### 4. time: pausing and polling

**What it is.** `time.sleep(seconds)` pauses the program, and `time.time()` reads the clock. Together they make two patterns used all over this project: a **short pause** so another program has time to react (for example 0.05 s after moving the cursor), and **polling** - checking something again and again until it is true or a deadline passes (for example waiting for a window to open).

**How this file uses it.** `time.sleep(0.02)` between the key events, both while pressing and while releasing, so the program receiving the shortcut sees the keys arrive in order. (The 3-second pause in the demo gives you time to click into a text box.)

**In the code:**

```python
# line 53
            time.sleep(0.02)

# line 57
            time.sleep(0.02)

# line 61
    time.sleep(3)  # click into a text box that has some text
```

*Full explanation with example and common mistakes: [[06 - Concepts/time - pausing and polling|time - pausing and polling]].*

### 5. try / except / finally

**What it is.** `try` runs code that might fail. `except` catches a failure, and `finally` is a block that runs **no matter what** - whether the code succeeded, failed or returned early. This project relies on `finally` for one important promise: *whatever you pressed, you let go*. A key, a mouse button, a clipboard, a temporary file or a browser connection is always released, even if an error happens in the middle.

**How this file uses it.** The `try ... finally` blocks below make sure something is always put back or cleaned up - a pressed key or button, a clipboard, a temporary file, a debugging session - even when an error happens in the middle.

```python
# line 50
    try:
        for vk in codes:
            key_event(vk)
            time.sleep(0.02)
    finally:
        for vk in reversed(codes):
            key_event(vk, up=True)
            time.sleep(0.02)
```

*Full explanation with example and common mistakes: [[06 - Concepts/try except finally|try except finally]].*

### 6. Input validation

**What it is.** *Check first, act second.* Before a function presses a key, moves the cursor, deletes a file or starts a program, it checks that every argument makes sense. A wrong command then stops with a clear error message instead of doing something half-way or something unwanted. The checks use `isinstance(...)` and `raise TypeError(...)` / `raise ValueError(...)`.

**How this file uses it.** Before anything is done, the file checks its arguments and raises a clear error for a wrong one. The errors it can raise by itself are listed below.

- line 28: `TypeError` - key name must be text, got ...
- line 35: `ValueError` - there is no key for ... on this keyboard
- line 37: `ValueError` - unknown key: ...
- line 48: `ValueError` - give at least one key

*Full explanation with example and common mistakes: [[06 - Concepts/Input validation|Input validation]].*

### 7. The standalone file and its demo guard

**What it is.** Every project file ends with `if __name__ == "__main__":` followed by a small demo. Python sets the special name `__name__` to `"__main__"` only when the file is **run directly** (`python click.py`). When another program loads the file, `__name__` is the module's name and the block is skipped. So one file can be both a **library** (other code calls its functions) and a **runnable demo**.

**How this file uses it.** The file ends with a demo that runs only when you start the file directly. Because the file imports no other project file, it works alone.

```python
# line 60
if __name__ == "__main__":
    time.sleep(3)  # click into a text box that has some text
    hotkey("ctrl", "a")
    print("pressed Ctrl+A")
```

*Full explanation with example and common mistakes: [[06 - Concepts/Standalone file and demo guard|Standalone file and demo guard]].*

<!-- concepts:end -->

## Windows API and libraries used
- **Windows functions called** (through Python's built-in `ctypes`): `VkKeyScanW`, `keybd_event`
- No network call is made by the code in this file.

## Errors it handles
No keys raises ValueError; an unknown key raises ValueError; a non-text key raises TypeError.

## How to call it
```python
pc.keyboard.hotkey('ctrl', 'a')
pc.keyboard.hotkey('ctrl', 'c')
pc.keyboard.hotkey('alt', 'tab')
```

Names in [[04 - pc_control/pc_control|pc_control.py]]:

| Direct call | Guarded call with logging | Function in this file |
|---|---|---|
| `pc.keyboard.hotkey(...)` | `pc.run("keyboard.hotkey", ...)` | `hotkey()` |

## Run this file alone
```powershell
cd keyboard
python hotkey.py
```
Most demos wait 3 seconds first, so you can click into a text box; the demo then uses the real mouse, keyboard or screen.

## Core code
```python
def hotkey(*keys):
    if not keys:
        raise ValueError("give at least one key")
    codes = [key_code(k) for k in keys]
    try:
        for vk in codes:
            key_event(vk)
            time.sleep(0.02)
    finally:
        for vk in reversed(codes):
            key_event(vk, up=True)
            time.sleep(0.02)
```

> [!example]- Full code of hotkey.py (63 lines)
> ```python
> """hotkey.py - press key combinations such as Ctrl+C, Alt+Tab, Win+D.
>
> Standalone file: needs nothing except Python. Run it with:  python hotkey.py
> Usage:  hotkey("ctrl", "c")      hotkey("alt", "tab")      hotkey("ctrl", "shift", "esc")
> Keys are pressed in the order given and released in reverse order.
> """
> import ctypes
> import time
>
> user32 = ctypes.windll.user32
> user32.VkKeyScanW.restype = ctypes.c_short
>
> KEYS = {
>     "enter": 0x0D, "esc": 0x1B, "escape": 0x1B, "tab": 0x09, "space": 0x20,
>     "backspace": 0x08, "delete": 0x2E, "insert": 0x2D, "home": 0x24, "end": 0x23,
>     "pageup": 0x21, "pagedown": 0x22, "left": 0x25, "up": 0x26, "right": 0x27,
>     "down": 0x28, "shift": 0x10, "ctrl": 0x11, "control": 0x11, "alt": 0x12,
>     "win": 0x5B, "capslock": 0x14, "printscreen": 0x2C, "numlock": 0x90, "menu": 0x5D,
> }
> for n in range(1, 13):
>     KEYS["f%d" % n] = 0x70 + n - 1
> EXTENDED = {0x2E, 0x2D, 0x24, 0x23, 0x21, 0x22, 0x25, 0x26, 0x27, 0x28, 0x5B, 0x5C, 0x2C, 0x90, 0x5D}
>
>
> def key_code(name):
>     """Turn a key name into a Windows virtual-key code."""
>     if not isinstance(name, str):
>         raise TypeError("key name must be text, got %r" % (name,))
>     name = name.lower()
>     if name in KEYS:
>         return KEYS[name]
>     if len(name) == 1:
>         code = user32.VkKeyScanW(ord(name))
>         if code == -1:
>             raise ValueError("there is no key for %r on this keyboard" % name)
>         return code & 0xFF
>     raise ValueError("unknown key: %r" % name)
>
>
> def key_event(vk, up=False):
>     flags = (0x0001 if vk in EXTENDED else 0) | (0x0002 if up else 0)
>     user32.keybd_event(vk, 0, flags, 0)
>
>
> def hotkey(*keys):
>     """Hold all keys down in order, then release them in reverse order."""
>     if not keys:
>         raise ValueError("give at least one key")
>     codes = [key_code(k) for k in keys]
>     try:
>         for vk in codes:
>             key_event(vk)
>             time.sleep(0.02)
>     finally:
>         for vk in reversed(codes):
>             key_event(vk, up=True)
>             time.sleep(0.02)
>
>
> if __name__ == "__main__":
>     time.sleep(3)  # click into a text box that has some text
>     hotkey("ctrl", "a")
>     print("pressed Ctrl+A")
> ```

## Tests
Checked by [[tests/test_keyboard|test_keyboard.py]], [[tests/test_pc_control|test_pc_control.py]]. See [[02 - Overview/Tests overview]].

## Related
- [[keyboard/press_key]] - a single key
- Same folder: [[keyboard/type_text]], [[keyboard/paste_text]], [[keyboard/press_key]], [[keyboard/hold_key]], [[keyboard/release_key]], [[keyboard/media_keys]]
- Folder overview: [[03 - Folder overviews/Folder - keyboard]] · Home: [[00 - MAIN INFO]]
