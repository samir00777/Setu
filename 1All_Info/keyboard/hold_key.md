---
title: "hold_key.py"
aliases:
  - "hold_key.py"
  - "hold_key"
type: "code-file"
project-folder: "keyboard"
path: "keyboard/hold_key.py"
source: "C:\\Users\\samir\\OneDrive\\Desktop\\BBT\\Voice-Controlled PC Assistant\\keyboard\\hold_key.py"
lines: 49
functions:
  - "key_code"
  - "hold_key"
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
  - "[[06 - Concepts/Input validation]]"
  - "[[06 - Concepts/Standalone file and demo guard]]"
tags:
  - "voice-pc-assistant"
  - "code"
  - "folder/keyboard"
---
# hold_key.py

> Presses a key and keeps it held down (for example Shift) until release_key.py lets go.

Part of [[03 - Folder overviews/Folder - keyboard|the keyboard folder]] · Project path `keyboard/hold_key.py` · Python 3.11 · 49 lines · **standalone file**: it imports no other project file.

## What it does
Presses a key and keeps it held down (for example Shift) until release_key.py lets go.

## Functions
| Function | Signature | Meaning |
|---|---|---|
| `hold_key` | `hold_key(key)` | key down, stays down. |

## How it works
Sends only the key-down event (with the extended flag where needed). While Shift is held, every typed letter becomes a capital. Always pair it with release_key, otherwise the key stays 'stuck'.

<!-- concepts:start -->
## Concepts explained

> [!info] What this section is
> It explains, in plain language, every tool, library and Windows idea this file relies on. For each one you get **what it is**, then **exactly how this file uses it**, with the real lines of code. Longer versions with examples and common mistakes are in the concept notes (folder `06 - Concepts`).

**In this file:** [[06 - Concepts/Keyboard events|Keyboard events (keybd_event and virtual-key codes)]] · [[06 - Concepts/Windows API|The Windows API (user32, kernel32, gdi32 ...)]] · [[06 - Concepts/ctypes|ctypes (calling Windows from Python)]] · [[06 - Concepts/time - pausing and polling|time: pausing and polling]] · [[06 - Concepts/Input validation|Input validation]] · [[06 - Concepts/Standalone file and demo guard|The standalone file and its demo guard]]

### 1. Keyboard events (keybd_event and virtual-key codes)

**What it is.** `keybd_event(vk, scan, flags, extra)` tells Windows that a keyboard key went down or up. The key is named by a **virtual-key code** - a number such as `0x0D` for Enter, `0x1B` for Esc or `0x74` for F5. Letters use the code of the capital letter (`A` is `0x41`), digits use their ASCII code. Windows delivers the event to the window that has the keyboard focus, so the target program sees a real key press.

**How this file uses it.** Sends only the key-down event: `user32.keybd_event(vk, 0, 0x0001 if vk in EXTENDED else 0, 0)`. `vk` comes from `key_code(name)`; the `EXTENDED` set holds the keys that need the extended flag (arrows, Home, End, Page Up/Down, Insert, Delete, Windows key and a few others).

**In the code:**

```python
# line 10
user32.VkKeyScanW.restype = ctypes.c_short

# line 32
        code = user32.VkKeyScanW(ord(name))

# line 42
    user32.keybd_event(vk, 0, 0x0001 if vk in EXTENDED else 0, 0)

# line 48
    user32.keybd_event(key_code("j"), 0, 0x0002, 0)  # let go of j again (demo only)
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
# line 9
user32 = ctypes.windll.user32

# line 10
user32.VkKeyScanW.restype = ctypes.c_short
```

*Full explanation with example and common mistakes: [[06 - Concepts/ctypes|ctypes]].*

### 4. time: pausing and polling

**What it is.** `time.sleep(seconds)` pauses the program, and `time.time()` reads the clock. Together they make two patterns used all over this project: a **short pause** so another program has time to react (for example 0.05 s after moving the cursor), and **polling** - checking something again and again until it is true or a deadline passes (for example waiting for a window to open).

**How this file uses it.** `time` is used only in the demo at the bottom: it holds the `j` key for 1 second and then lets go. The function `hold_key` itself has no pause.

**In the code:**

```python
# line 47
    time.sleep(1)
```

*Full explanation with example and common mistakes: [[06 - Concepts/time - pausing and polling|time - pausing and polling]].*

### 5. Input validation

**What it is.** *Check first, act second.* Before a function presses a key, moves the cursor, deletes a file or starts a program, it checks that every argument makes sense. A wrong command then stops with a clear error message instead of doing something half-way or something unwanted. The checks use `isinstance(...)` and `raise TypeError(...)` / `raise ValueError(...)`.

**How this file uses it.** Before anything is done, the file checks its arguments and raises a clear error for a wrong one. The errors it can raise by itself are listed below.

- line 27: `TypeError` - key name must be text, got ...
- line 34: `ValueError` - there is no key for ... on this keyboard
- line 36: `ValueError` - unknown key: ...

*Full explanation with example and common mistakes: [[06 - Concepts/Input validation|Input validation]].*

### 6. The standalone file and its demo guard

**What it is.** Every project file ends with `if __name__ == "__main__":` followed by a small demo. Python sets the special name `__name__` to `"__main__"` only when the file is **run directly** (`python click.py`). When another program loads the file, `__name__` is the module's name and the block is skipped. So one file can be both a **library** (other code calls its functions) and a **runnable demo**.

**How this file uses it.** The file ends with a demo that runs only when you start the file directly. Because the file imports no other project file, it works alone.

```python
# line 45
if __name__ == "__main__":
    hold_key("j")
    time.sleep(1)
    user32.keybd_event(key_code("j"), 0, 0x0002, 0)  # let go of j again (demo only)
    print("held j for 1 second and released it")
```

*Full explanation with example and common mistakes: [[06 - Concepts/Standalone file and demo guard|Standalone file and demo guard]].*

<!-- concepts:end -->

## Windows API and libraries used
- **Windows functions called** (through Python's built-in `ctypes`): `VkKeyScanW`, `keybd_event`
- No network call is made by the code in this file.

## Errors it handles
Same name checks as press_key: unknown key or character without a key raises ValueError, non-text raises TypeError.

## How to call it
```python
pc.keyboard.hold_key('shift')
pc.keyboard.press('a')      # types A
pc.keyboard.release_key('shift')
```

Names in [[04 - pc_control/pc_control|pc_control.py]]:

| Direct call | Guarded call with logging | Function in this file |
|---|---|---|
| `pc.keyboard.hold_key(...)` | `pc.run("keyboard.hold_key", ...)` | `hold_key()` |

## Run this file alone
```powershell
cd keyboard
python hold_key.py
```
Most demos wait 3 seconds first, so you can click into a text box; the demo then uses the real mouse, keyboard or screen.

## Core code
```python
def hold_key(key):
    vk = key_code(key)
    user32.keybd_event(vk, 0, 0x0001 if vk in EXTENDED else 0, 0)
```

> [!example]- Full code of hold_key.py (49 lines)
> ```python
> """hold_key.py - hold a key down (for example Shift) until release_key.py releases it.
>
> Standalone file: needs nothing except Python. Run it with:  python hold_key.py
> Always release what you hold, otherwise the key stays "stuck" down.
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
> def hold_key(key):
>     """Press `key` and keep it held down."""
>     vk = key_code(key)
>     user32.keybd_event(vk, 0, 0x0001 if vk in EXTENDED else 0, 0)
>
>
> if __name__ == "__main__":
>     hold_key("j")
>     time.sleep(1)
>     user32.keybd_event(key_code("j"), 0, 0x0002, 0)  # let go of j again (demo only)
>     print("held j for 1 second and released it")
> ```

## Tests
Checked by [[tests/test_keyboard|test_keyboard.py]], [[tests/test_pc_control|test_pc_control.py]]. See [[02 - Overview/Tests overview]].

## Related
- [[keyboard/release_key]] - lets go again
- [[control/kill_switch]] - releases stuck keys
- Same folder: [[keyboard/type_text]], [[keyboard/paste_text]], [[keyboard/press_key]], [[keyboard/hotkey]], [[keyboard/release_key]], [[keyboard/media_keys]]
- Folder overview: [[03 - Folder overviews/Folder - keyboard]] · Home: [[00 - MAIN INFO]]
