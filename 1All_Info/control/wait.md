---
title: "wait.py"
aliases:
  - "wait.py"
  - "wait"
type: "code-file"
project-folder: "control"
path: "control/wait.py"
source: "C:\\Users\\samir\\OneDrive\\Desktop\\BBT\\Voice-Controlled PC Assistant\\control\\wait.py"
lines: 15
functions:
  - "wait"
windows-api: []
libraries: []
tested-by:
  - "[[tests/test_control]]"
  - "[[tests/test_pc_control]]"
concepts:
  - "[[06 - Concepts/time - pausing and polling]]"
  - "[[06 - Concepts/Standalone file and demo guard]]"
tags:
  - "voice-pc-assistant"
  - "code"
  - "folder/control"
---
# wait.py

> Pauses for a number of seconds.

Part of [[03 - Folder overviews/Folder - control|the control folder]] · Project path `control/wait.py` · Python 3.11 · 15 lines · **standalone file**: it imports no other project file.

## What it does
Pauses for a number of seconds.

## Functions
| Function | Signature | Meaning |
|---|---|---|
| `wait` | `wait(seconds)` | wait(seconds) |

## How it works
A thin wrapper around time.sleep so that a pause is also an action the planner can name.

<!-- concepts:start -->
## Concepts explained

> [!info] What this section is
> It explains, in plain language, every tool, library and Windows idea this file relies on. For each one you get **what it is**, then **exactly how this file uses it**, with the real lines of code. Longer versions with examples and common mistakes are in the concept notes (folder `06 - Concepts`).

**In this file:** [[06 - Concepts/time - pausing and polling|time: pausing and polling]] · [[06 - Concepts/Standalone file and demo guard|The standalone file and its demo guard]]

### 1. time: pausing and polling

**What it is.** `time.sleep(seconds)` pauses the program, and `time.time()` reads the clock. Together they make two patterns used all over this project: a **short pause** so another program has time to react (for example 0.05 s after moving the cursor), and **polling** - checking something again and again until it is true or a deadline passes (for example waiting for a window to open).

**How this file uses it.** `time.sleep(seconds)` is the whole function: a pause the planner can name as an action.

**In the code:**

```python
# line 9
    time.sleep(seconds)
```

*Full explanation with example and common mistakes: [[06 - Concepts/time - pausing and polling|time - pausing and polling]].*

### 2. The standalone file and its demo guard

**What it is.** Every project file ends with `if __name__ == "__main__":` followed by a small demo. Python sets the special name `__name__` to `"__main__"` only when the file is **run directly** (`python click.py`). When another program loads the file, `__name__` is the module's name and the block is skipped. So one file can be both a **library** (other code calls its functions) and a **runnable demo**.

**How this file uses it.** The file ends with a demo that runs only when you start the file directly. Because the file imports no other project file, it works alone.

```python
# line 12
if __name__ == "__main__":
    print("waiting 2 seconds...")
    wait(2)
    print("done")
```

*Full explanation with example and common mistakes: [[06 - Concepts/Standalone file and demo guard|Standalone file and demo guard]].*

<!-- concepts:end -->

## Windows API and libraries used
- Only the Python 3.11 standard library; no Windows API call and no third-party library.
- No network call is made by the code in this file.

## Errors it handles
A negative number raises ValueError; text raises TypeError.

## How to call it
```python
pc.control.wait(2)
```

Names in [[04 - pc_control/pc_control|pc_control.py]]:

| Direct call | Guarded call with logging | Function in this file |
|---|---|---|
| `pc.control.wait(...)` | `pc.run("control.wait", ...)` | `wait()` |

## Run this file alone
```powershell
cd control
python wait.py
```
Most demos wait 3 seconds first, so you can click into a text box; the demo then uses the real mouse, keyboard or screen.

## Core code
```python
def wait(seconds):
    time.sleep(seconds)
```

> [!example]- Full code of wait.py (15 lines)
> ```python
> """wait.py - pause for a number of seconds.
>
> Standalone file. Run it with:  python wait.py
> """
> import time
>
>
> def wait(seconds):
>     time.sleep(seconds)
>
>
> if __name__ == "__main__":
>     print("waiting 2 seconds...")
>     wait(2)
>     print("done")
> ```

## Tests
Checked by [[tests/test_control|test_control.py]], [[tests/test_pc_control|test_pc_control.py]]. See [[02 - Overview/Tests overview]].

## Related
- Same folder: [[control/wait_until]], [[control/retry]], [[control/kill_switch]], [[control/action_log]], [[control/safe_mode]]
- Folder overview: [[03 - Folder overviews/Folder - control]] · Home: [[00 - MAIN INFO]]
