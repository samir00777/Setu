---
title: "type_text.py"
aliases:
  - "type_text.py"
  - "type_text"
type: "code-file"
project-folder: "keyboard"
path: "keyboard/type_text.py"
source: "C:\\Users\\samir\\OneDrive\\Desktop\\BBT\\Voice-Controlled PC Assistant\\keyboard\\type_text.py"
lines: 106
functions:
  - "needs_paste"
  - "paste_char"
  - "type_char"
  - "type_text"
windows-api:
  - "CloseClipboard"
  - "EmptyClipboard"
  - "GlobalAlloc"
  - "GlobalLock"
  - "GlobalUnlock"
  - "OpenClipboard"
  - "SetClipboardData"
  - "VkKeyScanW"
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
# type_text.py

> Types text into the focused window key by key, like a person.

Part of [[03 - Folder overviews/Folder - keyboard|the keyboard folder]] · Project path `keyboard/type_text.py` · Python 3.11 · 106 lines · **standalone file**: it imports no other project file.

## What it does
Types text into the focused window key by key, like a person.

## Functions
| Function | Signature | Meaning |
|---|---|---|
| `type_text` | `type_text(text, delay=0.02)` | the public function. |
| `needs_paste` | `needs_paste(ch)` | True for characters that have no key (Hindi, emoji, accents). |
| `paste_char` | `paste_char(chars)` | puts the characters on the clipboard and presses Ctrl+V. |
| `type_char` | `type_char(ch)` | presses one key, with Shift if needed. |

## How it works
For each character, VkKeyScanW tells which key and whether Shift is needed. Normal characters are sent as real key presses with `delay` seconds between them. A run of consecutive characters that have no key is collected and pasted in ONE go: pasting them one by one raced against the clipboard and produced the last character repeated, which a test found and this design fixed. New lines become Enter, tabs become Tab, Windows line endings are normalised. Side effect: pasting replaces the clipboard content.

<!-- concepts:start -->
## Concepts explained

> [!info] What this section is
> It explains, in plain language, every tool, library and Windows idea this file relies on. For each one you get **what it is**, then **exactly how this file uses it**, with the real lines of code. Longer versions with examples and common mistakes are in the concept notes (folder `06 - Concepts`).

**In this file:** [[06 - Concepts/Keyboard events|Keyboard events (keybd_event and virtual-key codes)]] · [[06 - Concepts/Windows clipboard|The Windows clipboard]] · [[06 - Concepts/Unicode and UTF-16|Unicode and UTF-16]] · [[06 - Concepts/Windows API|The Windows API (user32, kernel32, gdi32 ...)]] · [[06 - Concepts/ctypes|ctypes (calling Windows from Python)]] · [[06 - Concepts/time - pausing and polling|time: pausing and polling]] · [[06 - Concepts/Input validation|Input validation]] · [[06 - Concepts/Standalone file and demo guard|The standalone file and its demo guard]]

### 1. Keyboard events (keybd_event and virtual-key codes)

**What it is.** `keybd_event(vk, scan, flags, extra)` tells Windows that a keyboard key went down or up. The key is named by a **virtual-key code** - a number such as `0x0D` for Enter, `0x1B` for Esc or `0x74` for F5. Letters use the code of the capital letter (`A` is `0x41`), digits use their ASCII code. Windows delivers the event to the window that has the keyboard focus, so the target program sees a real key press.

**How this file uses it.** `VkKeyScanW(ord(ch))` tells which key and Shift state produce each character. The code presses Shift (`0x10`) when the answer says so, then the key, then releases Shift. A new line becomes Enter (`0x0D`) and a tab becomes Tab (`0x09`). A character with no key (`-1`) or one that needs AltGr (Ctrl+Alt) is collected and pasted instead (see the clipboard concept).

**In the code:**

```python
# line 13
user32.VkKeyScanW.restype = ctypes.c_short

# line 31
    result = user32.VkKeyScanW(ord(ch))

# line 52
    user32.keybd_event(0x11, 0, 0, 0)

# line 53
    user32.keybd_event(0x56, 0, 0, 0)

# line 54
    user32.keybd_event(0x56, 0, KEYUP, 0)
```

*Full explanation with example and common mistakes: [[06 - Concepts/Keyboard events|Keyboard events]].*

### 2. The Windows clipboard

**What it is.** The clipboard is a place Windows keeps for copy and paste. Text is stored in the format **CF_UNICODETEXT** (number 13), which holds any language and emoji. To put text on it, a program must (1) open the clipboard, (2) empty it, (3) hand Windows a block of memory containing the text, (4) close it. To read, it opens the clipboard, locks the memory block Windows returns, reads the text and closes it again.

**How this file uses it.** For characters that no key produces (Hindi, emoji, accents that need AltGr), `paste_char(chars)` puts the text on the clipboard and presses Ctrl+V. A whole *run* of such characters is pasted in one go, because pasting them one by one raced against the clipboard and typed the last character repeatedly - a bug that a test found. After each paste it waits 0.25 s so the program can read the clipboard before it changes again.

**In the code:**

```python
# line 15
kernel32.GlobalAlloc.restype = ctypes.c_void_p

# line 16
kernel32.GlobalAlloc.argtypes = [ctypes.c_uint, ctypes.c_size_t]

# line 20
user32.OpenClipboard.argtypes = [ctypes.c_void_p]

# line 21
user32.SetClipboardData.argtypes = [ctypes.c_uint, ctypes.c_void_p]

# line 38
    handle = kernel32.GlobalAlloc(0x0042, len(data))
```

*Full explanation with example and common mistakes: [[06 - Concepts/Windows clipboard|Windows clipboard]].*

### 3. Unicode and UTF-16

**What it is.** Python text is *Unicode*: every letter of every language has a number. Windows' own text functions expect **UTF-16**, where most letters take 2 bytes and rarer characters such as emoji take 4 (a *surrogate pair*). `text.encode("utf-16-le")` converts Python text to those bytes; Windows also wants a final two zero bytes (a *null terminator*) at the end.

**How this file uses it.** Before typing anything, `text.encode("utf-16-le")` is tried once: a broken emoji half (a lone surrogate) cannot be encoded, and the resulting `UnicodeEncodeError` is turned into a clear `ValueError`, so nothing is typed. The pasted runs use the same UTF-16 encoding.

**In the code:**

```python
# line 37
    data = chars.encode("utf-16-le") + b"\x00\x00"

# line 86
        text.encode("utf-16-le")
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
| `VkKeyScanW` | user32 | Finds which key (and Shift state) types a given character on the current keyboard layout; returns -1 when no key does. |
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

# line 13
user32.VkKeyScanW.restype = ctypes.c_short

# line 15
kernel32.GlobalAlloc.restype = ctypes.c_void_p

# line 16
kernel32.GlobalAlloc.argtypes = [ctypes.c_uint, ctypes.c_size_t]
```

*Full explanation with example and common mistakes: [[06 - Concepts/ctypes|ctypes]].*

### 6. time: pausing and polling

**What it is.** `time.sleep(seconds)` pauses the program, and `time.time()` reads the clock. Together they make two patterns used all over this project: a **short pause** so another program has time to react (for example 0.05 s after moving the cursor), and **polling** - checking something again and again until it is true or a deadline passes (for example waiting for a window to open).

**How this file uses it.** `time.sleep(delay)` (0.02 s by default) after each typed character, which is the typing speed. Around a paste there are two 0.05 s waits (between attempts to open the clipboard and before Ctrl+V) and a 0.25 s wait afterwards, so the program can read the clipboard before it changes again.

**In the code:**

```python
# line 45
        time.sleep(0.05)

# line 51
    time.sleep(0.05)

# line 56
    time.sleep(0.25)  # give the program time to read the clipboard before it changes again

# line 98
        time.sleep(delay)

# line 104
    time.sleep(3)  # click into a text box now
```

*Full explanation with example and common mistakes: [[06 - Concepts/time - pausing and polling|time - pausing and polling]].*

### 7. Input validation

**What it is.** *Check first, act second.* Before a function presses a key, moves the cursor, deletes a file or starts a program, it checks that every argument makes sense. A wrong command then stops with a clear error message instead of doing something half-way or something unwanted. The checks use `isinstance(...)` and `raise TypeError(...)` / `raise ValueError(...)`.

**How this file uses it.** Before anything is done, the file checks its arguments and raises a clear error for a wrong one. The errors it can raise by itself are listed below.

- line 47: `RuntimeError` - could not open the clipboard
- line 81: `TypeError` - text must be a string, got ...
- line 84: `ValueError` - text contains control characters that cannot be typed
- line 88: `ValueError` - text contains invalid characters (broken emoji or surrogate pairs)

*Full explanation with example and common mistakes: [[06 - Concepts/Input validation|Input validation]].*

### 8. The standalone file and its demo guard

**What it is.** Every project file ends with `if __name__ == "__main__":` followed by a small demo. Python sets the special name `__name__` to `"__main__"` only when the file is **run directly** (`python click.py`). When another program loads the file, `__name__` is the module's name and the block is skipped. So one file can be both a **library** (other code calls its functions) and a **runnable demo**.

**How this file uses it.** The file ends with a demo that runs only when you start the file directly. Because the file imports no other project file, it works alone.

```python
# line 103
if __name__ == "__main__":
    time.sleep(3)  # click into a text box now
    type_text("Hello, World! 123")
    print("typed")
```

*Full explanation with example and common mistakes: [[06 - Concepts/Standalone file and demo guard|Standalone file and demo guard]].*

<!-- concepts:end -->

## Windows API and libraries used
- **Windows functions called** (through Python's built-in `ctypes`): `CloseClipboard`, `EmptyClipboard`, `GlobalAlloc`, `GlobalLock`, `GlobalUnlock`, `OpenClipboard`, `SetClipboardData`, `VkKeyScanW`, `keybd_event`
- No network call is made by the code in this file.

## Errors it handles
Non-text raises TypeError. Control characters (such as a null or escape) and broken emoji halves (lone surrogates) raise ValueError before anything is typed.

## How to call it
```python
pc.keyboard.type_text('Hello, World! 123')
pc.keyboard.type_text('abc नमस्ते def')   # Hindi is pasted as one piece
```

Names in [[04 - pc_control/pc_control|pc_control.py]]:

| Direct call | Guarded call with logging | Function in this file |
|---|---|---|
| `pc.keyboard.type_text(...)` | `pc.run("keyboard.type_text", ...)` | `type_text()` |

> [!note] `type_text` is a **medium** action: it asks for confirmation only when safe mode is `strict`.

## Run this file alone
```powershell
cd keyboard
python type_text.py
```
Most demos wait 3 seconds first, so you can click into a text box; the demo then uses the real mouse, keyboard or screen.

## Core code
```python
def needs_paste(ch):
    if ch in "\n\t":
        return False
    result = user32.VkKeyScanW(ord(ch))
    return result == -1 or bool((result >> 8) & 0x06)  # no key, or it needs Ctrl/Alt (AltGr)

def type_text(text, delay=0.02):
    if not isinstance(text, str):
        raise TypeError("text must be a string, got %r" % type(text).__name__)
    text = text.replace("\r\n", "\n").replace("\r", "\n")
    if any(ord(c) < 32 and c not in "\n\t" for c in text):
        raise ValueError("text contains control characters that cannot be typed")
    try:
        text.encode("utf-16-le")
    except UnicodeEncodeError:
        raise ValueError("text contains invalid characters (broken emoji or surrogate pairs)")
    pending = ""  # consecutive characters without a key are pasted together in ONE go
    for ch in text:
        if needs_paste(ch):
            pending += ch
            continue
        if pending:
            paste_char(pending)
            pending = ""
        type_char(ch)
        time.sleep(delay)
    if pending:
        paste_char(pending)
```

> [!example]- Full code of type_text.py (106 lines)
> ```python
> """type_text.py - type text key by key, like a person typing.
>
> Standalone file: needs nothing except Python. Run it with:  python type_text.py
> Letters, digits and symbols on your keyboard are typed as real key presses.
> Characters that are not on the keyboard (Hindi, emoji) are pasted instead - a whole
> run of them in one paste, so they cannot get mixed up.
> """
> import ctypes
> import time
>
> user32 = ctypes.windll.user32
> kernel32 = ctypes.windll.kernel32
> user32.VkKeyScanW.restype = ctypes.c_short
>
> kernel32.GlobalAlloc.restype = ctypes.c_void_p
> kernel32.GlobalAlloc.argtypes = [ctypes.c_uint, ctypes.c_size_t]
> kernel32.GlobalLock.restype = ctypes.c_void_p
> kernel32.GlobalLock.argtypes = [ctypes.c_void_p]
> kernel32.GlobalUnlock.argtypes = [ctypes.c_void_p]
> user32.OpenClipboard.argtypes = [ctypes.c_void_p]
> user32.SetClipboardData.argtypes = [ctypes.c_uint, ctypes.c_void_p]
>
> KEYUP = 0x0002
> SHIFT = 0x10
>
>
> def needs_paste(ch):
>     """True for characters that have no key on this keyboard (Hindi, emoji, accents...)."""
>     if ch in "\n\t":
>         return False
>     result = user32.VkKeyScanW(ord(ch))
>     return result == -1 or bool((result >> 8) & 0x06)  # no key, or it needs Ctrl/Alt (AltGr)
>
>
> def paste_char(chars):
>     """Fallback for characters that have no key: copy them to the clipboard, press Ctrl+V."""
>     data = chars.encode("utf-16-le") + b"\x00\x00"
>     handle = kernel32.GlobalAlloc(0x0042, len(data))
>     ptr = kernel32.GlobalLock(handle)
>     ctypes.memmove(ptr, data, len(data))
>     kernel32.GlobalUnlock(handle)
>     for _ in range(20):
>         if user32.OpenClipboard(None):
>             break
>         time.sleep(0.05)
>     else:
>         raise RuntimeError("could not open the clipboard")
>     user32.EmptyClipboard()
>     user32.SetClipboardData(13, handle)
>     user32.CloseClipboard()
>     time.sleep(0.05)
>     user32.keybd_event(0x11, 0, 0, 0)
>     user32.keybd_event(0x56, 0, 0, 0)
>     user32.keybd_event(0x56, 0, KEYUP, 0)
>     user32.keybd_event(0x11, 0, KEYUP, 0)
>     time.sleep(0.25)  # give the program time to read the clipboard before it changes again
>
>
> def type_char(ch):
>     if ch == "\n":
>         user32.keybd_event(0x0D, 0, 0, 0)
>         user32.keybd_event(0x0D, 0, KEYUP, 0)
>         return
>     if ch == "\t":
>         user32.keybd_event(0x09, 0, 0, 0)
>         user32.keybd_event(0x09, 0, KEYUP, 0)
>         return
>     result = user32.VkKeyScanW(ord(ch))
>     vk, state = result & 0xFF, (result >> 8) & 0xFF
>     if state & 0x01:
>         user32.keybd_event(SHIFT, 0, 0, 0)
>     user32.keybd_event(vk, 0, 0, 0)
>     user32.keybd_event(vk, 0, KEYUP, 0)
>     if state & 0x01:
>         user32.keybd_event(SHIFT, 0, KEYUP, 0)
>
>
> def type_text(text, delay=0.02):
>     """Type `text` into the focused window. `delay` = seconds between keys."""
>     if not isinstance(text, str):
>         raise TypeError("text must be a string, got %r" % type(text).__name__)
>     text = text.replace("\r\n", "\n").replace("\r", "\n")
>     if any(ord(c) < 32 and c not in "\n\t" for c in text):
>         raise ValueError("text contains control characters that cannot be typed")
>     try:
>         text.encode("utf-16-le")
>     except UnicodeEncodeError:
>         raise ValueError("text contains invalid characters (broken emoji or surrogate pairs)")
>     pending = ""  # consecutive characters without a key are pasted together in ONE go
>     for ch in text:
>         if needs_paste(ch):
>             pending += ch
>             continue
>         if pending:
>             paste_char(pending)
>             pending = ""
>         type_char(ch)
>         time.sleep(delay)
>     if pending:
>         paste_char(pending)
>
>
> if __name__ == "__main__":
>     time.sleep(3)  # click into a text box now
>     type_text("Hello, World! 123")
>     print("typed")
> ```

## Tests
Checked by [[tests/test_keyboard|test_keyboard.py]], [[tests/test_pc_control|test_pc_control.py]]. See [[02 - Overview/Tests overview]].

## Related
- [[keyboard/paste_text]] - instant paste for long or non-English text
- [[clipboard/set_clipboard]] - the clipboard writer used for pasting
- [[ui_control/set_text]] - fill a box by name without typing
- Same folder: [[keyboard/paste_text]], [[keyboard/press_key]], [[keyboard/hotkey]], [[keyboard/hold_key]], [[keyboard/release_key]], [[keyboard/media_keys]]
- Folder overview: [[03 - Folder overviews/Folder - keyboard]] · Home: [[00 - MAIN INFO]]
