---
title: "copy_selection.py"
aliases:
  - "copy_selection.py"
  - "copy_selection"
type: "code-file"
project-folder: "clipboard"
path: "clipboard/copy_selection.py"
source: "C:\\Users\\samir\\OneDrive\\Desktop\\BBT\\Voice-Controlled PC Assistant\\clipboard\\copy_selection.py"
lines: 93
functions:
  - "open_clipboard"
  - "get_clipboard"
  - "set_clipboard"
  - "copy_selection"
windows-api:
  - "CloseClipboard"
  - "EmptyClipboard"
  - "GetClipboardData"
  - "GlobalAlloc"
  - "GlobalLock"
  - "GlobalUnlock"
  - "IsClipboardFormatAvailable"
  - "OpenClipboard"
  - "SetClipboardData"
  - "keybd_event"
libraries: []
tested-by:
  - "[[tests/test_clipboard]]"
  - "[[tests/test_pc_control]]"
concepts:
  - "[[06 - Concepts/Keyboard events]]"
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
# copy_selection.py

> Copies whatever is selected in the front window and returns it as text.

Part of [[03 - Folder overviews/Folder - clipboard|the clipboard folder]] · Project path `clipboard/copy_selection.py` · Python 3.11 · 93 lines · **standalone file**: it imports no other project file.

## What it does
Copies whatever is selected in the front window and returns it as text.

## Functions
| Function | Signature | Meaning |
|---|---|---|
| `copy_selection` | `copy_selection(restore=False, timeout=1.0)` | the selected text, or '' if nothing was selected. |

## How it works
Empties the clipboard first (so it is possible to tell when the copy really happened), sends Ctrl+C, then checks the clipboard every 50 ms until text appears or the timeout ends. restore=True puts your previous clipboard content back afterwards. This is how the assistant 'reads' text in programs that offer no other way.

<!-- concepts:start -->
## Concepts explained

> [!info] What this section is
> It explains, in plain language, every tool, library and Windows idea this file relies on. For each one you get **what it is**, then **exactly how this file uses it**, with the real lines of code. Longer versions with examples and common mistakes are in the concept notes (folder `06 - Concepts`).

**In this file:** [[06 - Concepts/Keyboard events|Keyboard events (keybd_event and virtual-key codes)]] · [[06 - Concepts/Windows clipboard|The Windows clipboard]] · [[06 - Concepts/Unicode and UTF-16|Unicode and UTF-16]] · [[06 - Concepts/Windows API|The Windows API (user32, kernel32, gdi32 ...)]] · [[06 - Concepts/ctypes|ctypes (calling Windows from Python)]] · [[06 - Concepts/time - pausing and polling|time: pausing and polling]] · [[06 - Concepts/try except finally|try / except / finally]] · [[06 - Concepts/Input validation|Input validation]] · [[06 - Concepts/Standalone file and demo guard|The standalone file and its demo guard]]

### 1. Keyboard events (keybd_event and virtual-key codes)

**What it is.** `keybd_event(vk, scan, flags, extra)` tells Windows that a keyboard key went down or up. The key is named by a **virtual-key code** - a number such as `0x0D` for Enter, `0x1B` for Esc or `0x74` for F5. Letters use the code of the capital letter (`A` is `0x41`), digits use their ASCII code. Windows delivers the event to the window that has the keyboard focus, so the target program sees a real key press.

**How this file uses it.** Sends Ctrl+C (Ctrl `0x11`, C `0x43`: down, down, up, up) to copy whatever is selected in the front window, then reads the clipboard.

**In the code:**

```python
# line 74
    user32.keybd_event(0x11, 0, 0, 0)       # ctrl down

# line 75
    user32.keybd_event(0x43, 0, 0, 0)       # c down

# line 76
    user32.keybd_event(0x43, 0, 0x0002, 0)  # c up

# line 77
    user32.keybd_event(0x11, 0, 0x0002, 0)  # ctrl up
```

*Full explanation with example and common mistakes: [[06 - Concepts/Keyboard events|Keyboard events]].*

### 2. The Windows clipboard

**What it is.** The clipboard is a place Windows keeps for copy and paste. Text is stored in the format **CF_UNICODETEXT** (number 13), which holds any language and emoji. To put text on it, a program must (1) open the clipboard, (2) empty it, (3) hand Windows a block of memory containing the text, (4) close it. To read, it opens the clipboard, locks the memory block Windows returns, reads the text and closes it again.

**How this file uses it.** Empties the clipboard first (`set_clipboard("")`) so it can tell when the copy really happened, sends Ctrl+C, then reads the clipboard every 0.05 s until text appears or `timeout` (1 s) is over. With `restore=True` it saves your old text first and puts it back at the end.

**In the code:**

```python
# line 14
kernel32.GlobalAlloc.restype = ctypes.c_void_p

# line 15
kernel32.GlobalAlloc.argtypes = [ctypes.c_uint, ctypes.c_size_t]

# line 19
user32.OpenClipboard.argtypes = [ctypes.c_void_p]

# line 20
user32.GetClipboardData.restype = ctypes.c_void_p

# line 21
user32.GetClipboardData.argtypes = [ctypes.c_uint]
```

*Full explanation with example and common mistakes: [[06 - Concepts/Windows clipboard|Windows clipboard]].*

### 3. Unicode and UTF-16

**What it is.** Python text is *Unicode*: every letter of every language has a number. Windows' own text functions expect **UTF-16**, where most letters take 2 bytes and rarer characters such as emoji take 4 (a *surrogate pair*). `text.encode("utf-16-le")` converts Python text to those bytes; Windows also wants a final two zero bytes (a *null terminator*) at the end.

**How this file uses it.** Its copy of `set_clipboard` encodes the text as `utf-16-le` plus the two-byte terminator; the text read back with `ctypes.wstring_at` is converted from UTF-16 back to Python text.

**In the code:**

```python
# line 58
    data = text.encode("utf-16-le") + b"\x00\x00"
```

*Full explanation with example and common mistakes: [[06 - Concepts/Unicode and UTF-16|Unicode and UTF-16]].*

### 4. The Windows API (user32, kernel32, gdi32 ...)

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
| `IsClipboardFormatAvailable` | user32 | True if the clipboard holds data in the given format. |
| `OpenClipboard` | user32 | Opens the clipboard for this program; fails while another program has it open. |
| `SetClipboardData` | user32 | Puts a block of memory on the clipboard in a given format (13 = Unicode text); Windows then owns the memory. |
| `keybd_event` | user32 | Sends a keyboard event: arguments are the virtual-key code, a scan code (0), flags (0x0001 extended key, 0x0002 key up) and extra info (0). |

*Full explanation with example and common mistakes: [[06 - Concepts/Windows API|Windows API]].*

### 5. ctypes (calling Windows from Python)

**What it is.** `ctypes` lets Python call functions that live in Windows' own system libraries (DLL files such as `user32.dll`) without installing anything. `ctypes.windll.user32` loads `user32.dll`; after that `user32.SetCursorPos(100, 200)` is an ordinary-looking Python call that moves the real cursor. This is how the mouse, keyboard, window, clipboard and screen files work.

**How this file uses it.** The file loads `kernel32`, `user32` with `ctypes.windll` and calls their functions like Python functions. It declares `argtypes` / `restype` for functions that take handles or pointers, so values are passed correctly.

**In the code:**

```python
# line 11
user32 = ctypes.windll.user32

# line 12
kernel32 = ctypes.windll.kernel32

# line 14
kernel32.GlobalAlloc.restype = ctypes.c_void_p

# line 15
kernel32.GlobalAlloc.argtypes = [ctypes.c_uint, ctypes.c_size_t]

# line 16
kernel32.GlobalLock.restype = ctypes.c_void_p
```

*Full explanation with example and common mistakes: [[06 - Concepts/ctypes|ctypes]].*

### 6. time: pausing and polling

**What it is.** `time.sleep(seconds)` pauses the program, and `time.time()` reads the clock. Together they make two patterns used all over this project: a **short pause** so another program has time to react (for example 0.05 s after moving the cursor), and **polling** - checking something again and again until it is true or a deadline passes (for example waiting for a window to open).

**How this file uses it.** Two time uses: `open_clipboard` waits 0.05 s between attempts to open a busy clipboard, and after sending Ctrl+C the code reads the clipboard every 0.05 s until text appears or `time.time()` passes the deadline (`timeout`, 1 s by default). The 3-second pause in the demo gives you time to select some text.

**In the code:**

```python
# line 30
        time.sleep(0.05)

# line 78
    end = time.time() + timeout

# line 80
    while time.time() < end:

# line 84
        time.sleep(0.05)

# line 92
    time.sleep(3)
```

*Full explanation with example and common mistakes: [[06 - Concepts/time - pausing and polling|time - pausing and polling]].*

### 7. try / except / finally

**What it is.** `try` runs code that might fail. `except` catches a failure, and `finally` is a block that runs **no matter what** - whether the code succeeded, failed or returned early. This project relies on `finally` for one important promise: *whatever you pressed, you let go*. A key, a mouse button, a clipboard, a temporary file or a browser connection is always released, even if an error happens in the middle.

**How this file uses it.** The `try ... finally` blocks below make sure something is always put back or cleaned up - a pressed key or button, a clipboard, a temporary file, a debugging session - even when an error happens in the middle.

```python
# line 37
    try:
        if not user32.IsClipboardFormatAvailable(CF_UNICODETEXT):
            return ""
        handle = user32.GetClipboardData(CF_UNICODETEXT)
        if not handle:
            return ""
        ptr = kernel32.GlobalLock(handle)
        try:
            return ctypes.wstring_at(ptr)
        finally:
            kernel32.GlobalUnlock(handle)
    ...

# line 44
        try:
            return ctypes.wstring_at(ptr)
        finally:
            kernel32.GlobalUnlock(handle)
```

*Full explanation with example and common mistakes: [[06 - Concepts/try except finally|try except finally]].*

### 8. Input validation

**What it is.** *Check first, act second.* Before a function presses a key, moves the cursor, deletes a file or starts a program, it checks that every argument makes sense. A wrong command then stops with a clear error message instead of doing something half-way or something unwanted. The checks use `isinstance(...)` and `raise TypeError(...)` / `raise ValueError(...)`.

**How this file uses it.** Before anything is done, the file checks its arguments and raises a clear error for a wrong one. The errors it can raise by itself are listed below.

- line 31: `RuntimeError` - could not open the clipboard
- line 55: `TypeError` - text must be a string, got ...
- line 57: `ValueError` - text contains a null character

*Full explanation with example and common mistakes: [[06 - Concepts/Input validation|Input validation]].*

### 9. The standalone file and its demo guard

**What it is.** Every project file ends with `if __name__ == "__main__":` followed by a small demo. Python sets the special name `__name__` to `"__main__"` only when the file is **run directly** (`python click.py`). When another program loads the file, `__name__` is the module's name and the block is skipped. So one file can be both a **library** (other code calls its functions) and a **runnable demo**.

**How this file uses it.** The file ends with a demo that runs only when you start the file directly. Because the file imports no other project file, it works alone.

```python
# line 90
if __name__ == "__main__":
    print("Select some text in any window within 3 seconds...")
    time.sleep(3)
    print(repr(copy_selection()))
```

*Full explanation with example and common mistakes: [[06 - Concepts/Standalone file and demo guard|Standalone file and demo guard]].*

<!-- concepts:end -->

## Windows API and libraries used
- **Windows functions called** (through Python's built-in `ctypes`): `CloseClipboard`, `EmptyClipboard`, `GetClipboardData`, `GlobalAlloc`, `GlobalLock`, `GlobalUnlock`, `IsClipboardFormatAvailable`, `OpenClipboard`, `SetClipboardData`, `keybd_event`
- No network call is made by the code in this file.

## Errors it handles
Nothing selected returns '' after the timeout (it does not raise).

## How to call it
```python
text = pc.clipboard.copy_selection(restore=True)
```

Names in [[04 - pc_control/pc_control|pc_control.py]]:

| Direct call | Guarded call with logging | Function in this file |
|---|---|---|
| `pc.clipboard.copy_selection(...)` | `pc.run("clipboard.copy_selection", ...)` | `copy_selection()` |

## Run this file alone
```powershell
cd clipboard
python copy_selection.py
```
Most demos wait 3 seconds first, so you can click into a text box; the demo then uses the real mouse, keyboard or screen.

## Core code
```python
def copy_selection(restore=False, timeout=1.0):
    old = get_clipboard() if restore else None
    set_clipboard("")  # so we can tell when the copy has really happened
    user32.keybd_event(0x11, 0, 0, 0)       # ctrl down
    user32.keybd_event(0x43, 0, 0, 0)       # c down
    user32.keybd_event(0x43, 0, 0x0002, 0)  # c up
    user32.keybd_event(0x11, 0, 0x0002, 0)  # ctrl up
    end = time.time() + timeout
    text = ""
    while time.time() < end:
        text = get_clipboard()
        if text:
            break
        time.sleep(0.05)
    if restore:
        set_clipboard(old)
    return text
```

> [!example]- Full code of copy_selection.py (93 lines)
> ```python
> """copy_selection.py - copy whatever is selected in the front window and return it as text.
>
> Standalone file. Run it with:  python copy_selection.py
> It sends Ctrl+C, then reads the clipboard.
> copy_selection()               -> the selected text ('' if nothing was selected)
> copy_selection(restore=True)   -> put your old clipboard content back afterwards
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
> def get_clipboard():
>     """Return the text on the clipboard ('' if it holds no text)."""
>     open_clipboard()
>     try:
>         if not user32.IsClipboardFormatAvailable(CF_UNICODETEXT):
>             return ""
>         handle = user32.GetClipboardData(CF_UNICODETEXT)
>         if not handle:
>             return ""
>         ptr = kernel32.GlobalLock(handle)
>         try:
>             return ctypes.wstring_at(ptr)
>         finally:
>             kernel32.GlobalUnlock(handle)
>     finally:
>         user32.CloseClipboard()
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
> def copy_selection(restore=False, timeout=1.0):
>     old = get_clipboard() if restore else None
>     set_clipboard("")  # so we can tell when the copy has really happened
>     user32.keybd_event(0x11, 0, 0, 0)       # ctrl down
>     user32.keybd_event(0x43, 0, 0, 0)       # c down
>     user32.keybd_event(0x43, 0, 0x0002, 0)  # c up
>     user32.keybd_event(0x11, 0, 0x0002, 0)  # ctrl up
>     end = time.time() + timeout
>     text = ""
>     while time.time() < end:
>         text = get_clipboard()
>         if text:
>             break
>         time.sleep(0.05)
>     if restore:
>         set_clipboard(old)
>     return text
>
>
> if __name__ == "__main__":
>     print("Select some text in any window within 3 seconds...")
>     time.sleep(3)
>     print(repr(copy_selection()))
> ```

## Tests
Checked by [[tests/test_clipboard|test_clipboard.py]], [[tests/test_pc_control|test_pc_control.py]]. See [[02 - Overview/Tests overview]].

## Related
- [[clipboard/get_clipboard]] - reads the result
- [[keyboard/hotkey]] - sends Ctrl+C the same way
- Same folder: [[clipboard/get_clipboard]], [[clipboard/set_clipboard]], [[clipboard/paste]]
- Folder overview: [[03 - Folder overviews/Folder - clipboard]] · Home: [[00 - MAIN INFO]]
