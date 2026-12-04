---
title: "paste_text.py"
aliases:
  - "paste_text.py"
  - "paste_text"
type: "code-file"
project-folder: "keyboard"
path: "keyboard/paste_text.py"
source: "C:\\Users\\samir\\OneDrive\\Desktop\\BBT\\Voice-Controlled PC Assistant\\keyboard\\paste_text.py"
lines: 58
functions:
  - "set_clipboard"
  - "paste_text"
windows-api:
  - "CloseClipboard"
  - "EmptyClipboard"
  - "GlobalAlloc"
  - "GlobalLock"
  - "GlobalUnlock"
  - "OpenClipboard"
  - "SetClipboardData"
  - "keybd_event"
libraries: []
tested-by:
  - "[[tests/test_keyboard]]"
  - "[[tests/test_pc_control]]"
concepts:
  - "[[06 - Concepts/Keyboard events]]"
  - "[[06 - Concepts/Windows clipboard]]"
  - "[[06 - Concepts/Unicode and UTF-16]]"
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
# paste_text.py

> Puts text on the clipboard and pastes it with Ctrl+V - instant, and works for any language or emoji.

Part of [[03 - Folder overviews/Folder - keyboard|the keyboard folder]] · Project path `keyboard/paste_text.py` · Python 3.11 · 58 lines · **standalone file**: it imports no other project file.

## What it does
Puts text on the clipboard and pastes it with Ctrl+V - instant, and works for any language or emoji.

## Functions
| Function | Signature | Meaning |
|---|---|---|
| `paste_text` | `paste_text(text)` | copy to clipboard, press Ctrl+V. |
| `set_clipboard` | `set_clipboard(text)` | local copy of the clipboard writer. |

## How it works
Windows clipboard text is Unicode (format CF_UNICODETEXT = 13). The text is encoded as UTF-16, copied into movable global memory (GlobalAlloc), handed to the clipboard (SetClipboardData), and then Ctrl+V is sent. The clipboard can be busy for a moment because another program uses it, so opening it is retried 20 times at 0.05 s intervals. It replaces whatever was on your clipboard.

<!-- concepts:start -->
## Concepts explained

> [!info] What this section is
> It explains, in plain language, every tool, library and Windows idea this file relies on. For each one you get **what it is**, then **exactly how this file uses it**, with the real lines of code. Longer versions with examples and common mistakes are in the concept notes (folder `06 - Concepts`).

**In this file:** [[06 - Concepts/Keyboard events|Keyboard events (keybd_event and virtual-key codes)]] · [[06 - Concepts/Windows clipboard|The Windows clipboard]] · [[06 - Concepts/Unicode and UTF-16|Unicode and UTF-16]] · [[06 - Concepts/Windows API|The Windows API (user32, kernel32, gdi32 ...)]] · [[06 - Concepts/ctypes|ctypes (calling Windows from Python)]] · [[06 - Concepts/time - pausing and polling|time: pausing and polling]] · [[06 - Concepts/Input validation|Input validation]] · [[06 - Concepts/Standalone file and demo guard|The standalone file and its demo guard]]

### 1. Keyboard events (keybd_event and virtual-key codes)

**What it is.** `keybd_event(vk, scan, flags, extra)` tells Windows that a keyboard key went down or up. The key is named by a **virtual-key code** - a number such as `0x0D` for Enter, `0x1B` for Esc or `0x74` for F5. Letters use the code of the capital letter (`A` is `0x41`), digits use their ASCII code. Windows delivers the event to the window that has the keyboard focus, so the target program sees a real key press.

**How this file uses it.** After the text is on the clipboard, Ctrl+V is sent: Ctrl down (`0x11`), V down (`0x56`), V up, Ctrl up. The program that has the focus pastes the text.

**In the code:**

```python
# line 48
    user32.keybd_event(0x11, 0, 0, 0)       # ctrl down

# line 49
    user32.keybd_event(0x56, 0, 0, 0)       # v down

# line 50
    user32.keybd_event(0x56, 0, 0x0002, 0)  # v up

# line 51
    user32.keybd_event(0x11, 0, 0x0002, 0)  # ctrl up
```

*Full explanation with example and common mistakes: [[06 - Concepts/Keyboard events|Keyboard events]].*

### 2. The Windows clipboard

**What it is.** The clipboard is a place Windows keeps for copy and paste. Text is stored in the format **CF_UNICODETEXT** (number 13), which holds any language and emoji. To put text on it, a program must (1) open the clipboard, (2) empty it, (3) hand Windows a block of memory containing the text, (4) close it. To read, it opens the clipboard, locks the memory block Windows returns, reads the text and closes it again.

**How this file uses it.** Contains its own copy of the clipboard writer: UTF-16 encode, `GlobalAlloc`, `memmove`, `OpenClipboard` (20 retries), `EmptyClipboard`, `SetClipboardData(13, ...)`, `CloseClipboard`; then Ctrl+V pastes it. It replaces whatever was on the clipboard.

**In the code:**

```python
# line 13
kernel32.GlobalAlloc.restype = ctypes.c_void_p

# line 14
kernel32.GlobalAlloc.argtypes = [ctypes.c_uint, ctypes.c_size_t]

# line 18
user32.OpenClipboard.argtypes = [ctypes.c_void_p]

# line 19
user32.SetClipboardData.argtypes = [ctypes.c_uint, ctypes.c_void_p]

# line 29
    handle = kernel32.GlobalAlloc(0x0042, len(data))  # movable + zeroed memory
```

*Full explanation with example and common mistakes: [[06 - Concepts/Windows clipboard|Windows clipboard]].*

### 3. Unicode and UTF-16

**What it is.** Python text is *Unicode*: every letter of every language has a number. Windows' own text functions expect **UTF-16**, where most letters take 2 bytes and rarer characters such as emoji take 4 (a *surrogate pair*). `text.encode("utf-16-le")` converts Python text to those bytes; Windows also wants a final two zero bytes (a *null terminator*) at the end.

**How this file uses it.** `text.encode("utf-16-le") + b"\x00\x00"` converts the text to what the clipboard needs. A null character is refused (`ValueError`).

**In the code:**

```python
# line 28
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
| `GlobalAlloc` | kernel32 | Reserves a block of memory; 0x0042 means movable and zero-filled. |
| `GlobalLock` | kernel32 | Locks a memory block and returns its address so it can be read or written. |
| `GlobalUnlock` | kernel32 | Unlocks the memory block again. |
| `OpenClipboard` | user32 | Opens the clipboard for this program; fails while another program has it open. |
| `SetClipboardData` | user32 | Puts a block of memory on the clipboard in a given format (13 = Unicode text); Windows then owns the memory. |
| `keybd_event` | user32 | Sends a keyboard event: arguments are the virtual-key code, a scan code (0), flags (0x0001 extended key, 0x0002 key up) and extra info (0). |

*Full explanation with example and common mistakes: [[06 - Concepts/Windows API|Windows API]].*

### 5. ctypes (calling Windows from Python)

**What it is.** `ctypes` lets Python call functions that live in Windows' own system libraries (DLL files such as `user32.dll`) without installing anything. `ctypes.windll.user32` loads `user32.dll`; after that `user32.SetCursorPos(100, 200)` is an ordinary-looking Python call that moves the real cursor. This is how the mouse, keyboard, window, clipboard and screen files work.

**How this file uses it.** The file loads `kernel32`, `user32` with `ctypes.windll` and calls their functions like Python functions. It declares `argtypes` / `restype` for functions that take handles or pointers, so values are passed correctly.

**In the code:**

```python
# line 10
user32 = ctypes.windll.user32

# line 11
kernel32 = ctypes.windll.kernel32

# line 13
kernel32.GlobalAlloc.restype = ctypes.c_void_p

# line 14
kernel32.GlobalAlloc.argtypes = [ctypes.c_uint, ctypes.c_size_t]

# line 15
kernel32.GlobalLock.restype = ctypes.c_void_p
```

*Full explanation with example and common mistakes: [[06 - Concepts/ctypes|ctypes]].*

### 6. time: pausing and polling

**What it is.** `time.sleep(seconds)` pauses the program, and `time.time()` reads the clock. Together they make two patterns used all over this project: a **short pause** so another program has time to react (for example 0.05 s after moving the cursor), and **polling** - checking something again and again until it is true or a deadline passes (for example waiting for a window to open).

**How this file uses it.** Three short waits around the clipboard: 0.05 s between attempts to open a busy clipboard (up to 20 attempts), 0.05 s after the text is on the clipboard before Ctrl+V is sent, and 0.1 s after the paste so the program can take the text.

**In the code:**

```python
# line 36
        time.sleep(0.05)

# line 47
    time.sleep(0.05)

# line 52
    time.sleep(0.1)

# line 56
    time.sleep(3)  # click into a text box now
```

*Full explanation with example and common mistakes: [[06 - Concepts/time - pausing and polling|time - pausing and polling]].*

### 7. Input validation

**What it is.** *Check first, act second.* Before a function presses a key, moves the cursor, deletes a file or starts a program, it checks that every argument makes sense. A wrong command then stops with a clear error message instead of doing something half-way or something unwanted. The checks use `isinstance(...)` and `raise TypeError(...)` / `raise ValueError(...)`.

**How this file uses it.** Before anything is done, the file checks its arguments and raises a clear error for a wrong one. The errors it can raise by itself are listed below.

- line 25: `TypeError` - text must be a string, got ...
- line 27: `ValueError` - text contains a null character
- line 38: `RuntimeError` - could not open the clipboard

*Full explanation with example and common mistakes: [[06 - Concepts/Input validation|Input validation]].*

### 8. The standalone file and its demo guard

**What it is.** Every project file ends with `if __name__ == "__main__":` followed by a small demo. Python sets the special name `__name__` to `"__main__"` only when the file is **run directly** (`python click.py`). When another program loads the file, `__name__` is the module's name and the block is skipped. So one file can be both a **library** (other code calls its functions) and a **runnable demo**.

**How this file uses it.** The file ends with a demo that runs only when you start the file directly. Because the file imports no other project file, it works alone.

```python
# line 55
if __name__ == "__main__":
    time.sleep(3)  # click into a text box now
    paste_text("Hello नमस्ते")
    print("pasted")
```

*Full explanation with example and common mistakes: [[06 - Concepts/Standalone file and demo guard|Standalone file and demo guard]].*

<!-- concepts:end -->

## Windows API and libraries used
- **Windows functions called** (through Python's built-in `ctypes`): `CloseClipboard`, `EmptyClipboard`, `GlobalAlloc`, `GlobalLock`, `GlobalUnlock`, `OpenClipboard`, `SetClipboardData`, `keybd_event`
- No network call is made by the code in this file.

## Errors it handles
Non-text raises TypeError, a null character raises ValueError, a clipboard that stays busy raises RuntimeError('could not open the clipboard'). The checks run before the clipboard is touched.

## How to call it
```python
pc.keyboard.paste_text('नमस्ते 😀')
pc.keyboard.paste_text('x' * 10000)
```

Names in [[04 - pc_control/pc_control|pc_control.py]]:

| Direct call | Guarded call with logging | Function in this file |
|---|---|---|
| `pc.keyboard.paste_text(...)` | `pc.run("keyboard.paste_text", ...)` | `paste_text()` |

> [!note] `paste_text` is a **medium** action: it asks for confirmation only when safe mode is `strict`.

## Run this file alone
```powershell
cd keyboard
python paste_text.py
```
Most demos wait 3 seconds first, so you can click into a text box; the demo then uses the real mouse, keyboard or screen.

## Core code
```python
def paste_text(text):
    set_clipboard(text)
    time.sleep(0.05)
    user32.keybd_event(0x11, 0, 0, 0)       # ctrl down
    user32.keybd_event(0x56, 0, 0, 0)       # v down
    user32.keybd_event(0x56, 0, 0x0002, 0)  # v up
    user32.keybd_event(0x11, 0, 0x0002, 0)  # ctrl up
    time.sleep(0.1)
```

> [!example]- Full code of paste_text.py (58 lines)
> ```python
> """paste_text.py - put text on the clipboard and paste it with Ctrl+V.
>
> Standalone file: needs nothing except Python. Run it with:  python paste_text.py
> Use this for Hindi, emoji and any special characters, or for long text (instant).
> Note: it replaces whatever was on your clipboard.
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
> user32.SetClipboardData.argtypes = [ctypes.c_uint, ctypes.c_void_p]
>
>
> def set_clipboard(text):
>     """Copy text to the Windows clipboard (full Unicode)."""
>     if not isinstance(text, str):
>         raise TypeError("text must be a string, got %r" % type(text).__name__)
>     if "\x00" in text:
>         raise ValueError("text contains a null character")
>     data = text.encode("utf-16-le") + b"\x00\x00"
>     handle = kernel32.GlobalAlloc(0x0042, len(data))  # movable + zeroed memory
>     ptr = kernel32.GlobalLock(handle)
>     ctypes.memmove(ptr, data, len(data))
>     kernel32.GlobalUnlock(handle)
>     for _ in range(20):  # the clipboard can be busy for a moment
>         if user32.OpenClipboard(None):
>             break
>         time.sleep(0.05)
>     else:
>         raise RuntimeError("could not open the clipboard")
>     user32.EmptyClipboard()
>     user32.SetClipboardData(13, handle)  # 13 = CF_UNICODETEXT
>     user32.CloseClipboard()
>
>
> def paste_text(text):
>     """Paste `text` into the focused window."""
>     set_clipboard(text)
>     time.sleep(0.05)
>     user32.keybd_event(0x11, 0, 0, 0)       # ctrl down
>     user32.keybd_event(0x56, 0, 0, 0)       # v down
>     user32.keybd_event(0x56, 0, 0x0002, 0)  # v up
>     user32.keybd_event(0x11, 0, 0x0002, 0)  # ctrl up
>     time.sleep(0.1)
>
>
> if __name__ == "__main__":
>     time.sleep(3)  # click into a text box now
>     paste_text("Hello नमस्ते")
>     print("pasted")
> ```

## Tests
Checked by [[tests/test_keyboard|test_keyboard.py]], [[tests/test_pc_control|test_pc_control.py]]. See [[02 - Overview/Tests overview]].

## Related
- [[keyboard/type_text]] - typing key by key
- [[clipboard/paste]] - Ctrl+V only
- Same folder: [[keyboard/type_text]], [[keyboard/press_key]], [[keyboard/hotkey]], [[keyboard/hold_key]], [[keyboard/release_key]], [[keyboard/media_keys]]
- Folder overview: [[03 - Folder overviews/Folder - keyboard]] · Home: [[00 - MAIN INFO]]
