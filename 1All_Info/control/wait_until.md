---
title: "wait_until.py"
aliases:
  - "wait_until.py"
  - "wait_until"
type: "code-file"
project-folder: "control"
path: "control/wait_until.py"
source: "C:\\Users\\samir\\OneDrive\\Desktop\\BBT\\Voice-Controlled PC Assistant\\control\\wait_until.py"
lines: 28
functions:
  - "wait_until"
windows-api: []
libraries: []
tested-by:
  - "[[tests/test_control]]"
  - "[[tests/test_pc_control]]"
concepts:
  - "[[06 - Concepts/os module and paths]]"
  - "[[06 - Concepts/time - pausing and polling]]"
  - "[[06 - Concepts/Input validation]]"
  - "[[06 - Concepts/Standalone file and demo guard]]"
tags:
  - "voice-pc-assistant"
  - "code"
  - "folder/control"
---
# wait_until.py

> Keeps checking a condition until it becomes true.

Part of [[03 - Folder overviews/Folder - control|the control folder]] · Project path `control/wait_until.py` · Python 3.11 · 28 lines · **standalone file**: it imports no other project file.

## What it does
Keeps checking a condition until it becomes true.

## Functions
| Function | Signature | Meaning |
|---|---|---|
| `wait_until` | `wait_until(condition, timeout=10, interval=0.3)` | the condition's value, or None on timeout. |

## How it works
Calls the condition function, returns its value as soon as it is truthy, otherwise sleeps `interval` and tries again until the timeout. Returns whatever the condition returned (True, a path, a dict...).

<!-- concepts:start -->
## Concepts explained

> [!info] What this section is
> It explains, in plain language, every tool, library and Windows idea this file relies on. For each one you get **what it is**, then **exactly how this file uses it**, with the real lines of code. Longer versions with examples and common mistakes are in the concept notes (folder `06 - Concepts`).

**In this file:** [[06 - Concepts/os module and paths|os and os.path (files and folders)]] · [[06 - Concepts/time - pausing and polling|time: pausing and polling]] · [[06 - Concepts/Input validation|Input validation]] · [[06 - Concepts/Standalone file and demo guard|The standalone file and its demo guard]]

### 1. os and os.path (files and folders)

**What it is.** The `os` module talks to the operating system about files, folders and processes. `os.path` builds and checks file paths. The project uses it to create folders, walk through a folder tree, open a file with its default program, test whether a path exists, expand `~` to your user folder, and remove temporary files.

**How this file uses it.** Functions used in this file: `os.path.exists`.

| Function | What it does |
|---|---|
| `os.path.exists` | True if the path exists. |

*Full explanation with example and common mistakes: [[06 - Concepts/os module and paths|os module and paths]].*

### 2. time: pausing and polling

**What it is.** `time.sleep(seconds)` pauses the program, and `time.time()` reads the clock. Together they make two patterns used all over this project: a **short pause** so another program has time to react (for example 0.05 s after moving the cursor), and **polling** - checking something again and again until it is true or a deadline passes (for example waiting for a window to open).

**How this file uses it.** The polling pattern: `end = time.time() + timeout`; each round calls the condition, returns its value if it is truthy, returns `None` once the deadline has passed, and otherwise sleeps `interval` (0.3 s by default). The demo waits for a condition that becomes true after 2 seconds.

**In the code:**

```python
# line 16
    end = time.time() + timeout

# line 21
        if time.time() >= end:

# line 23
        time.sleep(interval)

# line 27
    start = time.time()

# line 28
    print("result:", wait_until(lambda: time.time() - start > 2, timeout=5))
```

*Full explanation with example and common mistakes: [[06 - Concepts/time - pausing and polling|time - pausing and polling]].*

### 3. Input validation

**What it is.** *Check first, act second.* Before a function presses a key, moves the cursor, deletes a file or starts a program, it checks that every argument makes sense. A wrong command then stops with a clear error message instead of doing something half-way or something unwanted. The checks use `isinstance(...)` and `raise TypeError(...)` / `raise ValueError(...)`.

**How this file uses it.** Before anything is done, the file checks its arguments and raises a clear error for a wrong one. The errors it can raise by itself are listed below.

- line 13: `TypeError` - condition must be a function
- line 15: `ValueError` - timeout cannot be negative

*Full explanation with example and common mistakes: [[06 - Concepts/Input validation|Input validation]].*

### 4. The standalone file and its demo guard

**What it is.** Every project file ends with `if __name__ == "__main__":` followed by a small demo. Python sets the special name `__name__` to `"__main__"` only when the file is **run directly** (`python click.py`). When another program loads the file, `__name__` is the module's name and the block is skipped. So one file can be both a **library** (other code calls its functions) and a **runnable demo**.

**How this file uses it.** The file ends with a demo that runs only when you start the file directly. Because the file imports no other project file, it works alone.

```python
# line 26
if __name__ == "__main__":
    start = time.time()
    print("result:", wait_until(lambda: time.time() - start > 2, timeout=5))
```

*Full explanation with example and common mistakes: [[06 - Concepts/Standalone file and demo guard|Standalone file and demo guard]].*

<!-- concepts:end -->

## Windows API and libraries used
- Only the Python 3.11 standard library; no Windows API call and no third-party library.
- No network call is made by the code in this file.

## Errors it handles
A condition that is not a function raises TypeError; a negative timeout raises ValueError; an error raised inside the condition is not hidden.

## How to call it
```python
pc.control.wait_until(lambda: os.path.exists('done.txt'), timeout=30)
```

Names in [[04 - pc_control/pc_control|pc_control.py]]:

| Direct call | Guarded call with logging | Function in this file |
|---|---|---|
| `pc.control.wait_until(...)` | `pc.run("control.wait_until", ...)` | `wait_until()` |

## Run this file alone
```powershell
cd control
python wait_until.py
```
Most demos wait 3 seconds first, so you can click into a text box; the demo then uses the real mouse, keyboard or screen.

## Core code
```python
def wait_until(condition, timeout=10, interval=0.3):
    if not callable(condition):
        raise TypeError("condition must be a function")
    if timeout < 0:
        raise ValueError("timeout cannot be negative")
    end = time.time() + timeout
    while True:
        value = condition()
        if value:
            return value
        if time.time() >= end:
            return None
        time.sleep(interval)
```

> [!example]- Full code of wait_until.py (28 lines)
> ```python
> """wait_until.py - keep checking a condition until it becomes true.
>
> Standalone file. Run it with:  python wait_until.py
> wait_until(lambda: os.path.exists("done.txt"), timeout=30)
> Returns the condition's value (True or whatever it returned) or None if `timeout` runs out.
> Options: interval=0.3 (seconds between checks).
> """
> import time
>
>
> def wait_until(condition, timeout=10, interval=0.3):
>     if not callable(condition):
>         raise TypeError("condition must be a function")
>     if timeout < 0:
>         raise ValueError("timeout cannot be negative")
>     end = time.time() + timeout
>     while True:
>         value = condition()
>         if value:
>             return value
>         if time.time() >= end:
>             return None
>         time.sleep(interval)
>
>
> if __name__ == "__main__":
>     start = time.time()
>     print("result:", wait_until(lambda: time.time() - start > 2, timeout=5))
> ```

## Tests
Checked by [[tests/test_control|test_control.py]], [[tests/test_pc_control|test_pc_control.py]]. See [[02 - Overview/Tests overview]].

## Related
- [[control/wait]] - a plain pause
- [[screen/wait_for_text]] - an example condition
- Same folder: [[control/wait]], [[control/retry]], [[control/kill_switch]], [[control/action_log]], [[control/safe_mode]]
- Folder overview: [[03 - Folder overviews/Folder - control]] · Home: [[00 - MAIN INFO]]
