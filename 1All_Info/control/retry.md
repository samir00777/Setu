---
title: "retry.py"
aliases:
  - "retry.py"
  - "retry"
type: "code-file"
project-folder: "control"
path: "control/retry.py"
source: "C:\\Users\\samir\\OneDrive\\Desktop\\BBT\\Voice-Controlled PC Assistant\\control\\retry.py"
lines: 39
functions:
  - "retry"
windows-api: []
libraries: []
tested-by:
  - "[[tests/test_control]]"
  - "[[tests/test_pc_control]]"
concepts:
  - "[[06 - Concepts/time - pausing and polling]]"
  - "[[06 - Concepts/Input validation]]"
  - "[[06 - Concepts/Standalone file and demo guard]]"
tags:
  - "voice-pc-assistant"
  - "code"
  - "folder/control"
---
# retry.py

> Runs an action again if it fails.

Part of [[03 - Folder overviews/Folder - control|the control folder]] · Project path `control/retry.py` · Python 3.11 · 39 lines · **standalone file**: it imports no other project file.

## What it does
Runs an action again if it fails.

## Functions
| Function | Signature | Meaning |
|---|---|---|
| `retry` | `retry(action, times=3, delay=0.5, fail_on_falsy=False)` | the action's result. |

## How it works
Calls the action up to `times` times, sleeping `delay` between tries (not after the last). If every try fails, the LAST error is raised. With fail_on_falsy=True a result of False/None/0/'' also counts as a failure. Only normal errors are retried; pressing Ctrl+C still stops it.

<!-- concepts:start -->
## Concepts explained

> [!info] What this section is
> It explains, in plain language, every tool, library and Windows idea this file relies on. For each one you get **what it is**, then **exactly how this file uses it**, with the real lines of code. Longer versions with examples and common mistakes are in the concept notes (folder `06 - Concepts`).

**In this file:** [[06 - Concepts/time - pausing and polling|time: pausing and polling]] · [[06 - Concepts/Input validation|Input validation]] · [[06 - Concepts/Standalone file and demo guard|The standalone file and its demo guard]]

### 1. time: pausing and polling

**What it is.** `time.sleep(seconds)` pauses the program, and `time.time()` reads the clock. Together they make two patterns used all over this project: a **short pause** so another program has time to react (for example 0.05 s after moving the cursor), and **polling** - checking something again and again until it is true or a deadline passes (for example waiting for a window to open).

**How this file uses it.** `time.sleep(delay)` (0.5 s by default) between two tries - but not after the last one, because nothing follows it.

**In the code:**

```python
# line 26
            time.sleep(delay)
```

*Full explanation with example and common mistakes: [[06 - Concepts/time - pausing and polling|time - pausing and polling]].*

### 2. Input validation

**What it is.** *Check first, act second.* Before a function presses a key, moves the cursor, deletes a file or starts a program, it checks that every argument makes sense. A wrong command then stops with a clear error message instead of doing something half-way or something unwanted. The checks use `isinstance(...)` and `raise TypeError(...)` / `raise ValueError(...)`.

**How this file uses it.** Before anything is done, the file checks its arguments and raises a clear error for a wrong one. The errors it can raise by itself are listed below.

- line 13: `ValueError` - times must be a whole number of 1 or more, got ...
- line 15: `TypeError` - action must be a function
- line 36: `RuntimeError` - not yet

*Full explanation with example and common mistakes: [[06 - Concepts/Input validation|Input validation]].*

### 3. The standalone file and its demo guard

**What it is.** Every project file ends with `if __name__ == "__main__":` followed by a small demo. Python sets the special name `__name__` to `"__main__"` only when the file is **run directly** (`python click.py`). When another program loads the file, `__name__` is the module's name and the block is skipped. So one file can be both a **library** (other code calls its functions) and a **runnable demo**.

**How this file uses it.** The file ends with a demo that runs only when you start the file directly. Because the file imports no other project file, it works alone.

```python
# line 30
if __name__ == "__main__":
    tries = []

    def flaky():
        tries.append(1)
        if len(tries) < 3:
            raise RuntimeError("not yet")
        return "worked on try %d" % len(tries)

    print(retry(flaky, times=5, delay=0.1))
```

*Full explanation with example and common mistakes: [[06 - Concepts/Standalone file and demo guard|Standalone file and demo guard]].*

<!-- concepts:end -->

## Windows API and libraries used
- Only the Python 3.11 standard library; no Windows API call and no third-party library.
- No network call is made by the code in this file.

## Errors it handles
times that is not a whole number of 1 or more raises ValueError before the action runs; an action that is not callable raises TypeError.

## How to call it
```python
pc.control.retry(lambda: pc.ui_control.click_control('App', 'Send'), times=3, delay=1)
```

Names in [[04 - pc_control/pc_control|pc_control.py]]:

| Direct call | Guarded call with logging | Function in this file |
|---|---|---|
| `pc.control.retry(...)` | `pc.run("control.retry", ...)` | `retry()` |

## Run this file alone
```powershell
cd control
python retry.py
```
Most demos wait 3 seconds first, so you can click into a text box; the demo then uses the real mouse, keyboard or screen.

## Core code
```python
def retry(action, times=3, delay=0.5, fail_on_falsy=False):
    if isinstance(times, bool) or not isinstance(times, int) or times < 1:
        raise ValueError("times must be a whole number of 1 or more, got %r" % (times,))
    if not callable(action):
        raise TypeError("action must be a function")
    last_error = None
    for attempt in range(1, times + 1):
        try:
            result = action()
            if not (fail_on_falsy and not result):
                return result
            last_error = RuntimeError("action returned %r" % (result,))
        except Exception as error:
            last_error = error
        if attempt < times:
            time.sleep(delay)
    raise last_error
```

> [!example]- Full code of retry.py (39 lines)
> ```python
> """retry.py - run an action again if it fails.
>
> Standalone file. Run it with:  python retry.py
> retry(lambda: click_control("Send"), times=3, delay=1)
> Returns what the action returns. If every try fails, the last error is raised.
> An action that returns False or None also counts as a failure when fail_on_falsy=True.
> """
> import time
>
>
> def retry(action, times=3, delay=0.5, fail_on_falsy=False):
>     if isinstance(times, bool) or not isinstance(times, int) or times < 1:
>         raise ValueError("times must be a whole number of 1 or more, got %r" % (times,))
>     if not callable(action):
>         raise TypeError("action must be a function")
>     last_error = None
>     for attempt in range(1, times + 1):
>         try:
>             result = action()
>             if not (fail_on_falsy and not result):
>                 return result
>             last_error = RuntimeError("action returned %r" % (result,))
>         except Exception as error:
>             last_error = error
>         if attempt < times:
>             time.sleep(delay)
>     raise last_error
>
>
> if __name__ == "__main__":
>     tries = []
>
>     def flaky():
>         tries.append(1)
>         if len(tries) < 3:
>             raise RuntimeError("not yet")
>         return "worked on try %d" % len(tries)
>
>     print(retry(flaky, times=5, delay=0.1))
> ```

## Tests
Checked by [[tests/test_control|test_control.py]], [[tests/test_pc_control|test_pc_control.py]]. See [[02 - Overview/Tests overview]].

## Related
- [[control/wait_until]] - wait for a condition instead
- Same folder: [[control/wait]], [[control/wait_until]], [[control/kill_switch]], [[control/action_log]], [[control/safe_mode]]
- Folder overview: [[03 - Folder overviews/Folder - control]] · Home: [[00 - MAIN INFO]]
