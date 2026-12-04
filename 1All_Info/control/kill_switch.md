---
title: "kill_switch.py"
aliases:
  - "kill_switch.py"
  - "kill_switch"
type: "code-file"
project-folder: "control"
path: "control/kill_switch.py"
source: "C:\\Users\\samir\\OneDrive\\Desktop\\BBT\\Voice-Controlled PC Assistant\\control\\kill_switch.py"
lines: 85
functions:
  - "is_stopped"
  - "release_everything"
  - "start_kill_switch"
windows-api:
  - "GetMessageW"
  - "RegisterHotKey"
  - "keybd_event"
  - "mouse_event"
libraries: []
tested-by:
  - "[[tests/test_control]]"
  - "[[tests/test_pc_control]]"
concepts:
  - "[[06 - Concepts/Mouse events]]"
  - "[[06 - Concepts/Keyboard events]]"
  - "[[06 - Concepts/Hotkeys and message loop]]"
  - "[[06 - Concepts/threading]]"
  - "[[06 - Concepts/Windows API]]"
  - "[[06 - Concepts/ctypes]]"
  - "[[06 - Concepts/os module and paths]]"
  - "[[06 - Concepts/time - pausing and polling]]"
  - "[[06 - Concepts/Input validation]]"
  - "[[06 - Concepts/Standalone file and demo guard]]"
tags:
  - "voice-pc-assistant"
  - "code"
  - "folder/control"
---
# kill_switch.py

> A global hotkey (default Ctrl+Alt+Esc) that stops everything at once.

Part of [[03 - Folder overviews/Folder - control|the control folder]] · Project path `control/kill_switch.py` · Python 3.11 · 85 lines · **standalone file**: it imports no other project file.

## What it does
A global hotkey (default Ctrl+Alt+Esc) that stops everything at once.

## Functions
| Function | Signature | Meaning |
|---|---|---|
| `start_kill_switch` | `start_kill_switch(hotkey='ctrl+alt+esc', on_stop=None)` | starts listening. |
| `is_stopped` | `is_stopped()` | True after the hotkey was pressed. |
| `release_everything` | `release_everything()` | lets go of all modifier keys and mouse buttons. |

## How it works
A background thread registers the hotkey with RegisterHotKey (with the 'no auto-repeat' flag) and runs a Windows message loop. When the hotkey arrives it sets the stopped flag, calls release_everything() (so no key or mouse button stays stuck down) and then either calls your on_stop function or ends the whole program (os._exit). The hotkey works even when another window is in front. Calling start again is harmless.

<!-- concepts:start -->
## Concepts explained

> [!info] What this section is
> It explains, in plain language, every tool, library and Windows idea this file relies on. For each one you get **what it is**, then **exactly how this file uses it**, with the real lines of code. Longer versions with examples and common mistakes are in the concept notes (folder `06 - Concepts`).

**In this file:** [[06 - Concepts/Mouse events|Mouse events (mouse_event)]] · [[06 - Concepts/Keyboard events|Keyboard events (keybd_event and virtual-key codes)]] · [[06 - Concepts/Hotkeys and message loop|Global hotkeys and the message loop]] · [[06 - Concepts/threading|threading]] · [[06 - Concepts/Windows API|The Windows API (user32, kernel32, gdi32 ...)]] · [[06 - Concepts/ctypes|ctypes (calling Windows from Python)]] · [[06 - Concepts/os module and paths|os and os.path (files and folders)]] · [[06 - Concepts/time - pausing and polling|time: pausing and polling]] · [[06 - Concepts/Input validation|Input validation]] · [[06 - Concepts/Standalone file and demo guard|The standalone file and its demo guard]]

### 1. Mouse events (mouse_event)

**What it is.** `mouse_event` tells Windows that something happened with the mouse: a button went down, a button went up, or the wheel turned. Windows delivers it to the window under the cursor exactly like a real mouse, so the target program cannot tell the difference. A click is two events (down, then up); a drag is down, movement, up; a scroll is one wheel event. The cursor itself is moved separately with `SetCursorPos`.

**How this file uses it.** `release_everything()` lets go of any held mouse button: `for up in (0x0004, 0x0010, 0x0040): user32.mouse_event(up, 0, 0, 0, 0)` (left, right and middle button up). Sending *up* for a button that is not down is harmless.

**In the code:**

```python
# line 36
        user32.mouse_event(up, 0, 0, 0, 0)
```

*Full explanation with example and common mistakes: [[06 - Concepts/Mouse events|Mouse events]].*

### 2. Keyboard events (keybd_event and virtual-key codes)

**What it is.** `keybd_event(vk, scan, flags, extra)` tells Windows that a keyboard key went down or up. The key is named by a **virtual-key code** - a number such as `0x0D` for Enter, `0x1B` for Esc or `0x74` for F5. Letters use the code of the capital letter (`A` is `0x41`), digits use their ASCII code. Windows delivers the event to the window that has the keyboard focus, so the target program sees a real key press.

**How this file uses it.** `release_everything()` sends key-up events for the modifier keys: Shift `0x10`, Ctrl `0x11`, Alt `0x12` and the Windows key `0x5B`, so none of them stays stuck after the program is stopped.

**In the code:**

```python
# line 34
        user32.keybd_event(vk, 0, 0x0002, 0)
```

*Full explanation with example and common mistakes: [[06 - Concepts/Keyboard events|Keyboard events]].*

### 3. Global hotkeys and the message loop

**What it is.** Windows delivers events to a program as **messages** in a queue. A program that wants to react waits in a *message loop*: `GetMessageW` blocks until a message arrives, then the program handles it. `RegisterHotKey` asks Windows to send a special message (`WM_HOTKEY`, `0x0312`) whenever a key combination such as Ctrl+Alt+Esc is pressed - **even when another window is in front**. The kill switch uses this to stop everything at once.

**How this file uses it.** Inside the thread: `user32.RegisterHotKey(None, 1, modifiers | 0x4000, vk)` registers the hotkey (`0x4000` = no auto-repeat). If it returns 0 another program owns it and the problem is reported as `RuntimeError`. Then `while user32.GetMessageW(ctypes.byref(msg), None, 0, 0) != 0:` waits for messages; when `msg.message == 0x0312` (`WM_HOTKEY`) it sets the stopped flag, calls `release_everything()` and then either your `on_stop()` or `os._exit(1)`. The modifiers (alt `1`, ctrl `2`, shift `4`, win `8`) are parsed from text such as `ctrl+alt+esc`.

**In the code:**

```python
# line 18
user32.RegisterHotKey.argtypes = [wintypes.HWND, ctypes.c_int, wintypes.UINT, wintypes.UINT]

# line 58
        if not user32.RegisterHotKey(None, 1, modifiers | 0x4000, vk):  # 0x4000 = no auto-repeat

# line 64
        while user32.GetMessageW(ctypes.byref(msg), None, 0, 0) != 0:
```

*Full explanation with example and common mistakes: [[06 - Concepts/Hotkeys and message loop|Hotkeys and message loop]].*

### 4. threading

**What it is.** A *thread* is a second line of execution inside the same program. `threading` lets one part of the program wait or listen while the rest keeps working. This project uses it in two places: the **kill switch** listens for a global hotkey in the background, and the **action log** uses a **lock** so that several threads writing at once do not mix their lines.

**How this file uses it.** `threading.Thread(target=listen, daemon=True).start()` runs the hotkey listener in the background. Three `threading.Event` objects are used: `_stopped` (the hotkey was pressed), `_started` (already listening, so a second start does nothing) and `ready` (the thread tells the caller that registration is finished or failed). `ready.wait(5)` waits up to 5 seconds for that answer.

**In the code:**

```python
# line 23
_stopped = threading.Event()

# line 24
_started = threading.Event()

# line 54
    ready = threading.Event()

# line 73
    threading.Thread(target=listen, daemon=True).start()
```

*Full explanation with example and common mistakes: [[06 - Concepts/threading|threading]].*

### 5. The Windows API (user32, kernel32, gdi32 ...)

**What it is.** The *Windows API* (also called Win32) is the set of thousands of functions Windows offers to programs: open windows, read keys, draw pixels, query processes, change power state. They live in system libraries. This project calls only the handful it needs, always through `ctypes`, and every call is explained in the table of each file.

**How this file uses it.** This file calls the Windows functions listed below (libraries: `user32`). Each call goes through `ctypes`; the table says what every function does.

| Windows function | Library | What it does |
|---|---|---|
| `GetMessageW` | user32 | Waits for the next message in this thread's queue (the heart of a message loop). |
| `RegisterHotKey` | user32 | Asks Windows to send a message whenever a key combination is pressed, even in other windows. |
| `keybd_event` | user32 | Sends a keyboard event: arguments are the virtual-key code, a scan code (0), flags (0x0001 extended key, 0x0002 key up) and extra info (0). |
| `mouse_event` | user32 | Sends a mouse event: button down/up or wheel turn. The first argument is the flag (0x0002 left down, 0x0004 left up, 0x0800 wheel ...). |

*Full explanation with example and common mistakes: [[06 - Concepts/Windows API|Windows API]].*

### 6. ctypes (calling Windows from Python)

**What it is.** `ctypes` lets Python call functions that live in Windows' own system libraries (DLL files such as `user32.dll`) without installing anything. `ctypes.windll.user32` loads `user32.dll`; after that `user32.SetCursorPos(100, 200)` is an ordinary-looking Python call that moves the real cursor. This is how the mouse, keyboard, window, clipboard and screen files work.

**How this file uses it.** The file loads `user32` with `ctypes.windll` and calls its functions like Python functions. It declares `argtypes` / `restype` for functions that take handles or pointers, so values are passed correctly. `ctypes.byref(...)` passes the address of a record that Windows fills in.

**In the code:**

```python
# line 17
user32 = ctypes.windll.user32

# line 18
user32.RegisterHotKey.argtypes = [wintypes.HWND, ctypes.c_int, wintypes.UINT, wintypes.UINT]

# line 64
        while user32.GetMessageW(ctypes.byref(msg), None, 0, 0) != 0:
```

*Full explanation with example and common mistakes: [[06 - Concepts/ctypes|ctypes]].*

### 7. os and os.path (files and folders)

**What it is.** The `os` module talks to the operating system about files, folders and processes. `os.path` builds and checks file paths. The project uses it to create folders, walk through a folder tree, open a file with its default program, test whether a path exists, expand `~` to your user folder, and remove temporary files.

**How this file uses it.** Functions used in this file: `os._exit`.

| Function | What it does |
|---|---|
| `os._exit` | Ends the whole program immediately, without cleanup. |

**In the code:**

```python
# line 71
                    os._exit(1)  # stop the whole program immediately
```

*Full explanation with example and common mistakes: [[06 - Concepts/os module and paths|os module and paths]].*

### 8. time: pausing and polling

**What it is.** `time.sleep(seconds)` pauses the program, and `time.time()` reads the clock. Together they make two patterns used all over this project: a **short pause** so another program has time to react (for example 0.05 s after moving the cursor), and **polling** - checking something again and again until it is true or a deadline passes (for example waiting for a window to open).

**How this file uses it.** `time` is used only in the demo: it counts for 30 seconds, one line per second, so you have time to press Ctrl+Alt+Esc and watch the program stop.

**In the code:**

```python
# line 85
        time.sleep(1)
```

*Full explanation with example and common mistakes: [[06 - Concepts/time - pausing and polling|time - pausing and polling]].*

### 9. Input validation

**What it is.** *Check first, act second.* Before a function presses a key, moves the cursor, deletes a file or starts a program, it checks that every argument makes sense. A wrong command then stops with a clear error message instead of doing something half-way or something unwanted. The checks use `isinstance(...)` and `raise TypeError(...)` / `raise ValueError(...)`.

**How this file uses it.** Before anything is done, the file checks its arguments and raises a clear error for a wrong one. The errors it can raise by itself are listed below.

- line 45: `ValueError` - hotkey must look like 'ctrl+alt+esc', got ...
- line 49: `ValueError` - unknown modifier ... (use alt, ctrl, shift, win)
- line 53: `ValueError` - unknown key ... in hotkey
- line 76: `RuntimeError` - 

*Full explanation with example and common mistakes: [[06 - Concepts/Input validation|Input validation]].*

### 10. The standalone file and its demo guard

**What it is.** Every project file ends with `if __name__ == "__main__":` followed by a small demo. Python sets the special name `__name__` to `"__main__"` only when the file is **run directly** (`python click.py`). When another program loads the file, `__name__` is the module's name and the block is skipped. So one file can be both a **library** (other code calls its functions) and a **runnable demo**.

**How this file uses it.** The file ends with a demo that runs only when you start the file directly. Because the file imports no other project file, it works alone.

```python
# line 80
if __name__ == "__main__":
    start_kill_switch()
    print("Kill switch active. Press Ctrl+Alt+Esc to stop this program. (It stops by itself after 30 s.)")
    for i in range(30):
        print("working...", i)
        time.sleep(1)
```

*Full explanation with example and common mistakes: [[06 - Concepts/Standalone file and demo guard|Standalone file and demo guard]].*

<!-- concepts:end -->

## Windows API and libraries used
- **Windows functions called** (through Python's built-in `ctypes`): `GetMessageW`, `RegisterHotKey`, `keybd_event`, `mouse_event`
- No network call is made by the code in this file.

## Errors it handles
A malformed hotkey ('esc', 'ctrl+', unknown modifier or key) raises ValueError before anything is registered; a hotkey already taken by another program raises RuntimeError.

## How to call it
```python
pc.control.start_kill_switch()      # from now on Ctrl+Alt+Esc stops the program
```

Names in [[04 - pc_control/pc_control|pc_control.py]]:

| Direct call | Guarded call with logging | Function in this file |
|---|---|---|
| `pc.control.start_kill_switch(...)` | `pc.run("control.start_kill_switch", ...)` | `start_kill_switch()` |
| `pc.control.is_stopped(...)` | `pc.run("control.is_stopped", ...)` | `is_stopped()` |
| `pc.control.release_everything(...)` | `pc.run("control.release_everything", ...)` | `release_everything()` |

## Run this file alone
```powershell
cd control
python kill_switch.py
```
Most demos wait 3 seconds first, so you can click into a text box; the demo then uses the real mouse, keyboard or screen.

## Core code
```python
def is_stopped():
    return _stopped.is_set()

def release_everything():
    for vk in (0x10, 0x11, 0x12, 0x5B):  # shift, ctrl, alt, win
        user32.keybd_event(vk, 0, 0x0002, 0)
    for up in (0x0004, 0x0010, 0x0040):  # left, right, middle button up
        user32.mouse_event(up, 0, 0, 0, 0)

def start_kill_switch(hotkey="ctrl+alt+esc", on_stop=None):
    if _started.is_set():
        return  # already listening
    parts = [x.strip() for x in str(hotkey).lower().split("+")]
    if len(parts) < 2 or any(not x for x in parts):
        raise ValueError("hotkey must look like 'ctrl+alt+esc', got %r" % (hotkey,))
    modifiers = 0
    for p in parts[:-1]:
        if p not in MODIFIERS:
            raise ValueError("unknown modifier %r (use alt, ctrl, shift, win)" % p)
        modifiers |= MODIFIERS[p]
    vk = KEYS.get(parts[-1]) or (ord(parts[-1].upper()) if len(parts[-1]) == 1 else None)
    if vk is None:
        raise ValueError("unknown key %r in hotkey" % parts[-1])
    ready = threading.Event()
    problem = []

    def listen():
        if not user32.RegisterHotKey(None, 1, modifiers | 0x4000, vk):  # 0x4000 = no auto-repeat
            problem.append("could not register %s (another program uses it?)" % hotkey)
            ready.set()
            return
        ready.set()
        msg = wintypes.MSG()
        while user32.GetMessageW(ctypes.byref(msg), None, 0, 0) != 0:
            if msg.message == 0x0312:  # WM_HOTKEY
                _stopped.set()
                release_everything()
                if on_stop:
                    on_stop()
                else:
                    os._exit(1)  # stop the whole program immediately

    threading.Thread(target=listen, daemon=True).start()
    ready.wait(5)
    if problem:
        raise RuntimeError(problem[0])
    _started.set()
```

> [!example]- Full code of kill_switch.py (85 lines)
> ```python
> """kill_switch.py - a global hotkey that stops everything at once.
>
> Standalone file. Run it with:  python kill_switch.py
> Default hotkey: Ctrl+Alt+Esc (works even when another window is in front).
>
> start_kill_switch()                    -> from now on pressing the hotkey STOPS the program
> start_kill_switch(on_stop=my_function) -> call my_function instead of exiting
> is_stopped()                           -> True after the hotkey was pressed
> When it fires it also releases any held keys and mouse buttons.
> """
> import ctypes
> import os
> import threading
> import time
> from ctypes import wintypes
>
> user32 = ctypes.windll.user32
> user32.RegisterHotKey.argtypes = [wintypes.HWND, ctypes.c_int, wintypes.UINT, wintypes.UINT]
>
> MODIFIERS = {"alt": 0x0001, "ctrl": 0x0002, "shift": 0x0004, "win": 0x0008}
> KEYS = {"esc": 0x1B, "escape": 0x1B, "pause": 0x13, "f12": 0x7B, "f11": 0x7A, "f10": 0x79}
>
> _stopped = threading.Event()
> _started = threading.Event()
>
>
> def is_stopped():
>     return _stopped.is_set()
>
>
> def release_everything():
>     """Let go of every modifier key and mouse button, in case something was held down."""
>     for vk in (0x10, 0x11, 0x12, 0x5B):  # shift, ctrl, alt, win
>         user32.keybd_event(vk, 0, 0x0002, 0)
>     for up in (0x0004, 0x0010, 0x0040):  # left, right, middle button up
>         user32.mouse_event(up, 0, 0, 0, 0)
>
>
> def start_kill_switch(hotkey="ctrl+alt+esc", on_stop=None):
>     """Start listening for the hotkey in the background. Returns once it is ready."""
>     if _started.is_set():
>         return  # already listening
>     parts = [x.strip() for x in str(hotkey).lower().split("+")]
>     if len(parts) < 2 or any(not x for x in parts):
>         raise ValueError("hotkey must look like 'ctrl+alt+esc', got %r" % (hotkey,))
>     modifiers = 0
>     for p in parts[:-1]:
>         if p not in MODIFIERS:
>             raise ValueError("unknown modifier %r (use alt, ctrl, shift, win)" % p)
>         modifiers |= MODIFIERS[p]
>     vk = KEYS.get(parts[-1]) or (ord(parts[-1].upper()) if len(parts[-1]) == 1 else None)
>     if vk is None:
>         raise ValueError("unknown key %r in hotkey" % parts[-1])
>     ready = threading.Event()
>     problem = []
>
>     def listen():
>         if not user32.RegisterHotKey(None, 1, modifiers | 0x4000, vk):  # 0x4000 = no auto-repeat
>             problem.append("could not register %s (another program uses it?)" % hotkey)
>             ready.set()
>             return
>         ready.set()
>         msg = wintypes.MSG()
>         while user32.GetMessageW(ctypes.byref(msg), None, 0, 0) != 0:
>             if msg.message == 0x0312:  # WM_HOTKEY
>                 _stopped.set()
>                 release_everything()
>                 if on_stop:
>                     on_stop()
>                 else:
>                     os._exit(1)  # stop the whole program immediately
>
>     threading.Thread(target=listen, daemon=True).start()
>     ready.wait(5)
>     if problem:
>         raise RuntimeError(problem[0])
>     _started.set()
>
>
> if __name__ == "__main__":
>     start_kill_switch()
>     print("Kill switch active. Press Ctrl+Alt+Esc to stop this program. (It stops by itself after 30 s.)")
>     for i in range(30):
>         print("working...", i)
>         time.sleep(1)
> ```

## Tests
Checked by [[tests/test_control|test_control.py]], [[tests/test_pc_control|test_pc_control.py]]. See [[02 - Overview/Tests overview]].

## Related
- [[mouse/hold_release]] - buttons it lets go of
- [[keyboard/hold_key]] - keys it lets go of
- Same folder: [[control/wait]], [[control/wait_until]], [[control/retry]], [[control/action_log]], [[control/safe_mode]]
- Folder overview: [[03 - Folder overviews/Folder - control]] · Home: [[00 - MAIN INFO]]
