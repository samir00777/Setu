---
title: "wait_for_window.py"
aliases:
  - "wait_for_window.py"
  - "wait_for_window"
type: "code-file"
project-folder: "window"
path: "window/wait_for_window.py"
source: "C:\\Users\\samir\\OneDrive\\Desktop\\BBT\\Voice-Controlled PC Assistant\\window\\wait_for_window.py"
lines: 141
functions:
  - "process_name"
  - "window_info"
  - "list_windows"
  - "find_window"
  - "get_hwnd"
  - "wait_for_window"
windows-api:
  - "BringWindowToTop"
  - "CloseHandle"
  - "DwmGetWindowAttribute"
  - "EnumWindows"
  - "GetForegroundWindow"
  - "GetWindowRect"
  - "GetWindowTextLengthW"
  - "GetWindowTextW"
  - "GetWindowThreadProcessId"
  - "IsIconic"
  - "IsWindow"
  - "IsWindowVisible"
  - "IsZoomed"
  - "OpenProcess"
  - "PostMessageW"
  - "QueryFullProcessImageNameW"
  - "SetForegroundWindow"
  - "SetProcessDpiAwareness"
  - "SetWindowPos"
  - "ShowWindow"
libraries: []
tested-by:
  - "[[tests/test_window]]"
  - "[[tests/test_open_app]]"
  - "[[tests/test_pc_control]]"
concepts:
  - "[[06 - Concepts/Windows and handles]]"
  - "[[06 - Concepts/Windows API]]"
  - "[[06 - Concepts/ctypes]]"
  - "[[06 - Concepts/Screen coordinates and DPI]]"
  - "[[06 - Concepts/time - pausing and polling]]"
  - "[[06 - Concepts/try except finally]]"
  - "[[06 - Concepts/Input validation]]"
  - "[[06 - Concepts/Standalone file and demo guard]]"
tags:
  - "voice-pc-assistant"
  - "code"
  - "folder/window"
---
# wait_for_window.py

> Waits until a window with a given title opens.

Part of [[03 - Folder overviews/Folder - window|the window folder]] · Project path `window/wait_for_window.py` · Python 3.11 · 141 lines · **standalone file**: it imports no other project file.

## What it does
Waits until a window with a given title opens.

## Functions
| Function | Signature | Meaning |
|---|---|---|
| `wait_for_window` | `wait_for_window(target, timeout=10, interval=0.3, exact=False)` | the window dict or None. |

## How it works
Repeats find_window every `interval` seconds until a window matches or the timeout ends. A timeout of 0 checks once. Used right after launching an app to know when it is ready.

<!-- concepts:start -->
## Concepts explained

> [!info] What this section is
> It explains, in plain language, every tool, library and Windows idea this file relies on. For each one you get **what it is**, then **exactly how this file uses it**, with the real lines of code. Longer versions with examples and common mistakes are in the concept notes (folder `06 - Concepts`).

**In this file:** [[06 - Concepts/Windows and handles|Windows, handles and window states]] · [[06 - Concepts/Windows API|The Windows API (user32, kernel32, gdi32 ...)]] · [[06 - Concepts/ctypes|ctypes (calling Windows from Python)]] · [[06 - Concepts/Screen coordinates and DPI|Screen coordinates and display scaling (DPI)]] · [[06 - Concepts/time - pausing and polling|time: pausing and polling]] · [[06 - Concepts/try except finally|try / except / finally]] · [[06 - Concepts/Input validation|Input validation]] · [[06 - Concepts/Standalone file and demo guard|The standalone file and its demo guard]]

### 1. Windows, handles and window states

**What it is.** Every window on the PC has a number called a **handle** (`hwnd`). With it a program can ask Windows for the window's title, owner program, position and size, or tell it to minimize, maximize, restore, move, resize, focus or close. The files in the `window` folder describe a window as a dictionary `{hwnd, title, pid, process, x, y, width, height, state}` where `state` is `normal`, `minimized` or `maximized`.

**How this file uses it.** Repeats `find_window` every `interval` seconds (0.3 s by default) until a window matches or the timeout is over, then returns its description or `None`.

**In the code:**

```python
# line 20
user32.EnumWindows.argtypes = [WNDENUMPROC, wintypes.LPARAM]

# line 29
user32.GetForegroundWindow.restype = wintypes.HWND

# line 30
user32.ShowWindow.argtypes = [wintypes.HWND, ctypes.c_int]

# line 31
user32.SetForegroundWindow.argtypes = [wintypes.HWND]

# line 33
user32.SetWindowPos.argtypes = [wintypes.HWND, wintypes.HWND, ctypes.c_int, ctypes.c_int,
                                ctypes.c_int, ctypes.c_int, ctypes.c_uint]
```

*Full explanation with example and common mistakes: [[06 - Concepts/Windows and handles|Windows and handles]].*

### 2. The Windows API (user32, kernel32, gdi32 ...)

**What it is.** The *Windows API* (also called Win32) is the set of thousands of functions Windows offers to programs: open windows, read keys, draw pixels, query processes, change power state. They live in system libraries. This project calls only the handful it needs, always through `ctypes`, and every call is explained in the table of each file.

**How this file uses it.** This file calls the Windows functions listed below (libraries: `dwmapi`, `kernel32`, `shcore`, `user32`). Each call goes through `ctypes`; the table says what every function does.

| Windows function | Library | What it does |
|---|---|---|
| `BringWindowToTop` | user32 | Raises a window to the top of the stacking order. |
| `CloseHandle` | kernel32 | Releases a handle that was opened with OpenProcess. |
| `DwmGetWindowAttribute` | dwmapi | Asks the Desktop Window Manager about a window; attribute 14 (cloaked) detects hidden ghost windows of Store apps. |
| `EnumWindows` | user32 | Calls a function you supply once for every top-level window. |
| `GetForegroundWindow` | user32 | Handle of the window that has the keyboard focus right now. |
| `GetWindowRect` | user32 | Left, top, right and bottom of the window in screen pixels. |
| `GetWindowTextLengthW` | user32 | Length of a window's title text (in characters). |
| `GetWindowTextW` | user32 | Copies a window's title text into a buffer. |
| `GetWindowThreadProcessId` | user32 | Which process (and thread) owns the window. |
| `IsIconic` | user32 | True if the window is minimized. |
| `IsWindow` | user32 | True if the handle is a real, existing window. |
| `IsWindowVisible` | user32 | True if the window is shown. |
| `IsZoomed` | user32 | True if the window is maximized. |
| `OpenProcess` | kernel32 | Opens a handle to another process so its details can be read (here the limited-query right 0x1000). |
| `PostMessageW` | user32 | Puts a message in a window's queue; the message 0x0010 (WM_CLOSE) asks the window to close, like clicking X. |
| `QueryFullProcessImageNameW` | kernel32 | Full path of the program file of a process, for example C:\...\chrome.exe. |
| `SetForegroundWindow` | user32 | Asks Windows to make a window the active one. |
| `SetProcessDpiAwareness` | shcore | Tells Windows this program wants real pixels, not scaled ones (value 2 = aware of each monitor's scaling). |
| `SetWindowPos` | user32 | Moves, resizes or restacks a window; flags such as 0x0001 (keep size), 0x0002 (keep position) and 0x0004 (keep stacking order) say what to leave alone. |
| `ShowWindow` | user32 | Changes a window's state: 6 minimize, 3 maximize, 9 restore. |

*Full explanation with example and common mistakes: [[06 - Concepts/Windows API|Windows API]].*

### 3. ctypes (calling Windows from Python)

**What it is.** `ctypes` lets Python call functions that live in Windows' own system libraries (DLL files such as `user32.dll`) without installing anything. `ctypes.windll.user32` loads `user32.dll`; after that `user32.SetCursorPos(100, 200)` is an ordinary-looking Python call that moves the real cursor. This is how the mouse, keyboard, window, clipboard and screen files work.

**How this file uses it.** The file loads `dwmapi`, `kernel32`, `shcore`, `user32` with `ctypes.windll` and calls their functions like Python functions. It declares `argtypes` / `restype` for functions that take handles or pointers, so values are passed correctly. It wraps a Python function with `ctypes.WINFUNCTYPE` so Windows can call it back (for every window or monitor). `ctypes.byref(...)` passes the address of a record that Windows fills in.

**In the code:**

```python
# line 11
user32 = ctypes.windll.user32

# line 12
kernel32 = ctypes.windll.kernel32

# line 13
dwmapi = ctypes.windll.dwmapi

# line 15
    ctypes.windll.shcore.SetProcessDpiAwareness(2)  # real pixels on high-DPI screens

# line 19
WNDENUMPROC = ctypes.WINFUNCTYPE(ctypes.c_bool, wintypes.HWND, wintypes.LPARAM)
```

*Full explanation with example and common mistakes: [[06 - Concepts/ctypes|ctypes]].*

### 4. Screen coordinates and display scaling (DPI)

**What it is.** Positions on the screen are counted in **pixels** from the top-left corner: x grows to the right, y grows **down**. On a PC with display scaling (for example 125 %), Windows can lie to a program and report "scaled" coordinates. The files in this project therefore call `SetProcessDpiAwareness(2)` first, which tells Windows: *give me the real pixels*. After that, every number from `GetSystemMetrics`, `GetCursorPos`, `GetWindowRect` or a screenshot refers to the same real pixel grid.

**How this file uses it.** At load time it calls `SetProcessDpiAwareness(2)` (inside `try/except`, because it can only be set once), so every position it reads or uses is a real pixel.

**In the code:**

```python
# line 15
    ctypes.windll.shcore.SetProcessDpiAwareness(2)  # real pixels on high-DPI screens
```

*Full explanation with example and common mistakes: [[06 - Concepts/Screen coordinates and DPI|Screen coordinates and DPI]].*

### 5. time: pausing and polling

**What it is.** `time.sleep(seconds)` pauses the program, and `time.time()` reads the clock. Together they make two patterns used all over this project: a **short pause** so another program has time to react (for example 0.05 s after moving the cursor), and **polling** - checking something again and again until it is true or a deadline passes (for example waiting for a window to open).

**How this file uses it.** The polling pattern: `end = time.time() + timeout`; each round calls `find_window`, returns the window if found, returns `None` when the deadline has passed, and otherwise sleeps `interval` (0.3 s by default).

**In the code:**

```python
# line 129
    end = time.time() + timeout

# line 134
        if time.time() >= end:

# line 136
        time.sleep(interval)
```

*Full explanation with example and common mistakes: [[06 - Concepts/time - pausing and polling|time - pausing and polling]].*

### 6. try / except / finally

**What it is.** `try` runs code that might fail. `except` catches a failure, and `finally` is a block that runs **no matter what** - whether the code succeeded, failed or returned early. This project relies on `finally` for one important promise: *whatever you pressed, you let go*. A key, a mouse button, a clipboard, a temporary file or a browser connection is always released, even if an error happens in the middle.

**How this file uses it.** The `try ... finally` blocks below make sure something is always put back or cleaned up - a pressed key or button, a clipboard, a temporary file, a debugging session - even when an error happens in the middle.

```python
# line 49
    try:
        buf = ctypes.create_unicode_buffer(520)
        size = wintypes.DWORD(520)
        if kernel32.QueryFullProcessImageNameW(handle, 0, buf, ctypes.byref(size)):
            return buf.value.split("\\")[-1]
        return ""
    finally:
        kernel32.CloseHandle(handle)
```

*Full explanation with example and common mistakes: [[06 - Concepts/try except finally|try except finally]].*

### 7. Input validation

**What it is.** *Check first, act second.* Before a function presses a key, moves the cursor, deletes a file or starts a program, it checks that every argument makes sense. A wrong command then stops with a clear error message instead of doing something half-way or something unwanted. The checks use `isinstance(...)` and `raise TypeError(...)` / `raise ValueError(...)`.

**How this file uses it.** Before anything is done, the file checks its arguments and raises a clear error for a wrong one. The errors it can raise by itself are listed below.

- line 106: `TypeError` - target must be a window title or a handle number, got ...
- line 110: `ValueError` - window title is empty
- line 122: `LookupError` - no window matches ...
- line 128: `ValueError` - timeout cannot be negative

*Full explanation with example and common mistakes: [[06 - Concepts/Input validation|Input validation]].*

### 8. The standalone file and its demo guard

**What it is.** Every project file ends with `if __name__ == "__main__":` followed by a small demo. Python sets the special name `__name__` to `"__main__"` only when the file is **run directly** (`python click.py`). When another program loads the file, `__name__` is the module's name and the block is skipped. So one file can be both a **library** (other code calls its functions) and a **runnable demo**.

**How this file uses it.** The file ends with a demo that runs only when you start the file directly. Because the file imports no other project file, it works alone.

```python
# line 139
if __name__ == "__main__":
    print("waiting up to 10 s for a window with 'notepad' in its title...")
    print(wait_for_window("notepad", timeout=10))
```

*Full explanation with example and common mistakes: [[06 - Concepts/Standalone file and demo guard|Standalone file and demo guard]].*

<!-- concepts:end -->

## Windows API and libraries used
- **Windows functions called** (through Python's built-in `ctypes`): `BringWindowToTop`, `CloseHandle`, `DwmGetWindowAttribute`, `EnumWindows`, `GetForegroundWindow`, `GetWindowRect`, `GetWindowTextLengthW`, `GetWindowTextW`, `GetWindowThreadProcessId`, `IsIconic`, `IsWindow`, `IsWindowVisible`, `IsZoomed`, `OpenProcess`, `PostMessageW`, `QueryFullProcessImageNameW`, `SetForegroundWindow`, `SetProcessDpiAwareness`, `SetWindowPos`, `ShowWindow`
- No network call is made by the code in this file.

## Errors it handles
A negative timeout or empty title raises ValueError. Not opened in time returns None.

## How to call it
```python
pc.apps.launch('calculator')
win = pc.window.wait_for_window('Calculator', timeout=15)
```

Names in [[04 - pc_control/pc_control|pc_control.py]]:

| Direct call | Guarded call with logging | Function in this file |
|---|---|---|
| `pc.window.wait_for_window(...)` | `pc.run("window.wait_for_window", ...)` | `wait_for_window()` |

## Run this file alone
```powershell
cd window
python wait_for_window.py
```
Most demos wait 3 seconds first, so you can click into a text box; the demo then uses the real mouse, keyboard or screen.

## Core code
```python
def wait_for_window(target, timeout=10, interval=0.3, exact=False):
    if timeout < 0:
        raise ValueError("timeout cannot be negative")
    end = time.time() + timeout
    while True:
        w = find_window(target, exact=exact)
        if w:
            return w
        if time.time() >= end:
            return None
        time.sleep(interval)
```

> [!example]- Full code of wait_for_window.py (141 lines)
> ```python
> """wait_for_window.py - wait until a window with this title opens.
>
> Standalone file. Run it with:  python wait_for_window.py
> wait_for_window("notepad", timeout=10)  -> window info dict, or None after 10 seconds.
> Options: interval=0.3 (seconds between checks), exact=False.
> """
> import ctypes
> import time
> from ctypes import wintypes
>
> user32 = ctypes.windll.user32
> kernel32 = ctypes.windll.kernel32
> dwmapi = ctypes.windll.dwmapi
> try:
>     ctypes.windll.shcore.SetProcessDpiAwareness(2)  # real pixels on high-DPI screens
> except Exception:
>     pass
>
> WNDENUMPROC = ctypes.WINFUNCTYPE(ctypes.c_bool, wintypes.HWND, wintypes.LPARAM)
> user32.EnumWindows.argtypes = [WNDENUMPROC, wintypes.LPARAM]
> user32.GetWindowTextW.argtypes = [wintypes.HWND, wintypes.LPWSTR, ctypes.c_int]
> user32.GetWindowTextLengthW.argtypes = [wintypes.HWND]
> user32.IsWindowVisible.argtypes = [wintypes.HWND]
> user32.IsIconic.argtypes = [wintypes.HWND]
> user32.IsZoomed.argtypes = [wintypes.HWND]
> user32.IsWindow.argtypes = [wintypes.HWND]
> user32.GetWindowRect.argtypes = [wintypes.HWND, ctypes.POINTER(wintypes.RECT)]
> user32.GetWindowThreadProcessId.argtypes = [wintypes.HWND, ctypes.POINTER(wintypes.DWORD)]
> user32.GetForegroundWindow.restype = wintypes.HWND
> user32.ShowWindow.argtypes = [wintypes.HWND, ctypes.c_int]
> user32.SetForegroundWindow.argtypes = [wintypes.HWND]
> user32.BringWindowToTop.argtypes = [wintypes.HWND]
> user32.SetWindowPos.argtypes = [wintypes.HWND, wintypes.HWND, ctypes.c_int, ctypes.c_int,
>                                 ctypes.c_int, ctypes.c_int, ctypes.c_uint]
> user32.PostMessageW.argtypes = [wintypes.HWND, ctypes.c_uint, wintypes.WPARAM, wintypes.LPARAM]
> dwmapi.DwmGetWindowAttribute.argtypes = [wintypes.HWND, wintypes.DWORD, ctypes.c_void_p, wintypes.DWORD]
> kernel32.OpenProcess.restype = wintypes.HANDLE
> kernel32.OpenProcess.argtypes = [wintypes.DWORD, wintypes.BOOL, wintypes.DWORD]
> kernel32.QueryFullProcessImageNameW.argtypes = [wintypes.HANDLE, wintypes.DWORD, wintypes.LPWSTR,
>                                                 ctypes.POINTER(wintypes.DWORD)]
> kernel32.CloseHandle.argtypes = [wintypes.HANDLE]
>
>
> def process_name(pid):
>     """Name of the program that owns a process id, e.g. 'chrome.exe'."""
>     handle = kernel32.OpenProcess(0x1000, False, pid)
>     if not handle:
>         return ""
>     try:
>         buf = ctypes.create_unicode_buffer(520)
>         size = wintypes.DWORD(520)
>         if kernel32.QueryFullProcessImageNameW(handle, 0, buf, ctypes.byref(size)):
>             return buf.value.split("\\")[-1]
>         return ""
>     finally:
>         kernel32.CloseHandle(handle)
>
>
> def window_info(hwnd):
>     """Describe one window: handle, title, process, position, size, state."""
>     length = user32.GetWindowTextLengthW(hwnd)
>     buf = ctypes.create_unicode_buffer(length + 1)
>     user32.GetWindowTextW(hwnd, buf, length + 1)
>     rect = wintypes.RECT()
>     user32.GetWindowRect(hwnd, ctypes.byref(rect))
>     pid = wintypes.DWORD()
>     user32.GetWindowThreadProcessId(hwnd, ctypes.byref(pid))
>     if user32.IsIconic(hwnd):
>         state = "minimized"
>     elif user32.IsZoomed(hwnd):
>         state = "maximized"
>     else:
>         state = "normal"
>     return {
>         "hwnd": hwnd, "title": buf.value, "pid": pid.value, "process": process_name(pid.value),
>         "x": rect.left, "y": rect.top, "width": rect.right - rect.left,
>         "height": rect.bottom - rect.top, "state": state,
>     }
>
>
> def list_windows(include_hidden=False):
>     """Return every open window that has a title (visible ones only by default)."""
>     found = []
>
>     def callback(hwnd, lparam):
>         if user32.GetWindowTextLengthW(hwnd) == 0:
>             return True
>         if not include_hidden:
>             if not user32.IsWindowVisible(hwnd):
>                 return True
>             cloaked = ctypes.c_int(0)  # hidden "ghost" windows of Store apps
>             dwmapi.DwmGetWindowAttribute(hwnd, 14, ctypes.byref(cloaked), 4)
>             if cloaked.value:
>                 return True
>         found.append(window_info(hwnd))
>         return True
>
>     user32.EnumWindows(WNDENUMPROC(callback), 0)
>     return found
>
>
> def find_window(target, exact=False, include_hidden=False):
>     """Find a window. `target` is part of its title (any case) or a window handle number.
>     Returns the window info dict, or None if there is no such window."""
>     if isinstance(target, bool) or not isinstance(target, (int, str)):
>         raise TypeError("target must be a window title or a handle number, got %r" % (target,))
>     if isinstance(target, int):
>         return window_info(target) if user32.IsWindow(target) else None
>     if not target.strip():
>         raise ValueError("window title is empty")
>     wanted = target.strip().lower()
>     for w in list_windows(include_hidden):
>         title = w["title"].lower()
>         if (title == wanted) if exact else (wanted in title):
>             return w
>     return None
>
>
> def get_hwnd(target):
>     w = find_window(target)
>     if w is None:
>         raise LookupError("no window matches %r" % (target,))
>     return w["hwnd"]
>
>
> def wait_for_window(target, timeout=10, interval=0.3, exact=False):
>     if timeout < 0:
>         raise ValueError("timeout cannot be negative")
>     end = time.time() + timeout
>     while True:
>         w = find_window(target, exact=exact)
>         if w:
>             return w
>         if time.time() >= end:
>             return None
>         time.sleep(interval)
>
>
> if __name__ == "__main__":
>     print("waiting up to 10 s for a window with 'notepad' in its title...")
>     print(wait_for_window("notepad", timeout=10))
> ```

## Tests
Checked by [[tests/test_window|test_window.py]], [[tests/test_open_app|test_open_app.py]], [[tests/test_pc_control|test_pc_control.py]]. See [[02 - Overview/Tests overview]].

## Related
- [[apps/launch]] - wait right after launching
- Same folder: [[window/list_windows]], [[window/find_window]], [[window/focus_window]], [[window/minimize_window]], [[window/maximize_window]], [[window/restore_window]], [[window/close_window]], [[window/move_window]], [[window/resize_window]], [[window/get_active_window]]
- Folder overview: [[03 - Folder overviews/Folder - window]] · Home: [[00 - MAIN INFO]]
