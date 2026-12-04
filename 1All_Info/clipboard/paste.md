---
title: "paste.py"
aliases:
  - "paste.py"
  - "paste"
type: "code-file"
project-folder: "clipboard"
path: "clipboard/paste.py"
source: "C:\\Users\\samir\\OneDrive\\Desktop\\BBT\\Voice-Controlled PC Assistant\\clipboard\\paste.py"
lines: 22
functions:
  - "paste"
windows-api:
  - "keybd_event"
libraries: []
tested-by:
  - "[[tests/test_clipboard]]"
  - "[[tests/test_pc_control]]"
concepts:
  - "[[06 - Concepts/Keyboard events]]"
  - "[[06 - Concepts/Windows API]]"
  - "[[06 - Concepts/ctypes]]"
  - "[[06 - Concepts/time - pausing and polling]]"
  - "[[06 - Concepts/Standalone file and demo guard]]"
tags:
  - "voice-pc-assistant"
  - "code"
  - "folder/clipboard"
---
# paste.py

> Pastes the clipboard into the front window.

Part of [[03 - Folder overviews/Folder - clipboard|the clipboard folder]] · Project path `clipboard/paste.py` · Python 3.11 · 22 lines · **standalone file**: it imports no other project file.

## What it does
Pastes the clipboard into the front window.

## Functions
| Function | Signature | Meaning |
|---|---|---|
| `paste` | `paste()` | sends Ctrl+V. |

## How it works
Presses and releases Ctrl+V, then waits 0.1 s for the program to take the text. Combine it with set_clipboard to insert long or non-English text instantly.

<!-- concepts:start -->
## Concepts explained

> [!info] What this section is
> It explains, in plain language, every tool, library and Windows idea this file relies on. For each one you get **what it is**, then **exactly how this file uses it**, with the real lines of code. Longer versions with examples and common mistakes are in the concept notes (folder `06 - Concepts`).

**In this file:** [[06 - Concepts/Keyboard events|Keyboard events (keybd_event and virtual-key codes)]] · [[06 - Concepts/Windows API|The Windows API (user32, kernel32, gdi32 ...)]] · [[06 - Concepts/ctypes|ctypes (calling Windows from Python)]] · [[06 - Concepts/time - pausing and polling|time: pausing and polling]] · [[06 - Concepts/Standalone file and demo guard|The standalone file and its demo guard]]

### 1. Keyboard events (keybd_event and virtual-key codes)

**What it is.** `keybd_event(vk, scan, flags, extra)` tells Windows that a keyboard key went down or up. The key is named by a **virtual-key code** - a number such as `0x0D` for Enter, `0x1B` for Esc or `0x74` for F5. Letters use the code of the capital letter (`A` is `0x41`), digits use their ASCII code. Windows delivers the event to the window that has the keyboard focus, so the target program sees a real key press.

**How this file uses it.** Sends Ctrl+V - Ctrl down `0x11`, V down `0x56`, V up, Ctrl up - and waits 0.1 s for the program to take the text.

**In the code:**

```python
# line 12
    user32.keybd_event(0x11, 0, 0, 0)       # ctrl down

# line 13
    user32.keybd_event(0x56, 0, 0, 0)       # v down

# line 14
    user32.keybd_event(0x56, 0, 0x0002, 0)  # v up

# line 15
    user32.keybd_event(0x11, 0, 0x0002, 0)  # ctrl up
```

*Full explanation with example and common mistakes: [[06 - Concepts/Keyboard events|Keyboard events]].*

### 2. The Windows API (user32, kernel32, gdi32 ...)

**What it is.** The *Windows API* (also called Win32) is the set of thousands of functions Windows offers to programs: open windows, read keys, draw pixels, query processes, change power state. They live in system libraries. This project calls only the handful it needs, always through `ctypes`, and every call is explained in the table of each file.

**How this file uses it.** This file calls the Windows functions listed below (libraries: `user32`). Each call goes through `ctypes`; the table says what every function does.

| Windows function | Library | What it does |
|---|---|---|
| `keybd_event` | user32 | Sends a keyboard event: arguments are the virtual-key code, a scan code (0), flags (0x0001 extended key, 0x0002 key up) and extra info (0). |

*Full explanation with example and common mistakes: [[06 - Concepts/Windows API|Windows API]].*

### 3. ctypes (calling Windows from Python)

**What it is.** `ctypes` lets Python call functions that live in Windows' own system libraries (DLL files such as `user32.dll`) without installing anything. `ctypes.windll.user32` loads `user32.dll`; after that `user32.SetCursorPos(100, 200)` is an ordinary-looking Python call that moves the real cursor. This is how the mouse, keyboard, window, clipboard and screen files work.

**How this file uses it.** The file loads `user32` with `ctypes.windll` and calls its functions like Python functions.

**In the code:**

```python
# line 8
user32 = ctypes.windll.user32
```

*Full explanation with example and common mistakes: [[06 - Concepts/ctypes|ctypes]].*

### 4. time: pausing and polling

**What it is.** `time.sleep(seconds)` pauses the program, and `time.time()` reads the clock. Together they make two patterns used all over this project: a **short pause** so another program has time to react (for example 0.05 s after moving the cursor), and **polling** - checking something again and again until it is true or a deadline passes (for example waiting for a window to open).

**How this file uses it.** `time.sleep(0.1)` after Ctrl+V, so the program can take the text from the clipboard. The 3-second pause in the demo gives you time to click into a text box.

**In the code:**

```python
# line 16
    time.sleep(0.1)

# line 20
    time.sleep(3)  # click into a text box now
```

*Full explanation with example and common mistakes: [[06 - Concepts/time - pausing and polling|time - pausing and polling]].*

### 5. The standalone file and its demo guard

**What it is.** Every project file ends with `if __name__ == "__main__":` followed by a small demo. Python sets the special name `__name__` to `"__main__"` only when the file is **run directly** (`python click.py`). When another program loads the file, `__name__` is the module's name and the block is skipped. So one file can be both a **library** (other code calls its functions) and a **runnable demo**.

**How this file uses it.** The file ends with a demo that runs only when you start the file directly. Because the file imports no other project file, it works alone.

```python
# line 19
if __name__ == "__main__":
    time.sleep(3)  # click into a text box now
    paste()
    print("pasted")
```

*Full explanation with example and common mistakes: [[06 - Concepts/Standalone file and demo guard|Standalone file and demo guard]].*

<!-- concepts:end -->

## Windows API and libraries used
- **Windows functions called** (through Python's built-in `ctypes`): `keybd_event`
- No network call is made by the code in this file.

## Errors it handles
None. With an empty clipboard nothing is pasted.

## How to call it
```python
pc.clipboard.set_clipboard('hello')
pc.clipboard.paste()
```

Names in [[04 - pc_control/pc_control|pc_control.py]]:

| Direct call | Guarded call with logging | Function in this file |
|---|---|---|
| `pc.clipboard.paste(...)` | `pc.run("clipboard.paste", ...)` | `paste()` |

## Run this file alone
```powershell
cd clipboard
python paste.py
```
Most demos wait 3 seconds first, so you can click into a text box; the demo then uses the real mouse, keyboard or screen.

## Core code
```python
def paste():
    user32.keybd_event(0x11, 0, 0, 0)       # ctrl down
    user32.keybd_event(0x56, 0, 0, 0)       # v down
    user32.keybd_event(0x56, 0, 0x0002, 0)  # v up
    user32.keybd_event(0x11, 0, 0x0002, 0)  # ctrl up
    time.sleep(0.1)
```

> [!example]- Full code of paste.py (22 lines)
> ```python
> """paste.py - paste the clipboard into the front window (sends Ctrl+V).
>
> Standalone file. Run it with:  python paste.py
> """
> import ctypes
> import time
>
> user32 = ctypes.windll.user32
>
>
> def paste():
>     user32.keybd_event(0x11, 0, 0, 0)       # ctrl down
>     user32.keybd_event(0x56, 0, 0, 0)       # v down
>     user32.keybd_event(0x56, 0, 0x0002, 0)  # v up
>     user32.keybd_event(0x11, 0, 0x0002, 0)  # ctrl up
>     time.sleep(0.1)
>
>
> if __name__ == "__main__":
>     time.sleep(3)  # click into a text box now
>     paste()
>     print("pasted")
> ```

## Tests
Checked by [[tests/test_clipboard|test_clipboard.py]], [[tests/test_pc_control|test_pc_control.py]]. See [[02 - Overview/Tests overview]].

## Related
- Same folder: [[clipboard/get_clipboard]], [[clipboard/set_clipboard]], [[clipboard/copy_selection]]
- Folder overview: [[03 - Folder overviews/Folder - clipboard]] · Home: [[00 - MAIN INFO]]
