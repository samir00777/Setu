---
title: "sleep_pc.py"
aliases:
  - "sleep_pc.py"
  - "sleep_pc"
type: "code-file"
project-folder: "system"
path: "system/sleep_pc.py"
source: "C:\\Users\\samir\\OneDrive\\Desktop\\BBT\\Voice-Controlled PC Assistant\\system\\sleep_pc.py"
lines: 14
functions:
  - "sleep_pc"
windows-api:
  - "SetSuspendState"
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
# sleep_pc.py

> Puts the computer to sleep.

Part of [[03 - Folder overviews/Folder - system|the system folder]] · Project path `system/sleep_pc.py` · Python 3.11 · 14 lines · **standalone file**: it imports no other project file.

## What it does
Puts the computer to sleep.

## Functions
| Function | Signature | Meaning |
|---|---|---|
| `sleep_pc` | `sleep_pc()` | sleep_pc() |

## How it works
Calls SetSuspendState(0, 0, 0) from powrprof.dll. The first 0 means sleep (a 1 would hibernate).

<!-- concepts:start -->
## Concepts explained

> [!info] What this section is
> It explains, in plain language, every tool, library and Windows idea this file relies on. For each one you get **what it is**, then **exactly how this file uses it**, with the real lines of code. Longer versions with examples and common mistakes are in the concept notes (folder `06 - Concepts`).

**In this file:** [[06 - Concepts/Power commands|Power commands: lock, sleep, shutdown, restart]] · [[06 - Concepts/Windows API|The Windows API (user32, kernel32, gdi32 ...)]] · [[06 - Concepts/ctypes|ctypes (calling Windows from Python)]] · [[06 - Concepts/Standalone file and demo guard|The standalone file and its demo guard]]

### 1. Power commands: lock, sleep, shutdown, restart

**What it is.** Four different Windows mechanisms are used. **Lock:** `user32.LockWorkStation()`. **Sleep:** `powrprof.SetSuspendState(0, 0, 0)` (the first 0 means sleep; a 1 would hibernate). **Shutdown and restart:** the program `shutdown.exe`, started with `subprocess`: `shutdown /s /t 60` (shut down in 60 seconds), `shutdown /r /t 60` (restart), and `shutdown /a` (abort a scheduled shutdown).

**How this file uses it.** `ctypes.windll.powrprof.SetSuspendState(0, 0, 0)`: the first argument `0` means *sleep* (a `1` would hibernate), the other two are *force* and *disable wake events*, both off.

**In the code:**

```python
# line 9
    # SetSuspendState(hibernate=False, force=False, wakeup_events_disabled=False)

# line 10
    ctypes.windll.powrprof.SetSuspendState(0, 0, 0)
```

*Full explanation with example and common mistakes: [[06 - Concepts/Power commands|Power commands]].*

### 2. The Windows API (user32, kernel32, gdi32 ...)

**What it is.** The *Windows API* (also called Win32) is the set of thousands of functions Windows offers to programs: open windows, read keys, draw pixels, query processes, change power state. They live in system libraries. This project calls only the handful it needs, always through `ctypes`, and every call is explained in the table of each file.

**How this file uses it.** This file calls the Windows functions listed below (libraries: `powrprof`). Each call goes through `ctypes`; the table says what every function does.

| Windows function | Library | What it does |
|---|---|---|
| `SetSuspendState` | powrprof | Puts the computer to sleep (first argument 0) or hibernate (1). |

*Full explanation with example and common mistakes: [[06 - Concepts/Windows API|Windows API]].*

### 3. ctypes (calling Windows from Python)

**What it is.** `ctypes` lets Python call functions that live in Windows' own system libraries (DLL files such as `user32.dll`) without installing anything. `ctypes.windll.user32` loads `user32.dll`; after that `user32.SetCursorPos(100, 200)` is an ordinary-looking Python call that moves the real cursor. This is how the mouse, keyboard, window, clipboard and screen files work.

**How this file uses it.** The file loads `powrprof` with `ctypes.windll` and calls its functions like Python functions.

**In the code:**

```python
# line 10
    ctypes.windll.powrprof.SetSuspendState(0, 0, 0)
```

*Full explanation with example and common mistakes: [[06 - Concepts/ctypes|ctypes]].*

### 4. The standalone file and its demo guard

**What it is.** Every project file ends with `if __name__ == "__main__":` followed by a small demo. Python sets the special name `__name__` to `"__main__"` only when the file is **run directly** (`python click.py`). When another program loads the file, `__name__` is the module's name and the block is skipped. So one file can be both a **library** (other code calls its functions) and a **runnable demo**.

**How this file uses it.** The file ends with a demo that runs only when you start the file directly. Because the file imports no other project file, it works alone.

```python
# line 13
if __name__ == "__main__":
    sleep_pc()
```

*Full explanation with example and common mistakes: [[06 - Concepts/Standalone file and demo guard|Standalone file and demo guard]].*

<!-- concepts:end -->

## Windows API and libraries used
- **Windows functions called** (through Python's built-in `ctypes`): `SetSuspendState`
- No network call is made by the code in this file.

## Errors it handles
None.

## How to call it
```python
pc.system.sleep_pc()   # sleeps immediately
```

Names in [[04 - pc_control/pc_control|pc_control.py]]:

| Direct call | Guarded call with logging | Function in this file |
|---|---|---|
| `pc.system.sleep_pc(...)` | `pc.run("system.sleep_pc", ...)` | `sleep_pc()` |

## Run this file alone
```powershell
cd system
python sleep_pc.py
```
Running this file puts your PC to sleep immediately.

## Core code
```python
def sleep_pc():
    # SetSuspendState(hibernate=False, force=False, wakeup_events_disabled=False)
    ctypes.windll.powrprof.SetSuspendState(0, 0, 0)
```

> [!example]- Full code of sleep_pc.py (14 lines)
> ```python
> """sleep_pc.py - put the computer to sleep.
>
> Standalone file. Run it with:  python sleep_pc.py   (it sleeps your PC right away!)
> """
> import ctypes
>
>
> def sleep_pc():
>     # SetSuspendState(hibernate=False, force=False, wakeup_events_disabled=False)
>     ctypes.windll.powrprof.SetSuspendState(0, 0, 0)
>
>
> if __name__ == "__main__":
>     sleep_pc()
> ```

## Tests
Checked by [[tests/test_system|test_system.py]], [[tests/test_pc_control|test_pc_control.py]]. See [[02 - Overview/Tests overview]].

## Related
- Same folder: [[system/get_volume]], [[system/set_volume]], [[system/mute_volume]], [[system/brightness_control]], [[system/lock_pc]], [[system/shutdown_pc]], [[system/restart_pc]], [[system/wifi_control]], [[system/bluetooth_control]], [[system/battery_status]], [[system/screenshot_save]]
- Folder overview: [[03 - Folder overviews/Folder - system]] · Home: [[00 - MAIN INFO]]
