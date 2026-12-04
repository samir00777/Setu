---
title: "focus_window.py"
aliases:
  - "focus_window.py"
  - "focus_window"
type: "code-file"
project-folder: "window"
path: "window/focus_window.py"
source: "C:\\Users\\samir\\OneDrive\\Desktop\\BBT\\Voice-Controlled PC Assistant\\window\\focus_window.py"
lines: 145
functions:
  - "process_name"
  - "window_info"
  - "list_windows"
  - "find_window"
  - "get_hwnd"
  - "focus_window"
windows-api:
  - "AttachThreadInput"
  - "BringWindowToTop"
  - "CloseHandle"
  - "DwmGetWindowAttribute"
  - "EnumWindows"
  - "GetCurrentThreadId"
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
# focus_window.py

> Brings a window to the front and gives it the keyboard focus.

Part of [[03 - Folder overviews/Folder - window|the window folder]] · Project path `window/focus_window.py` · Python 3.11 · 145 lines · **standalone file**: it imports no other project file.

## What it does
Brings a window to the front and gives it the keyboard focus.

## Functions
| Function | Signature | Meaning |
|---|---|---|
| `focus_window` | `focus_window(target)` | True if the window is now in front. |

## How it works
Windows only lets the active program change focus, so the code briefly joins the input thread of the current foreground window (AttachThreadInput), calls BringWindowToTop and SetForegroundWindow, then detaches. A minimized window is restored first. An earlier version tapped the Alt key as a trick, which could swallow your next keystroke; the thread-attach method has no such side effect.

<!-- concepts:start -->
## Concepts explained

> [!info] What this section is
> It explains, in plain language, every tool, library and Windows idea this file relies on. For each one you get **what it is**, then **exactly how this file uses it**, with the real lines of code. Longer versions with examples and common mistakes are in the concept notes (folder `06 - Concepts`).

**In this file:** [[06 - Concepts/Windows and handles|Windows, handles and window states]] · [[06 - Concepts/Windows API|The Windows API (user32, kernel32, gdi32 ...)]] · [[06 - Concepts/ctypes|ctypes (calling Windows from Python)]] · [[06 - Concepts/Screen coordinates and DPI|Screen coordinates and display scaling (DPI)]] · [[06 - Concepts/time - pausing and polling|time: pausing and polling]] · [[06 - Concepts/try except finally|try / except / finally]] · [[06 - Concepts/Input validation|Input validation]] · [[06 - Concepts/Standalone file and demo guard|The standalone file and its demo guard]]

### 1. Windows, handles and window states

**What it is.** Every window on the PC has a number called a **handle** (`hwnd`). With it a program can ask Windows for the window's title, owner program, position and size, or tell it to minimize, maximize, restore, move, resize, focus or close. The files in the `window` folder describe a window as a dictionary `{hwnd, title, pid, process, x, y, width, height, state}` where `state` is `normal`, `minimized` or `maximized`.

**How this file uses it.** If the window is minimized, `ShowWindow(hwnd, 9)` restores it. Then the code joins the input thread of the current foreground window with `AttachThreadInput(my_thread, front_thread, True)`, calls `BringWindowToTop` and `SetForegroundWindow`, and always detaches again in `finally`. The answer is `True` when `GetForegroundWindow()` now equals the window.

**In the code:**

```python
# line 19
user32.EnumWindows.argtypes = [WNDENUMPROC, wintypes.LPARAM]

# line 28
user32.GetForegroundWindow.restype = wintypes.HWND

# line 29
user32.ShowWindow.argtypes = [wintypes.HWND, ctypes.c_int]

# line 30
user32.SetForegroundWindow.argtypes = [wintypes.HWND]

# line 32
user32.SetWindowPos.argtypes = [wintypes.HWND, wintypes.HWND, ctypes.c_int, ctypes.c_int,
                                ctypes.c_int, ctypes.c_int, ctypes.c_uint]
```

*Full explanation with example and common mistakes: [[06 - Concepts/Windows and handles|Windows and handles]].*

### 2. The Windows API (user32, kernel32, gdi32 ...)

**What it is.** The *Windows API* (also called Win32) is the set of thousands of functions Windows offers to programs: open windows, read keys, draw pixels, query processes, change power state. They live in system libraries. This project calls only the handful it needs, always through `ctypes`, and every call is explained in the table of each file.

**How this file uses it.** This file calls the Windows functions listed below (libraries: `dwmapi`, `kernel32`, `shcore`, `user32`). Each call goes through `ctypes`; the table says what every function does.

| Windows function | Library | What it does |
|---|---|---|
| `AttachThreadInput` | user32 | Joins (or separates) the input processing of two threads; needed so a background program is allowed to change the focus. |
| `BringWindowToTop` | user32 | Raises a window to the top of the stacking order. |
| `CloseHandle` | kernel32 | Releases a handle that was opened with OpenProcess. |
| `DwmGetWindowAttribute` | dwmapi | Asks the Desktop Window Manager about a window; attribute 14 (cloaked) detects hidden ghost windows of Store apps. |
| `EnumWindows` | user32 | Calls a function you supply once for every top-level window. |
| `GetCurrentThreadId` | kernel32 | The id of the thread that is running this code. |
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
# line 10
user32 = ctypes.windll.user32

# line 11
kernel32 = ctypes.windll.kernel32

# line 12
dwmapi = ctypes.windll.dwmapi

# line 14
    ctypes.windll.shcore.SetProcessDpiAwareness(2)  # real pixels on high-DPI screens

# line 18
WNDENUMPROC = ctypes.WINFUNCTYPE(ctypes.c_bool, wintypes.HWND, wintypes.LPARAM)
```

*Full explanation with example and common mistakes: [[06 - Concepts/ctypes|ctypes]].*

### 4. Screen coordinates and display scaling (DPI)

**What it is.** Positions on the screen are counted in **pixels** from the top-left corner: x grows to the right, y grows **down**. On a PC with display scaling (for example 125 %), Windows can lie to a program and report "scaled" coordinates. The files in this project therefore call `SetProcessDpiAwareness(2)` first, which tells Windows: *give me the real pixels*. After that, every number from `GetSystemMetrics`, `GetCursorPos`, `GetWindowRect` or a screenshot refers to the same real pixel grid.

**How this file uses it.** At load time it calls `SetProcessDpiAwareness(2)` (inside `try/except`, because it can only be set once), so every position it reads or uses is a real pixel.

**In the code:**

```python
# line 14
    ctypes.windll.shcore.SetProcessDpiAwareness(2)  # real pixels on high-DPI screens
```

*Full explanation with example and common mistakes: [[06 - Concepts/Screen coordinates and DPI|Screen coordinates and DPI]].*

### 5. time: pausing and polling

**What it is.** `time.sleep(seconds)` pauses the program, and `time.time()` reads the clock. Together they make two patterns used all over this project: a **short pause** so another program has time to react (for example 0.05 s after moving the cursor), and **polling** - checking something again and again until it is true or a deadline passes (for example waiting for a window to open).

**How this file uses it.** `time.sleep(0.1)` after the focus change, so Windows has finished switching windows before the code asks which window is in front.

**In the code:**

```python
# line 140
    time.sleep(0.1)
```

*Full explanation with example and common mistakes: [[06 - Concepts/time - pausing and polling|time - pausing and polling]].*

### 6. try / except / finally

**What it is.** `try` runs code that might fail. `except` catches a failure, and `finally` is a block that runs **no matter what** - whether the code succeeded, failed or returned early. This project relies on `finally` for one important promise: *whatever you pressed, you let go*. A key, a mouse button, a clipboard, a temporary file or a browser connection is always released, even if an error happens in the middle.

**How this file uses it.** The `try ... finally` blocks below make sure something is always put back or cleaned up - a pressed key or button, a clipboard, a temporary file, a debugging session - even when an error happens in the middle.

```python
# line 48
    try:
        buf = ctypes.create_unicode_buffer(520)
        size = wintypes.DWORD(520)
        if kernel32.QueryFullProcessImageNameW(handle, 0, buf, ctypes.byref(size)):
            return buf.value.split("\\")[-1]
        return ""
    finally:
        kernel32.CloseHandle(handle)

# line 134
    try:
        user32.BringWindowToTop(hwnd)
        user32.SetForegroundWindow(hwnd)
    finally:
        if attached:
            user32.AttachThreadInput(my_thread, front_thread, False)
```

*Full explanation with example and common mistakes: [[06 - Concepts/try except finally|try except finally]].*

### 7. Input validation

**What it is.** *Check first, act second.* Before a function presses a key, moves the cursor, deletes a file or starts a program, it checks that every argument makes sense. A wrong command then stops with a clear error message instead of doing something half-way or something unwanted. The checks use `isinstance(...)` and `raise TypeError(...)` / `raise ValueError(...)`.

**How this file uses it.** Before anything is done, the file checks its arguments and raises a clear error for a wrong one. The errors it can raise by itself are listed below.

- line 105: `TypeError` - target must be a window title or a handle number, got ...
- line 109: `ValueError` - window title is empty
- line 121: `LookupError` - no window matches ...

*Full explanation with example and common mistakes: [[06 - Concepts/Input validation|Input validation]].*

### 8. The standalone file and its demo guard

**What it is.** Every project file ends with `if __name__ == "__main__":` followed by a small demo. Python sets the special name `__name__` to `"__main__"` only when the file is **run directly** (`python click.py`). When another program loads the file, `__name__` is the module's name and the block is skipped. So one file can be both a **library** (other code calls its functions) and a **runnable demo**.

**How this file uses it.** The file ends with a demo that runs only when you start the file directly. Because the file imports no other project file, it works alone.

```python
# line 144
if __name__ == "__main__":
    print("focused:", focus_window("notepad"))
```

*Full explanation with example and common mistakes: [[06 - Concepts/Standalone file and demo guard|Standalone file and demo guard]].*

<!-- concepts:end -->

## Windows API and libraries used
- **Windows functions called** (through Python's built-in `ctypes`): `AttachThreadInput`, `BringWindowToTop`, `CloseHandle`, `DwmGetWindowAttribute`, `EnumWindows`, `GetCurrentThreadId`, `GetForegroundWindow`, `GetWindowRect`, `GetWindowTextLengthW`, `GetWindowTextW`, `GetWindowThreadProcessId`, `IsIconic`, `IsWindow`, `IsWindowVisible`, `IsZoomed`, `OpenProcess`, `PostMessageW`, `QueryFullProcessImageNameW`, `SetForegroundWindow`, `SetProcessDpiAwareness`, `SetWindowPos`, `ShowWindow`
- No network call is made by the code in this file.

## Errors it handles
Unknown window raises LookupError. The return value is False if Windows still refused the focus change.

## How to call it
```python
pc.window.focus_window('notepad')
```

Names in [[04 - pc_control/pc_control|pc_control.py]]:

| Direct call | Guarded call with logging | Function in this file |
|---|---|---|
| `pc.window.focus_window(...)` | `pc.run("window.focus_window", ...)` | `focus_window()` |

## Run this file alone
```powershell
cd window
python focus_window.py
```
Most demos wait 3 seconds first, so you can click into a text box; the demo then uses the real mouse, keyboard or screen.

## Core code
```python
def focus_window(target):
    hwnd = get_hwnd(target)
    if user32.IsIconic(hwnd):
        user32.ShowWindow(hwnd, 9)  # restore
    # Windows only lets the active program change focus, so briefly join its input thread.
    front = user32.GetForegroundWindow()
    front_thread = user32.GetWindowThreadProcessId(front, None) if front else 0
    my_thread = kernel32.GetCurrentThreadId()
    attached = bool(front_thread) and front_thread != my_thread and user32.AttachThreadInput(my_thread, front_thread, True)
    try:
        user32.BringWindowToTop(hwnd)
        user32.SetForegroundWindow(hwnd)
    finally:
        if attached:
            user32.AttachThreadInput(my_thread, front_thread, False)
    time.sleep(0.1)
    return user32.GetForegroundWindow() == hwnd
```

> [!example]- Full code of focus_window.py (145 lines)
> ```python
> """focus_window.py - bring a window to the front and give it the keyboard focus.
>
> Standalone file. Run it with:  python focus_window.py
> focus_window("notepad")  -> True if the window is now in front. Restores it if minimized.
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
> def focus_window(target):
>     hwnd = get_hwnd(target)
>     if user32.IsIconic(hwnd):
>         user32.ShowWindow(hwnd, 9)  # restore
>     # Windows only lets the active program change focus, so briefly join its input thread.
>     front = user32.GetForegroundWindow()
>     front_thread = user32.GetWindowThreadProcessId(front, None) if front else 0
>     my_thread = kernel32.GetCurrentThreadId()
>     attached = bool(front_thread) and front_thread != my_thread and user32.AttachThreadInput(my_thread, front_thread, True)
>     try:
>         user32.BringWindowToTop(hwnd)
>         user32.SetForegroundWindow(hwnd)
>     finally:
>         if attached:
>             user32.AttachThreadInput(my_thread, front_thread, False)
>     time.sleep(0.1)
>     return user32.GetForegroundWindow() == hwnd
>
>
> if __name__ == "__main__":
>     print("focused:", focus_window("notepad"))
> ```

## Tests
Checked by [[tests/test_window|test_window.py]], [[tests/test_open_app|test_open_app.py]], [[tests/test_pc_control|test_pc_control.py]]. See [[02 - Overview/Tests overview]].

## Related
- [[window/find_window]] - how the window is found
- [[04 - pc_control/open_app]] - focuses a running app
- Same folder: [[window/list_windows]], [[window/find_window]], [[window/minimize_window]], [[window/maximize_window]], [[window/restore_window]], [[window/close_window]], [[window/move_window]], [[window/resize_window]], [[window/get_active_window]], [[window/wait_for_window]]
- Folder overview: [[03 - Folder overviews/Folder - window]] · Home: [[00 - MAIN INFO]]
