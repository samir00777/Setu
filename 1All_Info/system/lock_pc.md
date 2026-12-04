---
title: "lock_pc.py"
aliases:
  - "lock_pc.py"
  - "lock_pc"
type: "code-file"
project-folder: "system"
path: "system/lock_pc.py"
source: "C:\\Users\\samir\\OneDrive\\Desktop\\BBT\\Voice-Controlled PC Assistant\\system\\lock_pc.py"
lines: 13
functions:
  - "lock_pc"
windows-api:
  - "LockWorkStation"
libraries: []
tested-by:
  - "[[tests/test_system]]"
  - "[[tests/test_pc_control]]"
concepts:
  - "[[06 - Concepts/Power commands]]"
  - "[[06 - Concepts/Windows API]]"
  - "[[06 - Concepts/ctypes]]"
  - "[[06 - Concepts/Standalone file and demo guard]]"
tags:
  - "voice-pc-assistant"
  - "code"
  - "folder/system"
---
# lock_pc.py

> Locks the computer (like Win+L).

Part of [[03 - Folder overviews/Folder - system|the system folder]] · Project path `system/lock_pc.py` · Python 3.11 · 13 lines · **standalone file**: it imports no other project file.

## What it does
Locks the computer (like Win+L).

## Functions
| Function | Signature | Meaning |
|---|---|---|
| `lock_pc` | `lock_pc()` | lock_pc() |

## How it works
Calls the Windows function LockWorkStation.

<!-- concepts:start -->
## Concepts explained

> [!info] What this section is
> It explains, in plain language, every tool, library and Windows idea this file relies on. For each one you get **what it is**, then **exactly how this file uses it**, with the real lines of code. Longer versions with examples and common mistakes are in the concept notes (folder `06 - Concepts`).

**In this file:** [[06 - Concepts/Power commands|Power commands: lock, sleep, shutdown, restart]] · [[06 - Concepts/Windows API|The Windows API (user32, kernel32, gdi32 ...)]] · [[06 - Concepts/ctypes|ctypes (calling Windows from Python)]] · [[06 - Concepts/Standalone file and demo guard|The standalone file and its demo guard]]

### 1. Power commands: lock, sleep, shutdown, restart

**What it is.** Four different Windows mechanisms are used. **Lock:** `user32.LockWorkStation()`. **Sleep:** `powrprof.SetSuspendState(0, 0, 0)` (the first 0 means sleep; a 1 would hibernate). **Shutdown and restart:** the program `shutdown.exe`, started with `subprocess`: `shutdown /s /t 60` (shut down in 60 seconds), `shutdown /r /t 60` (restart), and `shutdown /a` (abort a scheduled shutdown).

**How this file uses it.** `ctypes.windll.user32.LockWorkStation()` - one call, no arguments. The PC locks at once, like pressing Win+L.

**In the code:**

```python
# line 9
    ctypes.windll.user32.LockWorkStation()
```

*Full explanation with example and common mistakes: [[06 - Concepts/Power commands|Power commands]].*

### 2. The Windows API (user32, kernel32, gdi32 ...)

**What it is.** The *Windows API* (also called Win32) is the set of thousands of functions Windows offers to programs: open windows, read keys, draw pixels, query processes, change power state. They live in system libraries. This project calls only the handful it needs, always through `ctypes`, and every call is explained in the table of each file.

**How this file uses it.** This file calls the Windows functions listed below (libraries: `user32`). Each call goes through `ctypes`; the table says what every function does.

| Windows function | Library | What it does |
|---|---|---|
| `LockWorkStation` | user32 | Locks the computer, like Win+L. |

*Full explanation with example and common mistakes: [[06 - Concepts/Windows API|Windows API]].*

### 3. ctypes (calling Windows from Python)

**What it is.** `ctypes` lets Python call functions that live in Windows' own system libraries (DLL files such as `user32.dll`) without installing anything. `ctypes.windll.user32` loads `user32.dll`; after that `user32.SetCursorPos(100, 200)` is an ordinary-looking Python call that moves the real cursor. This is how the mouse, keyboard, window, clipboard and screen files work.

**How this file uses it.** The file loads `user32` with `ctypes.windll` and calls its functions like Python functions.

**In the code:**

```python
# line 9
    ctypes.windll.user32.LockWorkStation()
```

*Full explanation with example and common mistakes: [[06 - Concepts/ctypes|ctypes]].*

### 4. The standalone file and its demo guard

**What it is.** Every project file ends with `if __name__ == "__main__":` followed by a small demo. Python sets the special name `__name__` to `"__main__"` only when the file is **run directly** (`python click.py`). When another program loads the file, `__name__` is the module's name and the block is skipped. So one file can be both a **library** (other code calls its functions) and a **runnable demo**.

**How this file uses it.** The file ends with a demo that runs only when you start the file directly. Because the file imports no other project file, it works alone.

```python
# line 12
if __name__ == "__main__":
    lock_pc()
```

*Full explanation with example and common mistakes: [[06 - Concepts/Standalone file and demo guard|Standalone file and demo guard]].*

<!-- concepts:end -->

## Windows API and libraries used
- **Windows functions called** (through Python's built-in `ctypes`): `LockWorkStation`
- No network call is made by the code in this file.

## Errors it handles
None.

## How to call it
```python
pc.system.lock_pc()   # locks immediately
```

Names in [[04 - pc_control/pc_control|pc_control.py]]:

| Direct call | Guarded call with logging | Function in this file |
|---|---|---|
| `pc.system.lock_pc(...)` | `pc.run("system.lock_pc", ...)` | `lock_pc()` |

## Run this file alone
```powershell
cd system
python lock_pc.py
```
Running this file locks your PC immediately.

## Core code
```python
def lock_pc():
    ctypes.windll.user32.LockWorkStation()
```

> [!example]- Full code of lock_pc.py (13 lines)
> ```python
> """lock_pc.py - lock the computer (like Win+L).
>
> Standalone file. Run it with:  python lock_pc.py   (it locks your PC right away!)
> """
> import ctypes
>
>
> def lock_pc():
>     ctypes.windll.user32.LockWorkStation()
>
>
> if __name__ == "__main__":
>     lock_pc()
> ```

## Tests
Checked by [[tests/test_system|test_system.py]], [[tests/test_pc_control|test_pc_control.py]]. See [[02 - Overview/Tests overview]].

## Related
- Same folder: [[system/get_volume]], [[system/set_volume]], [[system/mute_volume]], [[system/brightness_control]], [[system/sleep_pc]], [[system/shutdown_pc]], [[system/restart_pc]], [[system/wifi_control]], [[system/bluetooth_control]], [[system/battery_status]], [[system/screenshot_save]]
- Folder overview: [[03 - Folder overviews/Folder - system]] · Home: [[00 - MAIN INFO]]
