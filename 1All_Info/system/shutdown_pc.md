---
title: "shutdown_pc.py"
aliases:
  - "shutdown_pc.py"
  - "shutdown_pc"
type: "code-file"
project-folder: "system"
path: "system/shutdown_pc.py"
source: "C:\\Users\\samir\\OneDrive\\Desktop\\BBT\\Voice-Controlled PC Assistant\\system\\shutdown_pc.py"
lines: 24
functions:
  - "shutdown_pc"
  - "cancel_shutdown"
windows-api: []
libraries: []
tested-by:
  - "[[tests/test_system]]"
  - "[[tests/test_pc_control]]"
concepts:
  - "[[06 - Concepts/subprocess]]"
  - "[[06 - Concepts/Power commands]]"
  - "[[06 - Concepts/Input validation]]"
  - "[[06 - Concepts/Standalone file and demo guard]]"
tags:
  - "voice-pc-assistant"
  - "code"
  - "folder/system"
---
# shutdown_pc.py

> Shuts the computer down after a delay, and cancels it.

Part of [[03 - Folder overviews/Folder - system|the system folder]] · Project path `system/shutdown_pc.py` · Python 3.11 · 24 lines · **standalone file**: it imports no other project file.

## What it does
Shuts the computer down after a delay, and cancels it.

## Functions
| Function | Signature | Meaning |
|---|---|---|
| `shutdown_pc` | `shutdown_pc(delay=30)` | schedules a shutdown. |
| `cancel_shutdown` | `cancel_shutdown()` | stops a scheduled shutdown. |

## How it works
Runs the Windows command `shutdown /s /t <seconds>`; `shutdown /a` aborts it. The 30-second default leaves time to cancel. The delay must be between 0 and 315360000 seconds (10 years). Dangerous: unsaved work is lost.

<!-- concepts:start -->
## Concepts explained

> [!info] What this section is
> It explains, in plain language, every tool, library and Windows idea this file relies on. For each one you get **what it is**, then **exactly how this file uses it**, with the real lines of code. Longer versions with examples and common mistakes are in the concept notes (folder `06 - Concepts`).

**In this file:** [[06 - Concepts/subprocess|subprocess]] · [[06 - Concepts/Power commands|Power commands: lock, sleep, shutdown, restart]] · [[06 - Concepts/Input validation|Input validation]] · [[06 - Concepts/Standalone file and demo guard|The standalone file and its demo guard]]

### 1. subprocess

**What it is.** `subprocess` is the Python module for starting another program from your own program. Python launches the other program as a separate *process*, can wait for it to finish, and can collect what it printed (its *standard output*), what it complained about (its *standard error*) and a number saying how it ended (its *exit code*). It is how a Python file can use tools that Python itself does not have, such as Windows PowerShell or `shutdown.exe`.

**How this file uses it.** `subprocess.run(["shutdown", "/s", "/t", str(int(delay))], check=True)` starts Windows' own `shutdown.exe` to schedule a shutdown. `check=True` makes a failing command raise `CalledProcessError`. `cancel_shutdown` runs `subprocess.run(["shutdown", "/a"])` to abort it (no `check`, because there may be nothing to abort).

**The call on line 16, explained** (`subprocess.run`):

| Part of the command | Meaning |
|---|---|
| `shutdown` | the Windows program `shutdown.exe`. |
| `/s` | shut down. |
| `/t` | wait this many seconds first. |
| `check=True` | raise `subprocess.CalledProcessError` if the program ends with a non-zero exit code. |

**The call on line 20, explained** (`subprocess.run`):

| Part of the command | Meaning |
|---|---|
| `shutdown` | the Windows program `shutdown.exe`. |
| `/a` | abort a scheduled shutdown. |

*Full explanation with example and common mistakes: [[06 - Concepts/subprocess|subprocess]].*

### 2. Power commands: lock, sleep, shutdown, restart

**What it is.** Four different Windows mechanisms are used. **Lock:** `user32.LockWorkStation()`. **Sleep:** `powrprof.SetSuspendState(0, 0, 0)` (the first 0 means sleep; a 1 would hibernate). **Shutdown and restart:** the program `shutdown.exe`, started with `subprocess`: `shutdown /s /t 60` (shut down in 60 seconds), `shutdown /r /t 60` (restart), and `shutdown /a` (abort a scheduled shutdown).

**How this file uses it.** The delay is validated (0 to 315,360,000 seconds; a number, not a bool or NaN) and passed to `shutdown /s /t <seconds>`. The default of 30 s leaves time to run `cancel_shutdown()` (`shutdown /a`).

**In the code:**

```python
# line 16
    subprocess.run(["shutdown", "/s", "/t", str(int(delay))], check=True)

# line 20
    subprocess.run(["shutdown", "/a"])
```

*Full explanation with example and common mistakes: [[06 - Concepts/Power commands|Power commands]].*

### 3. Input validation

**What it is.** *Check first, act second.* Before a function presses a key, moves the cursor, deletes a file or starts a program, it checks that every argument makes sense. A wrong command then stops with a clear error message instead of doing something half-way or something unwanted. The checks use `isinstance(...)` and `raise TypeError(...)` / `raise ValueError(...)`.

**How this file uses it.** Before anything is done, the file checks its arguments and raises a clear error for a wrong one. The errors it can raise by itself are listed below.

- line 13: `TypeError` - delay must be a number of seconds, got ...
- line 15: `ValueError` - delay must be between 0 and 315360000 seconds, got ...

*Full explanation with example and common mistakes: [[06 - Concepts/Input validation|Input validation]].*

### 4. The standalone file and its demo guard

**What it is.** Every project file ends with `if __name__ == "__main__":` followed by a small demo. Python sets the special name `__name__` to `"__main__"` only when the file is **run directly** (`python click.py`). When another program loads the file, `__name__` is the module's name and the block is skipped. So one file can be both a **library** (other code calls its functions) and a **runnable demo**.

**How this file uses it.** The file ends with a demo that runs only when you start the file directly. Because the file imports no other project file, it works alone.

```python
# line 23
if __name__ == "__main__":
    print("example: shutdown_pc(60)  then  cancel_shutdown()")
```

*Full explanation with example and common mistakes: [[06 - Concepts/Standalone file and demo guard|Standalone file and demo guard]].*

<!-- concepts:end -->

## Windows API and libraries used
- **Programs it runs:** shutdown.exe
- No network call is made by the code in this file.

## Errors it handles
A delay that is not a number raises TypeError; outside the range raises ValueError and nothing is scheduled. In pc.run() the action asks for confirmation first.

## How to call it
```python
pc.run('system.shutdown_pc', 60)    # asks yes/no
pc.system.cancel_shutdown()
```

Names in [[04 - pc_control/pc_control|pc_control.py]]:

| Direct call | Guarded call with logging | Function in this file |
|---|---|---|
| `pc.system.shutdown_pc(...)` | `pc.run("system.shutdown_pc", ...)` | `shutdown_pc()` |
| `pc.system.cancel_shutdown(...)` | `pc.run("system.cancel_shutdown", ...)` | `cancel_shutdown()` |

> [!warning] `shutdown_pc` is a **dangerous** action: through `pc.run()` it asks for a clear *yes* before it runs, and with nobody to answer it is refused.

## Run this file alone
```powershell
cd system
python shutdown_pc.py
```
Running this file only prints an example; it does not shut anything down.

## Core code
```python
def shutdown_pc(delay=30):
    if isinstance(delay, bool) or not isinstance(delay, (int, float)) or delay != delay:
        raise TypeError("delay must be a number of seconds, got %r" % (delay,))
    if not 0 <= delay <= 315360000:
        raise ValueError("delay must be between 0 and 315360000 seconds, got %r" % (delay,))
    subprocess.run(["shutdown", "/s", "/t", str(int(delay))], check=True)

def cancel_shutdown():
    subprocess.run(["shutdown", "/a"])
```

> [!example]- Full code of shutdown_pc.py (24 lines)
> ```python
> """shutdown_pc.py - shut the computer down after a delay, and cancel it.
>
> Standalone file. Run it with:  python shutdown_pc.py   (it only shows the example)
> shutdown_pc(60)     -> the PC shuts down in 60 seconds (default 30)
> cancel_shutdown()   -> stops a shutdown that was scheduled
> DANGEROUS: unsaved work is lost. Ask the user to confirm before calling it.
> """
> import subprocess
>
>
> def shutdown_pc(delay=30):
>     if isinstance(delay, bool) or not isinstance(delay, (int, float)) or delay != delay:
>         raise TypeError("delay must be a number of seconds, got %r" % (delay,))
>     if not 0 <= delay <= 315360000:
>         raise ValueError("delay must be between 0 and 315360000 seconds, got %r" % (delay,))
>     subprocess.run(["shutdown", "/s", "/t", str(int(delay))], check=True)
>
>
> def cancel_shutdown():
>     subprocess.run(["shutdown", "/a"])
>
>
> if __name__ == "__main__":
>     print("example: shutdown_pc(60)  then  cancel_shutdown()")
> ```

## Tests
Checked by [[tests/test_system|test_system.py]], [[tests/test_pc_control|test_pc_control.py]]. See [[02 - Overview/Tests overview]].

## Related
- [[control/safe_mode]] - dangerous: asks first through run()
- Same folder: [[system/get_volume]], [[system/set_volume]], [[system/mute_volume]], [[system/brightness_control]], [[system/lock_pc]], [[system/sleep_pc]], [[system/restart_pc]], [[system/wifi_control]], [[system/bluetooth_control]], [[system/battery_status]], [[system/screenshot_save]]
- Folder overview: [[03 - Folder overviews/Folder - system]] · Home: [[00 - MAIN INFO]]
