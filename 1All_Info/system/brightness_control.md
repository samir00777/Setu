---
title: "brightness_control.py"
aliases:
  - "brightness_control.py"
  - "brightness_control"
type: "code-file"
project-folder: "system"
path: "system/brightness_control.py"
source: "C:\\Users\\samir\\OneDrive\\Desktop\\BBT\\Voice-Controlled PC Assistant\\system\\brightness_control.py"
lines: 35
functions:
  - "get_brightness"
  - "set_brightness"
windows-api: []
libraries: []
tested-by:
  - "[[tests/test_system]]"
  - "[[tests/test_pc_control]]"
concepts:
  - "[[06 - Concepts/subprocess]]"
  - "[[06 - Concepts/Windows PowerShell]]"
  - "[[06 - Concepts/WMI brightness]]"
  - "[[06 - Concepts/Input validation]]"
  - "[[06 - Concepts/Standalone file and demo guard]]"
tags:
  - "voice-pc-assistant"
  - "code"
  - "folder/system"
---
# brightness_control.py

> Reads or sets the screen brightness (0-100) on laptop screens and monitors that support it.

Part of [[03 - Folder overviews/Folder - system|the system folder]] · Project path `system/brightness_control.py` · Python 3.11 · 35 lines · **standalone file**: it imports no other project file.

## What it does
Reads or sets the screen brightness (0-100) on laptop screens and monitors that support it.

## Functions
| Function | Signature | Meaning |
|---|---|---|
| `get_brightness` | `get_brightness()` | the brightness, or None if this screen cannot be controlled. |
| `set_brightness` | `set_brightness(percent)` | True on success. |

## How it works
Runs PowerShell and uses the WMI classes WmiMonitorBrightness (read) and WmiMonitorBrightnessMethods (WmiSetBrightness with a 32-bit Timeout and an 8-bit Brightness). The explicit types matter: an untyped value was rejected by WMI, which a test found and this code fixes. External monitors usually answer None.

<!-- concepts:start -->
## Concepts explained

> [!info] What this section is
> It explains, in plain language, every tool, library and Windows idea this file relies on. For each one you get **what it is**, then **exactly how this file uses it**, with the real lines of code. Longer versions with examples and common mistakes are in the concept notes (folder `06 - Concepts`).

**In this file:** [[06 - Concepts/subprocess|subprocess]] · [[06 - Concepts/Windows PowerShell|Windows PowerShell]] · [[06 - Concepts/WMI brightness|WMI (reading and setting screen brightness)]] · [[06 - Concepts/Input validation|Input validation]] · [[06 - Concepts/Standalone file and demo guard|The standalone file and its demo guard]]

### 1. subprocess

**What it is.** `subprocess` is the Python module for starting another program from your own program. Python launches the other program as a separate *process*, can wait for it to finish, and can collect what it printed (its *standard output*), what it complained about (its *standard error*) and a number saying how it ended (its *exit code*). It is how a Python file can use tools that Python itself does not have, such as Windows PowerShell or `shutdown.exe`.

**How this file uses it.** The helper `_powershell(command)` runs `subprocess.run(["powershell", "-NoProfile", "-Command", command], capture_output=True, text=True, timeout=30)`. `get_brightness` reads the first printed line (`CurrentBrightness`); `set_brightness` runs the `WmiSetBrightness` command and returns `True` when the exit code is 0.

**The call on line 12, explained** (`subprocess.run`):

| Part of the command | Meaning |
|---|---|
| `powershell` | the program to start: Windows PowerShell. |
| `-NoProfile` | do not load the user's PowerShell start-up script (faster, same on every PC). |
| `-Command` | the next argument is a PowerShell command to run. |
| `capture_output=True` | collect what the program prints (stdout) and its errors (stderr) in memory so Python can read them. |
| `text=True` | decode the output to text automatically. |
| `timeout=30` | stop waiting after this many seconds and raise `subprocess.TimeoutExpired`. |

*Full explanation with example and common mistakes: [[06 - Concepts/subprocess|subprocess]].*

### 2. Windows PowerShell

**What it is.** Windows PowerShell is the command-line program (`powershell.exe`) that ships with Windows. Python cannot reach some Windows features directly - the list of Start menu apps, screen brightness, Wi-Fi and Bluetooth switches, the built-in text reader (OCR) - but PowerShell can, because it can call the Windows Management and Windows Runtime interfaces. So these files start PowerShell with `subprocess`, give it a small command or script, and read back the text it prints.

**How this file uses it.** Reading: `(Get-CimInstance -Namespace root/WMI -ClassName WmiMonitorBrightness).CurrentBrightness`. Setting: `Get-CimInstance -Namespace root/WMI -ClassName WmiMonitorBrightnessMethods | Invoke-CimMethod -MethodName WmiSetBrightness -Arguments @{Timeout=[uint32]1; Brightness=[byte]N}`. The explicit `[uint32]` and `[byte]` types are essential: without them WMI answered with a type-mismatch error.

**In the code:**

```python
# line 11
def _powershell(command):

# line 12
    return subprocess.run(["powershell", "-NoProfile", "-Command", command],
                          capture_output=True, text=True, timeout=30)

# line 17
    run = _powershell("(Get-CimInstance -Namespace root/WMI -ClassName WmiMonitorBrightness).CurrentBrightness")
```

*Full explanation with example and common mistakes: [[06 - Concepts/Windows PowerShell|Windows PowerShell]].*

### 3. WMI (reading and setting screen brightness)

**What it is.** WMI (Windows Management Instrumentation, called through the PowerShell cmdlets `Get-CimInstance` / `Invoke-CimMethod`) is a Windows service that exposes hardware and system settings as named classes. For a laptop screen, the class `WmiMonitorBrightness` (namespace `root/WMI`) holds the current brightness, and the method `WmiSetBrightness` of `WmiMonitorBrightnessMethods` sets it.

**How this file uses it.** `get_brightness()` reads `CurrentBrightness` (first line of the output must be digits, otherwise `None` - for example on an external monitor). `set_brightness(percent)` clamps to 0-100 and calls `WmiSetBrightness` with explicitly typed arguments; it returns `True` when PowerShell's exit code is 0.

**In the code:**

```python
# line 17
    run = _powershell("(Get-CimInstance -Namespace root/WMI -ClassName WmiMonitorBrightness).CurrentBrightness")

# line 26
    run = _powershell(
        "Get-CimInstance -Namespace root/WMI -ClassName WmiMonitorBrightnessMethods | "
        "Invoke-CimMethod -MethodName WmiSetBrightness "
        "-Arguments @{Timeout=[uint32]1; Brightness=[byte]%d}" % percent
    )
```

*Full explanation with example and common mistakes: [[06 - Concepts/WMI brightness|WMI brightness]].*

### 4. Input validation

**What it is.** *Check first, act second.* Before a function presses a key, moves the cursor, deletes a file or starts a program, it checks that every argument makes sense. A wrong command then stops with a clear error message instead of doing something half-way or something unwanted. The checks use `isinstance(...)` and `raise TypeError(...)` / `raise ValueError(...)`.

**How this file uses it.** Before anything is done, the file checks its arguments and raises a clear error for a wrong one. The errors it can raise by itself are listed below.

- line 24: `TypeError` - percent must be a number, got ...

*Full explanation with example and common mistakes: [[06 - Concepts/Input validation|Input validation]].*

### 5. The standalone file and its demo guard

**What it is.** Every project file ends with `if __name__ == "__main__":` followed by a small demo. Python sets the special name `__name__` to `"__main__"` only when the file is **run directly** (`python click.py`). When another program loads the file, `__name__` is the module's name and the block is skipped. So one file can be both a **library** (other code calls its functions) and a **runnable demo**.

**How this file uses it.** The file ends with a demo that runs only when you start the file directly. Because the file imports no other project file, it works alone.

```python
# line 34
if __name__ == "__main__":
    print("brightness:", get_brightness())
```

*Full explanation with example and common mistakes: [[06 - Concepts/Standalone file and demo guard|Standalone file and demo guard]].*

<!-- concepts:end -->

## Windows API and libraries used
- **Programs it runs:** Windows PowerShell
- No network call is made by the code in this file.

## Errors it handles
Non-numbers raise TypeError; values are clamped to 0-100; a failing command returns False.

## How to call it
```python
print(pc.system.get_brightness())
pc.system.set_brightness(60)
```

Names in [[04 - pc_control/pc_control|pc_control.py]]:

| Direct call | Guarded call with logging | Function in this file |
|---|---|---|
| `pc.system.get_brightness(...)` | `pc.run("system.get_brightness", ...)` | `get_brightness()` |
| `pc.system.set_brightness(...)` | `pc.run("system.set_brightness", ...)` | `set_brightness()` |

## Run this file alone
```powershell
cd system
python brightness_control.py
```
Most demos wait 3 seconds first, so you can click into a text box; the demo then uses the real mouse, keyboard or screen.

## Core code
```python
def get_brightness():
    run = _powershell("(Get-CimInstance -Namespace root/WMI -ClassName WmiMonitorBrightness).CurrentBrightness")
    text = run.stdout.strip().splitlines()
    return int(text[0]) if text and text[0].isdigit() else None

def set_brightness(percent):
    if isinstance(percent, bool) or not isinstance(percent, (int, float)) or percent != percent:
        raise TypeError("percent must be a number, got %r" % (percent,))
    percent = max(0, min(100, int(percent)))
    run = _powershell(
        "Get-CimInstance -Namespace root/WMI -ClassName WmiMonitorBrightnessMethods | "
        "Invoke-CimMethod -MethodName WmiSetBrightness "
        "-Arguments @{Timeout=[uint32]1; Brightness=[byte]%d}" % percent
    )
    return run.returncode == 0
```

> [!example]- Full code of brightness_control.py (35 lines)
> ```python
> """brightness_control.py - read or set the screen brightness (0-100).
>
> Standalone file. Run it with:  python brightness_control.py
> Works on laptop screens and monitors that support it. Needs only Windows PowerShell.
> get_brightness()    -> current brightness, or None if this screen cannot be controlled
> set_brightness(50)  -> sets it; returns True on success
> """
> import subprocess
>
>
> def _powershell(command):
>     return subprocess.run(["powershell", "-NoProfile", "-Command", command],
>                           capture_output=True, text=True, timeout=30)
>
>
> def get_brightness():
>     run = _powershell("(Get-CimInstance -Namespace root/WMI -ClassName WmiMonitorBrightness).CurrentBrightness")
>     text = run.stdout.strip().splitlines()
>     return int(text[0]) if text and text[0].isdigit() else None
>
>
> def set_brightness(percent):
>     if isinstance(percent, bool) or not isinstance(percent, (int, float)) or percent != percent:
>         raise TypeError("percent must be a number, got %r" % (percent,))
>     percent = max(0, min(100, int(percent)))
>     run = _powershell(
>         "Get-CimInstance -Namespace root/WMI -ClassName WmiMonitorBrightnessMethods | "
>         "Invoke-CimMethod -MethodName WmiSetBrightness "
>         "-Arguments @{Timeout=[uint32]1; Brightness=[byte]%d}" % percent
>     )
>     return run.returncode == 0
>
>
> if __name__ == "__main__":
>     print("brightness:", get_brightness())
> ```

## Tests
Checked by [[tests/test_system|test_system.py]], [[tests/test_pc_control|test_pc_control.py]]. See [[02 - Overview/Tests overview]].

## Related
- Same folder: [[system/get_volume]], [[system/set_volume]], [[system/mute_volume]], [[system/lock_pc]], [[system/sleep_pc]], [[system/shutdown_pc]], [[system/restart_pc]], [[system/wifi_control]], [[system/bluetooth_control]], [[system/battery_status]], [[system/screenshot_save]]
- Folder overview: [[03 - Folder overviews/Folder - system]] · Home: [[00 - MAIN INFO]]
