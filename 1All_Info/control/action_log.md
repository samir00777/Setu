---
title: "action_log.py"
aliases:
  - "action_log.py"
  - "action_log"
type: "code-file"
project-folder: "control"
path: "control/action_log.py"
source: "C:\\Users\\samir\\OneDrive\\Desktop\\BBT\\Voice-Controlled PC Assistant\\control\\action_log.py"
lines: 69
functions:
  - "log_action"
  - "logged"
  - "read_log"
windows-api: []
libraries: []
tested-by:
  - "[[tests/test_control]]"
  - "[[tests/test_pc_control]]"
concepts:
  - "[[06 - Concepts/threading]]"
  - "[[06 - Concepts/json]]"
  - "[[06 - Concepts/Decorators]]"
  - "[[06 - Concepts/os module and paths]]"
  - "[[06 - Concepts/Standalone file and demo guard]]"
tags:
  - "voice-pc-assistant"
  - "code"
  - "folder/control"
---
# action_log.py

> Records every action and its result in a log file.

Part of [[03 - Folder overviews/Folder - control|the control folder]] · Project path `control/action_log.py` · Python 3.11 · 69 lines · **standalone file**: it imports no other project file.

## What it does
Records every action and its result in a log file.

## Functions
| Function | Signature | Meaning |
|---|---|---|
| `log_action` | `log_action(action, details=None, result=None)` | adds one line. |
| `logged` | `logged(function)` | a decorator that logs every call of a function, its arguments and result or error. |
| `read_log` | `read_log(last=20)` | the last entries as dicts. |

## How it works
Each entry is one JSON line {'time', 'action', 'details', 'result'} in control/logs/actions.log, written with UTF-8 so Hindi and emoji survive. A lock around the write keeps entries from several threads from mixing - a test showed about 6% of entries were lost without it. Values that JSON cannot store are written as text. pc.run() logs every call automatically.

<!-- concepts:start -->
## Concepts explained

> [!info] What this section is
> It explains, in plain language, every tool, library and Windows idea this file relies on. For each one you get **what it is**, then **exactly how this file uses it**, with the real lines of code. Longer versions with examples and common mistakes are in the concept notes (folder `06 - Concepts`).

**In this file:** [[06 - Concepts/threading|threading]] · [[06 - Concepts/json|json]] · [[06 - Concepts/Decorators|decorators (functools.wraps)]] · [[06 - Concepts/os module and paths|os and os.path (files and folders)]] · [[06 - Concepts/Standalone file and demo guard|The standalone file and its demo guard]]

### 1. threading

**What it is.** A *thread* is a second line of execution inside the same program. `threading` lets one part of the program wait or listen while the rest keeps working. This project uses it in two places: the **kill switch** listens for a global hotkey in the background, and the **action log** uses a **lock** so that several threads writing at once do not mix their lines.

**How this file uses it.** `_lock = threading.Lock()` and `with _lock:` around the file write make sure two threads logging at the same time never mix their lines. Before the lock was added, a test with 5 threads lost about 6 % of the entries.

**In the code:**

```python
# line 15
_lock = threading.Lock()  # several threads logging at once must not mix their lines
```

*Full explanation with example and common mistakes: [[06 - Concepts/threading|threading]].*

### 2. json

**What it is.** JSON is a simple text format for data: `{"name": "x", "list": [1, 2]}`. The `json` module turns Python data into that text (`json.dumps`) and back (`json.load`, `json.loads`). The action log writes one JSON object per line, and `open_app` can read extra website names from `data/websites.json`.

**How this file uses it.** `json.dumps(entry, ensure_ascii=False, default=str)` writes each entry as one line (non-English letters stay readable; values JSON cannot store become text). `read_log` reads the last lines with `json.loads` and skips any damaged line.

**In the code:**

```python
# line 27
    text = json.dumps(line, ensure_ascii=False, default=str) + "\n"

# line 56
                entries.append(json.loads(line))
```

*Full explanation with example and common mistakes: [[06 - Concepts/json|json]].*

### 3. decorators (functools.wraps)

**What it is.** A *decorator* is a function that takes another function and returns a new one that does extra work around it. Writing `@logged` above a function means: replace `add` with `logged(add)`. In `action_log.py`, `@logged` writes every call of a function, its arguments and its result (or error) into the log, then returns the result as normal.

**How this file uses it.** `logged(function)` returns a `wrapper` (decorated with `@functools.wraps(function)`) that calls the function inside `try`, logs the call with its arguments and result, and logs and **re-raises** any error. Write `@logged` above a function to log every call.

**In the code:**

```python
# line 9
import functools

# line 33
def logged(function):

# line 35
    @functools.wraps(function)
```

*Full explanation with example and common mistakes: [[06 - Concepts/Decorators|Decorators]].*

### 4. os and os.path (files and folders)

**What it is.** The `os` module talks to the operating system about files, folders and processes. `os.path` builds and checks file paths. The project uses it to create folders, walk through a folder tree, open a file with its default program, test whether a path exists, expand `~` to your user folder, and remove temporary files.

**How this file uses it.** Functions used in this file: `os.makedirs`, `os.path.abspath`, `os.path.dirname`, `os.path.exists`, `os.path.join`.

| Function | What it does |
|---|---|
| `os.makedirs` | Creates a folder and any missing parent folders. |
| `os.path.abspath` | Turns a path into a full absolute path. |
| `os.path.dirname` | The folder part of a path. |
| `os.path.exists` | True if the path exists. |
| `os.path.join` | Joins path parts with the correct separator. |

**In the code:**

```python
# line 16
LOG_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "logs", "actions.log")

# line 20
    os.makedirs(os.path.dirname(LOG_FILE), exist_ok=True)

# line 50
    if last <= 0 or not os.path.exists(LOG_FILE):
```

*Full explanation with example and common mistakes: [[06 - Concepts/os module and paths|os module and paths]].*

### 5. The standalone file and its demo guard

**What it is.** Every project file ends with `if __name__ == "__main__":` followed by a small demo. Python sets the special name `__name__` to `"__main__"` only when the file is **run directly** (`python click.py`). When another program loads the file, `__name__` is the module's name and the block is skipped. So one file can be both a **library** (other code calls its functions) and a **runnable demo**.

**How this file uses it.** The file ends with a demo that runs only when you start the file directly. Because the file imports no other project file, it works alone.

```python
# line 62
if __name__ == "__main__":
    @logged
    def add(a, b):
        return a + b

    add(2, 3)
    for entry in read_log(5):
        print(entry)
```

*Full explanation with example and common mistakes: [[06 - Concepts/Standalone file and demo guard|Standalone file and demo guard]].*

<!-- concepts:end -->

## Windows API and libraries used
- Only the Python 3.11 standard library; no Windows API call and no third-party library.
- No network call is made by the code in this file.

## Errors it handles
Damaged lines are skipped when reading; reading with last of 0 or less returns [].

## How to call it
```python
pc.control.log_action('click', {'x': 10, 'y': 20}, 'ok')
print(pc.control.read_log(3))
```

Names in [[04 - pc_control/pc_control|pc_control.py]]:

| Direct call | Guarded call with logging | Function in this file |
|---|---|---|
| `pc.control.log_action(...)` | `pc.run("control.log_action", ...)` | `log_action()` |
| `pc.control.logged(...)` | `pc.run("control.logged", ...)` | `logged()` |
| `pc.control.read_log(...)` | `pc.run("control.read_log", ...)` | `read_log()` |

## Run this file alone
```powershell
cd control
python action_log.py
```
Most demos wait 3 seconds first, so you can click into a text box; the demo then uses the real mouse, keyboard or screen.

## Core code
```python
def log_action(action, details=None, result=None):
    os.makedirs(os.path.dirname(LOG_FILE), exist_ok=True)
    line = {
        "time": time.strftime("%Y-%m-%d %H:%M:%S"),
        "action": action,
        "details": details,
        "result": result,
    }
    text = json.dumps(line, ensure_ascii=False, default=str) + "\n"
    with _lock:
        with open(LOG_FILE, "a", encoding="utf-8") as f:
            f.write(text)

def logged(function):
    @functools.wraps(function)
    def wrapper(*args, **kwargs):
        details = {"args": args, "kwargs": kwargs}
        try:
            result = function(*args, **kwargs)
        except Exception as error:
            log_action(function.__name__, details, "ERROR: %s" % error)
            raise
        log_action(function.__name__, details, result)
        return result
    return wrapper
```

> [!example]- Full code of action_log.py (69 lines)
> ```python
> """action_log.py - record every action and its result in a log file.
>
> Standalone file. Run it with:  python action_log.py
> log_action("click", {"x": 10, "y": 20}, "ok")   -> adds one line to logs/actions.log
> @logged                                         -> put above a function to log every call
> Each line is JSON: time, action, details, result. Read it back with read_log().
> The log folder is named `logs`, next to this file.
> """
> import functools
> import json
> import os
> import threading
> import time
>
> _lock = threading.Lock()  # several threads logging at once must not mix their lines
> LOG_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "logs", "actions.log")
>
>
> def log_action(action, details=None, result=None):
>     os.makedirs(os.path.dirname(LOG_FILE), exist_ok=True)
>     line = {
>         "time": time.strftime("%Y-%m-%d %H:%M:%S"),
>         "action": action,
>         "details": details,
>         "result": result,
>     }
>     text = json.dumps(line, ensure_ascii=False, default=str) + "\n"
>     with _lock:
>         with open(LOG_FILE, "a", encoding="utf-8") as f:
>             f.write(text)
>
>
> def logged(function):
>     """Decorator: logs the call, its arguments and the result (or the error)."""
>     @functools.wraps(function)
>     def wrapper(*args, **kwargs):
>         details = {"args": args, "kwargs": kwargs}
>         try:
>             result = function(*args, **kwargs)
>         except Exception as error:
>             log_action(function.__name__, details, "ERROR: %s" % error)
>             raise
>         log_action(function.__name__, details, result)
>         return result
>     return wrapper
>
>
> def read_log(last=20):
>     """Return the last `last` log lines as a list of dicts (damaged lines are skipped)."""
>     if last <= 0 or not os.path.exists(LOG_FILE):
>         return []
>     entries = []
>     with open(LOG_FILE, encoding="utf-8") as f:
>         for line in f.read().splitlines()[-last:]:
>             try:
>                 entries.append(json.loads(line))
>             except ValueError:
>                 continue
>     return entries
>
>
> if __name__ == "__main__":
>     @logged
>     def add(a, b):
>         return a + b
>
>     add(2, 3)
>     for entry in read_log(5):
>         print(entry)
> ```

## Tests
Checked by [[tests/test_control|test_control.py]], [[tests/test_pc_control|test_pc_control.py]]. See [[02 - Overview/Tests overview]].

## Related
- [[04 - pc_control/run]] - run() logs every call
- Same folder: [[control/wait]], [[control/wait_until]], [[control/retry]], [[control/kill_switch]], [[control/safe_mode]]
- Folder overview: [[03 - Folder overviews/Folder - control]] · Home: [[00 - MAIN INFO]]
