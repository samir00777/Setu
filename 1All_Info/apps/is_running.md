---
title: "is_running.py"
aliases:
  - "is_running.py"
  - "is_running"
type: "code-file"
project-folder: "apps"
path: "apps/is_running.py"
source: "C:\\Users\\samir\\OneDrive\\Desktop\\BBT\\Voice-Controlled PC Assistant\\apps\\is_running.py"
lines: 70
functions:
  - "normalize"
  - "without_exe"
  - "running_processes"
  - "window_titles"
  - "is_running"
windows-api:
  - "EnumWindows"
  - "GetWindowTextW"
  - "IsWindowVisible"
libraries:
  - "psutil"
tested-by:
  - "[[tests/test_apps]]"
  - "[[tests/test_open_app]]"
  - "[[tests/test_pc_control]]"
concepts:
  - "[[06 - Concepts/psutil]]"
  - "[[06 - Concepts/Windows and handles]]"
  - "[[06 - Concepts/Windows API]]"
  - "[[06 - Concepts/ctypes]]"
  - "[[06 - Concepts/Input validation]]"
  - "[[06 - Concepts/Standalone file and demo guard]]"
tags:
  - "voice-pc-assistant"
  - "code"
  - "folder/apps"
---
# is_running.py

> Checks whether an app is already running.

Part of [[03 - Folder overviews/Folder - apps|the apps folder]] · Project path `apps/is_running.py` · Python 3.11 · 70 lines · **standalone file**: it imports no other project file.

## What it does
Checks whether an app is already running.

## Functions
| Function | Signature | Meaning |
|---|---|---|
| `is_running` | `is_running(name)` | True / False. |
| `running_processes` | `running_processes(name)` | [{'pid', 'name'}, ...]. |

## How it works
Two checks: the names of running processes (with '.exe' ignored, so 'explorer' and 'explorer.exe' mean the same) and the titles of visible windows (which finds Store apps whose process has another name). psutil lists the processes.

<!-- concepts:start -->
## Concepts explained

> [!info] What this section is
> It explains, in plain language, every tool, library and Windows idea this file relies on. For each one you get **what it is**, then **exactly how this file uses it**, with the real lines of code. Longer versions with examples and common mistakes are in the concept notes (folder `06 - Concepts`).

**In this file:** [[06 - Concepts/psutil|psutil (processes and battery)]] · [[06 - Concepts/Windows and handles|Windows, handles and window states]] · [[06 - Concepts/Windows API|The Windows API (user32, kernel32, gdi32 ...)]] · [[06 - Concepts/ctypes|ctypes (calling Windows from Python)]] · [[06 - Concepts/Input validation|Input validation]] · [[06 - Concepts/Standalone file and demo guard|The standalone file and its demo guard]]

### 1. psutil (processes and battery)

**What it is.** `psutil` reads information about running processes and the hardware. This project uses it to list processes by name (`process_iter`), end them (`terminate`, `kill`, `wait_procs`) and read the battery (`sensors_battery`). It gives the same answers on every system, so the code does not need Windows-specific calls for these jobs.

**How this file uses it.** `psutil.process_iter(["pid", "name"])` lists all processes; the code compares the normalised program names (without `.exe`) with the wanted name. A second check looks at visible window titles, which finds Store apps whose process has another name.

**In the code:**

```python
# line 35
    for p in psutil.process_iter(["pid", "name"]):
```

*Full explanation with example and common mistakes: [[06 - Concepts/psutil|psutil]].*

### 2. Windows, handles and window states

**What it is.** Every window on the PC has a number called a **handle** (`hwnd`). With it a program can ask Windows for the window's title, owner program, position and size, or tell it to minimize, maximize, restore, move, resize, focus or close. The files in the `window` folder describe a window as a dictionary `{hwnd, title, pid, process, x, y, width, height, state}` where `state` is `normal`, `minimized` or `maximized`.

**How this file uses it.** A second way to see whether an app is running: `EnumWindows` collects the titles of all visible windows, and the wanted name (normalised) is looked for inside them. This finds Microsoft Store apps, whose process may have a different name from the app.

**In the code:**

```python
# line 16
user32.EnumWindows.argtypes = [WNDENUMPROC, wintypes.LPARAM]

# line 53
    user32.EnumWindows(WNDENUMPROC(callback), 0)
```

*Full explanation with example and common mistakes: [[06 - Concepts/Windows and handles|Windows and handles]].*

### 3. The Windows API (user32, kernel32, gdi32 ...)

**What it is.** The *Windows API* (also called Win32) is the set of thousands of functions Windows offers to programs: open windows, read keys, draw pixels, query processes, change power state. They live in system libraries. This project calls only the handful it needs, always through `ctypes`, and every call is explained in the table of each file.

**How this file uses it.** This file calls the Windows functions listed below (libraries: `user32`). Each call goes through `ctypes`; the table says what every function does.

| Windows function | Library | What it does |
|---|---|---|
| `EnumWindows` | user32 | Calls a function you supply once for every top-level window. |
| `GetWindowTextW` | user32 | Copies a window's title text into a buffer. |
| `IsWindowVisible` | user32 | True if the window is shown. |

*Full explanation with example and common mistakes: [[06 - Concepts/Windows API|Windows API]].*

### 4. ctypes (calling Windows from Python)

**What it is.** `ctypes` lets Python call functions that live in Windows' own system libraries (DLL files such as `user32.dll`) without installing anything. `ctypes.windll.user32` loads `user32.dll`; after that `user32.SetCursorPos(100, 200)` is an ordinary-looking Python call that moves the real cursor. This is how the mouse, keyboard, window, clipboard and screen files work.

**How this file uses it.** The file loads `user32` with `ctypes.windll` and calls its functions like Python functions. It declares `argtypes` / `restype` for functions that take handles or pointers, so values are passed correctly. It wraps a Python function with `ctypes.WINFUNCTYPE` so Windows can call it back (for every window or monitor).

**In the code:**

```python
# line 14
user32 = ctypes.windll.user32

# line 15
WNDENUMPROC = ctypes.WINFUNCTYPE(ctypes.c_bool, wintypes.HWND, wintypes.LPARAM)

# line 17
user32.GetWindowTextW.argtypes = [wintypes.HWND, wintypes.LPWSTR, ctypes.c_int]

# line 47
            buf = ctypes.create_unicode_buffer(512)
```

*Full explanation with example and common mistakes: [[06 - Concepts/ctypes|ctypes]].*

### 5. Input validation

**What it is.** *Check first, act second.* Before a function presses a key, moves the cursor, deletes a file or starts a program, it checks that every argument makes sense. A wrong command then stops with a clear error message instead of doing something half-way or something unwanted. The checks use `isinstance(...)` and `raise TypeError(...)` / `raise ValueError(...)`.

**How this file uses it.** Before anything is done, the file checks its arguments and raises a clear error for a wrong one. The errors it can raise by itself are listed below.

- line 32: `TypeError` - app name must be text, got ...
- line 59: `TypeError` - app name must be text, got ...

*Full explanation with example and common mistakes: [[06 - Concepts/Input validation|Input validation]].*

### 6. The standalone file and its demo guard

**What it is.** Every project file ends with `if __name__ == "__main__":` followed by a small demo. Python sets the special name `__name__` to `"__main__"` only when the file is **run directly** (`python click.py`). When another program loads the file, `__name__` is the module's name and the block is skipped. So one file can be both a **library** (other code calls its functions) and a **runnable demo**.

**How this file uses it.** The file ends with a demo that runs only when you start the file directly. Because the file imports no other project file, it works alone.

```python
# line 68
if __name__ == "__main__":
    for q in ("explorer", "zzzzzz"):
        print(q, "->", is_running(q))
```

*Full explanation with example and common mistakes: [[06 - Concepts/Standalone file and demo guard|Standalone file and demo guard]].*

<!-- concepts:end -->

## Windows API and libraries used
- **Windows functions called** (through Python's built-in `ctypes`): `EnumWindows`, `GetWindowTextW`, `IsWindowVisible`
- **Third-party libraries:** `psutil`
- No network call is made by the code in this file.

## Errors it handles
Non-text raises TypeError; an empty name returns False (it used to match everything).

## How to call it
```python
if not pc.apps.is_running('spotify'):
    pc.apps.launch('spotify')
```

Names in [[04 - pc_control/pc_control|pc_control.py]]:

| Direct call | Guarded call with logging | Function in this file |
|---|---|---|
| `pc.apps.is_running(...)` | `pc.run("apps.is_running", ...)` | `is_running()` |
| `pc.apps.running_processes(...)` | `pc.run("apps.running_processes", ...)` | `running_processes()` |

## Run this file alone
```powershell
cd apps
python is_running.py
```
Most demos wait 3 seconds first, so you can click into a text box; the demo then uses the real mouse, keyboard or screen.

## Core code
```python
def running_processes(name):
    if not isinstance(name, str):
        raise TypeError("app name must be text, got %r" % (name,))
    wanted = normalize(without_exe(name))
    out = []
    for p in psutil.process_iter(["pid", "name"]):
        pname = p.info["name"] or ""
        if wanted and wanted in normalize(pname.rsplit(".", 1)[0]):
            out.append({"pid": p.info["pid"], "name": pname})
    return out

def is_running(name):
    if not isinstance(name, str):
        raise TypeError("app name must be text, got %r" % (name,))
    if not normalize(name):
        return False
    if running_processes(name):
        return True
    wanted = normalize(without_exe(name))
    return any(wanted in normalize(t) for t in window_titles())
```

> [!example]- Full code of is_running.py (70 lines)
> ```python
> """is_running.py - check whether an app is already running.
>
> Standalone file. Run it with:  python is_running.py
> Needs psutil (already installed: pip install psutil).
> is_running("chrome")   -> True / False
> running_processes("chrome")  -> [{'pid': 123, 'name': 'chrome.exe'}, ...]
> It looks at program names AND at the titles of open windows, so Store apps are found too.
> """
> import ctypes
> from ctypes import wintypes
>
> import psutil
>
> user32 = ctypes.windll.user32
> WNDENUMPROC = ctypes.WINFUNCTYPE(ctypes.c_bool, wintypes.HWND, wintypes.LPARAM)
> user32.EnumWindows.argtypes = [WNDENUMPROC, wintypes.LPARAM]
> user32.GetWindowTextW.argtypes = [wintypes.HWND, wintypes.LPWSTR, ctypes.c_int]
> user32.IsWindowVisible.argtypes = [wintypes.HWND]
>
>
> def normalize(text):
>     return "".join(c for c in text.lower() if c.isalnum())
>
>
> def without_exe(name):
>     name = name.strip()
>     return name[:-4] if name.lower().endswith(".exe") else name
>
>
> def running_processes(name):
>     if not isinstance(name, str):
>         raise TypeError("app name must be text, got %r" % (name,))
>     wanted = normalize(without_exe(name))
>     out = []
>     for p in psutil.process_iter(["pid", "name"]):
>         pname = p.info["name"] or ""
>         if wanted and wanted in normalize(pname.rsplit(".", 1)[0]):
>             out.append({"pid": p.info["pid"], "name": pname})
>     return out
>
>
> def window_titles():
>     titles = []
>
>     def callback(hwnd, lparam):
>         if user32.IsWindowVisible(hwnd):
>             buf = ctypes.create_unicode_buffer(512)
>             user32.GetWindowTextW(hwnd, buf, 512)
>             if buf.value:
>                 titles.append(buf.value)
>         return True
>
>     user32.EnumWindows(WNDENUMPROC(callback), 0)
>     return titles
>
>
> def is_running(name):
>     if not isinstance(name, str):
>         raise TypeError("app name must be text, got %r" % (name,))
>     if not normalize(name):
>         return False
>     if running_processes(name):
>         return True
>     wanted = normalize(without_exe(name))
>     return any(wanted in normalize(t) for t in window_titles())
>
>
> if __name__ == "__main__":
>     for q in ("explorer", "zzzzzz"):
>         print(q, "->", is_running(q))
> ```

## Tests
Checked by [[tests/test_apps|test_apps.py]], [[tests/test_open_app|test_open_app.py]], [[tests/test_pc_control|test_pc_control.py]]. See [[02 - Overview/Tests overview]].

## Related
- Same folder: [[apps/scan_apps]], [[apps/find_app]], [[apps/launch]], [[apps/kill]], [[apps/open_file]], [[apps/open_folder]], [[apps/open_url]]
- Folder overview: [[03 - Folder overviews/Folder - apps]] · Home: [[00 - MAIN INFO]]
