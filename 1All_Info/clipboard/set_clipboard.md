---
title: "set_clipboard.py"
aliases:
  - "set_clipboard.py"
  - "set_clipboard"
type: "code-file"
project-folder: "clipboard"
path: "clipboard/set_clipboard.py"
source: "C:\\Users\\samir\\OneDrive\\Desktop\\BBT\\Voice-Controlled PC Assistant\\clipboard\\set_clipboard.py"
lines: 53
functions:
  - "open_clipboard"
  - "set_clipboard"
windows-api:
  - "CloseClipboard"
  - "EmptyClipboard"
  - "GetClipboardData"
  - "GlobalAlloc"
  - "GlobalLock"
  - "GlobalUnlock"
  - "OpenClipboard"
  - "SetClipboardData"
libraries: []
tested-by:
  - "[[tests/test_clipboard]]"
  - "[[tests/test_pc_control]]"
concepts:
  - "[[06 - Concepts/Windows clipboard]]"
  - "[[06 - Concepts/Unicode and UTF-16]]"
  - "[[06 - Concepts/Windows API]]"
  - "[[06 - Concepts/ctypes]]"
  - "[[06 - Concepts/time - pausing and polling]]"
  - "[[06 - Concepts/try except finally]]"
  - "[[06 - Concepts/Input validation]]"
  - "[[06 - Concepts/Standalone file and demo guard]]"
tags:
  - "voice-pc-assistant"
  - "code"
  - "folder/clipboard"
---
# set_clipboard.py

> Puts text on the clipboard.

Part of [[03 - Folder overviews/Folder - clipboard|the clipboard folder]] · Project path `clipboard/set_clipboard.py` · Python 3.11 · 53 lines · **standalone file**: it imports no other project file.

## What it does
Puts text on the clipboard.

## Functions
| Function | Signature | Meaning |
|---|---|---|
| `set_clipboard` | `set_clipboard(text)` | replaces the clipboard content. |

## How it works
The text is encoded as UTF-16, copied into movable global memory, and handed to Windows with SetClipboardData. All checks happen before the clipboard is touched, so a refused call keeps the old content.

<!-- concepts:start -->
## Concepts explained

> [!info] What this section is
> It explains, in plain language, every tool, library and Windows idea this file relies on. For each one you get **what it is**, then **exactly how this file uses it**, with the real lines of code. Longer versions with examples and common mistakes are in the concept notes (folder `06 - Concepts`).

**In this file:** [[06 - Concepts/Windows clipboard|The Windows clipboard]] · [[06 - Concepts/Unicode and UTF-16|Unicode and UTF-16]] · [[06 - Concepts/Windows API|The Windows API (user32, kernel32, gdi32 ...)]] · [[06 - Concepts/ctypes|ctypes (calling Windows from Python)]] · [[06 - Concepts/time - pausing and polling|time: pausing and polling]] · [[06 - Concepts/try except finally|try / except / finally]] · [[06 - Concepts/Input validation|Input validation]] · [[06 - Concepts/Standalone file and demo guard|The standalone file and its demo guard]]

### 1. The Windows clipboard

**What it is.** The clipboard is a place Windows keeps for copy and paste. Text is stored in the format **CF_UNICODETEXT** (number 13), which holds any language and emoji. To put text on it, a program must (1) open the clipboard, (2) empty it, (3) hand Windows a block of memory containing the text, (4) close it. To read, it opens the clipboard, locks the memory block Windows returns, reads the text and closes it again.

**How this file uses it.** Encodes the text (UTF-16 plus a terminator), reserves memory with `GlobalAlloc(0x0042, ...)`, copies the bytes in with `ctypes.memmove`, then (with retries) opens the clipboard, calls `EmptyClipboard`, hands the memory over with `SetClipboardData(13, handle)` and closes the clipboard in `finally`. Windows owns the memory afterwards.

**In the code:**

```python
# line 12
kernel32.GlobalAlloc.restype = ctypes.c_void_p

# line 13
kernel32.GlobalAlloc.argtypes = [ctypes.c_uint, ctypes.c_size_t]

# line 17
user32.OpenClipboard.argtypes = [ctypes.c_void_p]

# line 18
user32.GetClipboardData.restype = ctypes.c_void_p

# line 19
user32.GetClipboardData.argtypes = [ctypes.c_uint]
```

*Full explanation with example and common mistakes: [[06 - Concepts/Windows clipboard|Windows clipboard]].*

### 2. Unicode and UTF-16

**What it is.** Python text is *Unicode*: every letter of every language has a number. Windows' own text functions expect **UTF-16**, where most letters take 2 bytes and rarer characters such as emoji take 4 (a *surrogate pair*). `text.encode("utf-16-le")` converts Python text to those bytes; Windows also wants a final two zero bytes (a *null terminator*) at the end.

**How this file uses it.** `data = text.encode("utf-16-le") + b"\x00\x00"` produces the bytes Windows expects. The text is first checked: a null character (`\x00`) would end the string early, so it raises `ValueError`; non-text raises `TypeError`.

**In the code:**

```python
# line 38
    data = text.encode("utf-16-le") + b"\x00\x00"
```

*Full explanation with example and common mistakes: [[06 - Concepts/Unicode and UTF-16|Unicode and UTF-16]].*

### 3. The Windows API (user32, kernel32, gdi32 ...)

**What it is.** The *Windows API* (also called Win32) is the set of thousands of functions Windows offers to programs: open windows, read keys, draw pixels, query processes, change power state. They live in system libraries. This project calls only the handful it needs, always through `ctypes`, and every call is explained in the table of each file.

**How this file uses it.** This file calls the Windows functions listed below (libraries: `kernel32`, `user32`). Each call goes through `ctypes`; the table says what every function does.

| Windows function | Library | What it does |
|---|---|---|
| `CloseClipboard` | user32 | Closes the clipboard so other programs can use it again. |
| `EmptyClipboard` | user32 | Removes everything from the clipboard (needed before putting new data on it). |
| `GetClipboardData` | user32 | Gets the clipboard's data in a given format. |
| `GlobalAlloc` | kernel32 | Reserves a block of memory; 0x0042 means movable and zero-filled. |
| `GlobalLock` | kernel32 | Locks a memory block and returns its address so it can be read or written. |
| `GlobalUnlock` | kernel32 | Unlocks the memory block again. |
| `OpenClipboard` | user32 | Opens the clipboard for this program; fails while another program has it open. |
| `SetClipboardData` | user32 | Puts a block of memory on the clipboard in a given format (13 = Unicode text); Windows then owns the memory. |

*Full explanation with example and common mistakes: [[06 - Concepts/Windows API|Windows API]].*

### 4. ctypes (calling Windows from Python)

**What it is.** `ctypes` lets Python call functions that live in Windows' own system libraries (DLL files such as `user32.dll`) without installing anything. `ctypes.windll.user32` loads `user32.dll`; after that `user32.SetCursorPos(100, 200)` is an ordinary-looking Python call that moves the real cursor. This is how the mouse, keyboard, window, clipboard and screen files work.

**How this file uses it.** The file loads `kernel32`, `user32` with `ctypes.windll` and calls their functions like Python functions. It declares `argtypes` / `restype` for functions that take handles or pointers, so values are passed correctly.

**In the code:**

```python
# line 9
user32 = ctypes.windll.user32

# line 10
kernel32 = ctypes.windll.kernel32

# line 12
kernel32.GlobalAlloc.restype = ctypes.c_void_p

# line 13
kernel32.GlobalAlloc.argtypes = [ctypes.c_uint, ctypes.c_size_t]

# line 14
kernel32.GlobalLock.restype = ctypes.c_void_p
```

*Full explanation with example and common mistakes: [[06 - Concepts/ctypes|ctypes]].*

### 5. time: pausing and polling

**What it is.** `time.sleep(seconds)` pauses the program, and `time.time()` reads the clock. Together they make two patterns used all over this project: a **short pause** so another program has time to react (for example 0.05 s after moving the cursor), and **polling** - checking something again and again until it is true or a deadline passes (for example waiting for a window to open).

**How this file uses it.** `time.sleep(0.05)` between up to 20 attempts to open a clipboard that another program is using.

**In the code:**

```python
# line 28
        time.sleep(0.05)
```

*Full explanation with example and common mistakes: [[06 - Concepts/time - pausing and polling|time - pausing and polling]].*

### 6. try / except / finally

**What it is.** `try` runs code that might fail. `except` catches a failure, and `finally` is a block that runs **no matter what** - whether the code succeeded, failed or returned early. This project relies on `finally` for one important promise: *whatever you pressed, you let go*. A key, a mouse button, a clipboard, a temporary file or a browser connection is always released, even if an error happens in the middle.

**How this file uses it.** The `try ... finally` blocks below make sure something is always put back or cleaned up - a pressed key or button, a clipboard, a temporary file, a debugging session - even when an error happens in the middle.

```python
# line 44
    try:
        user32.EmptyClipboard()
        user32.SetClipboardData(CF_UNICODETEXT, handle)
    finally:
        user32.CloseClipboard()
```

*Full explanation with example and common mistakes: [[06 - Concepts/try except finally|try except finally]].*

### 7. Input validation

**What it is.** *Check first, act second.* Before a function presses a key, moves the cursor, deletes a file or starts a program, it checks that every argument makes sense. A wrong command then stops with a clear error message instead of doing something half-way or something unwanted. The checks use `isinstance(...)` and `raise TypeError(...)` / `raise ValueError(...)`.

**How this file uses it.** Before anything is done, the file checks its arguments and raises a clear error for a wrong one. The errors it can raise by itself are listed below.

- line 29: `RuntimeError` - could not open the clipboard
- line 35: `TypeError` - text must be a string, got ...
- line 37: `ValueError` - text contains a null character

*Full explanation with example and common mistakes: [[06 - Concepts/Input validation|Input validation]].*

### 8. The standalone file and its demo guard

**What it is.** Every project file ends with `if __name__ == "__main__":` followed by a small demo. Python sets the special name `__name__` to `"__main__"` only when the file is **run directly** (`python click.py`). When another program loads the file, `__name__` is the module's name and the block is skipped. So one file can be both a **library** (other code calls its functions) and a **runnable demo**.

**How this file uses it.** The file ends with a demo that runs only when you start the file directly. Because the file imports no other project file, it works alone.

```python
# line 51
if __name__ == "__main__":
    set_clipboard("Hello नमस्ते")
    print("clipboard set")
```

*Full explanation with example and common mistakes: [[06 - Concepts/Standalone file and demo guard|Standalone file and demo guard]].*

<!-- concepts:end -->

## Windows API and libraries used
- **Windows functions called** (through Python's built-in `ctypes`): `CloseClipboard`, `EmptyClipboard`, `GetClipboardData`, `GlobalAlloc`, `GlobalLock`, `GlobalUnlock`, `OpenClipboard`, `SetClipboardData`
- No network call is made by the code in this file.

## Errors it handles
Non-text raises TypeError; a null character raises ValueError; a busy clipboard raises RuntimeError.

## How to call it
```python
pc.clipboard.set_clipboard('नमस्ते 😀')
```

Names in [[04 - pc_control/pc_control|pc_control.py]]:

| Direct call | Guarded call with logging | Function in this file |
|---|---|---|
| `pc.clipboard.set_clipboard(...)` | `pc.run("clipboard.set_clipboard", ...)` | `set_clipboard()` |

## Run this file alone
```powershell
cd clipboard
python set_clipboard.py
```
Most demos wait 3 seconds first, so you can click into a text box; the demo then uses the real mouse, keyboard or screen.

## Core code
```python
def set_clipboard(text):
    if not isinstance(text, str):
        raise TypeError("text must be a string, got %r" % type(text).__name__)
    if "\x00" in text:
        raise ValueError("text contains a null character")
    data = text.encode("utf-16-le") + b"\x00\x00"
    handle = kernel32.GlobalAlloc(0x0042, len(data))  # movable + zeroed memory
    ptr = kernel32.GlobalLock(handle)
    ctypes.memmove(ptr, data, len(data))
    kernel32.GlobalUnlock(handle)
    open_clipboard()
    try:
        user32.EmptyClipboard()
        user32.SetClipboardData(CF_UNICODETEXT, handle)
    finally:
        user32.CloseClipboard()
```

> [!example]- Full code of set_clipboard.py (53 lines)
> ```python
> """set_clipboard.py - put text on the clipboard.
>
> Standalone file. Run it with:  python set_clipboard.py
> Needs nothing except Python (Windows API through ctypes).
> """
> import ctypes
> import time
>
> user32 = ctypes.windll.user32
> kernel32 = ctypes.windll.kernel32
>
> kernel32.GlobalAlloc.restype = ctypes.c_void_p
> kernel32.GlobalAlloc.argtypes = [ctypes.c_uint, ctypes.c_size_t]
> kernel32.GlobalLock.restype = ctypes.c_void_p
> kernel32.GlobalLock.argtypes = [ctypes.c_void_p]
> kernel32.GlobalUnlock.argtypes = [ctypes.c_void_p]
> user32.OpenClipboard.argtypes = [ctypes.c_void_p]
> user32.GetClipboardData.restype = ctypes.c_void_p
> user32.GetClipboardData.argtypes = [ctypes.c_uint]
> user32.SetClipboardData.argtypes = [ctypes.c_uint, ctypes.c_void_p]
> CF_UNICODETEXT = 13
>
>
> def open_clipboard():
>     for _ in range(20):  # the clipboard can be busy for a moment
>         if user32.OpenClipboard(None):
>             return
>         time.sleep(0.05)
>     raise RuntimeError("could not open the clipboard")
>
>
> def set_clipboard(text):
>     """Put `text` on the clipboard (full Unicode, so Hindi and emoji work)."""
>     if not isinstance(text, str):
>         raise TypeError("text must be a string, got %r" % type(text).__name__)
>     if "\x00" in text:
>         raise ValueError("text contains a null character")
>     data = text.encode("utf-16-le") + b"\x00\x00"
>     handle = kernel32.GlobalAlloc(0x0042, len(data))  # movable + zeroed memory
>     ptr = kernel32.GlobalLock(handle)
>     ctypes.memmove(ptr, data, len(data))
>     kernel32.GlobalUnlock(handle)
>     open_clipboard()
>     try:
>         user32.EmptyClipboard()
>         user32.SetClipboardData(CF_UNICODETEXT, handle)
>     finally:
>         user32.CloseClipboard()
>
>
> if __name__ == "__main__":
>     set_clipboard("Hello नमस्ते")
>     print("clipboard set")
> ```

## Tests
Checked by [[tests/test_clipboard|test_clipboard.py]], [[tests/test_pc_control|test_pc_control.py]]. See [[02 - Overview/Tests overview]].

## Related
- [[keyboard/paste_text]] - writes and pastes
- [[clipboard/paste]] - pastes it
- Same folder: [[clipboard/get_clipboard]], [[clipboard/copy_selection]], [[clipboard/paste]]
- Folder overview: [[03 - Folder overviews/Folder - clipboard]] · Home: [[00 - MAIN INFO]]
