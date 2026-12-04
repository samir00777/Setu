---
title: "wait_for_control.py"
aliases:
  - "wait_for_control.py"
  - "wait_for_control"
type: "code-file"
project-folder: "ui_control"
path: "ui_control/wait_for_control.py"
source: "C:\\Users\\samir\\OneDrive\\Desktop\\BBT\\Voice-Controlled PC Assistant\\ui_control\\wait_for_control.py"
lines: 76
functions:
  - "get_window"
  - "find_control"
  - "need_control"
  - "describe"
  - "wait_for_control"
windows-api: []
libraries:
  - "pywinauto"
tested-by:
  - "[[tests/test_ui_control]]"
  - "[[tests/test_pc_control]]"
concepts:
  - "[[06 - Concepts/pywinauto and UI Automation]]"
  - "[[06 - Concepts/time - pausing and polling]]"
  - "[[06 - Concepts/Input validation]]"
  - "[[06 - Concepts/Standalone file and demo guard]]"
tags:
  - "voice-pc-assistant"
  - "code"
  - "folder/ui_control"
---
# wait_for_control.py

> Waits until a control exists in a window.

Part of [[03 - Folder overviews/Folder - ui_control|the ui_control folder]] · Project path `ui_control/wait_for_control.py` · Python 3.11 · 76 lines · **standalone file**: it imports no other project file.

## What it does
Waits until a control exists in a window.

## Functions
| Function | Signature | Meaning |
|---|---|---|
| `wait_for_control` | `wait_for_control(window_title, name, timeout=10, interval=0.5, control_type=None)` | the control's info dict, or None. |

## How it works
Repeats the search every `interval` seconds. A window that is not open yet counts as 'not there yet' instead of an error, so it can be used right after launching an app.

<!-- concepts:start -->
## Concepts explained

> [!info] What this section is
> It explains, in plain language, every tool, library and Windows idea this file relies on. For each one you get **what it is**, then **exactly how this file uses it**, with the real lines of code. Longer versions with examples and common mistakes are in the concept notes (folder `06 - Concepts`).

**In this file:** [[06 - Concepts/pywinauto and UI Automation|pywinauto and UI Automation (pressing buttons by name)]] · [[06 - Concepts/time - pausing and polling|time: pausing and polling]] · [[06 - Concepts/Input validation|Input validation]] · [[06 - Concepts/Standalone file and demo guard|The standalone file and its demo guard]]

### 1. pywinauto and UI Automation (pressing buttons by name)

**What it is.** Clicking at fixed pixel positions breaks as soon as a window moves. **UI Automation (UIA)** is the Windows interface in which every button, text box, checkbox, menu and tab publishes its **name**, its **type** and its **abilities** (called *patterns*). `pywinauto` is a Python library on top of UIA. With it the assistant can say *press the button named Send* and it works wherever the window is, without moving the mouse.

**How this file uses it.** Repeats the control search every `interval` seconds. A window that is not open yet counts as *not there yet* (the `LookupError` is caught), so it can be used right after launching an app. Returns the control's description or `None`. The window is found with `Desktop(backend="uia").windows()` by part of its title; the control by its name or automation id (an exact name wins over a partial one).

**In the code:**

```python
# line 10
from pywinauto import Desktop

# line 18
    for w in Desktop(backend="uia").windows():

# line 34
    for c in window.descendants(**kwargs):
```

*Full explanation with example and common mistakes: [[06 - Concepts/pywinauto and UI Automation|pywinauto and UI Automation]].*

### 2. time: pausing and polling

**What it is.** `time.sleep(seconds)` pauses the program, and `time.time()` reads the clock. Together they make two patterns used all over this project: a **short pause** so another program has time to react (for example 0.05 s after moving the cursor), and **polling** - checking something again and again until it is true or a deadline passes (for example waiting for a window to open).

**How this file uses it.** The polling pattern: `end = time.time() + timeout`; each round looks for the control (a window that is not open yet counts as *not there yet*), returns its description if found, returns `None` after the deadline, otherwise sleeps `interval` (0.5 s by default).

**In the code:**

```python
# line 62
    end = time.time() + timeout

# line 70
        if time.time() >= end:

# line 72
        time.sleep(interval)
```

*Full explanation with example and common mistakes: [[06 - Concepts/time - pausing and polling|time - pausing and polling]].*

### 3. Input validation

**What it is.** *Check first, act second.* Before a function presses a key, moves the cursor, deletes a file or starts a program, it checks that every argument makes sense. A wrong command then stops with a clear error message instead of doing something half-way or something unwanted. The checks use `isinstance(...)` and `raise TypeError(...)` / `raise ValueError(...)`.

**How this file uses it.** Before anything is done, the file checks its arguments and raises a clear error for a wrong one. The errors it can raise by itself are listed below.

- line 16: `ValueError` - window title is empty
- line 21: `LookupError` - no window matches ...
- line 28: `ValueError` - control name is empty
- line 47: `LookupError` - no control ... in window ...

*Full explanation with example and common mistakes: [[06 - Concepts/Input validation|Input validation]].*

### 4. The standalone file and its demo guard

**What it is.** Every project file ends with `if __name__ == "__main__":` followed by a small demo. Python sets the special name `__name__` to `"__main__"` only when the file is **run directly** (`python click.py`). When another program loads the file, `__name__` is the module's name and the block is skipped. So one file can be both a **library** (other code calls its functions) and a **runnable demo**.

**How this file uses it.** The file ends with a demo that runs only when you start the file directly. Because the file imports no other project file, it works alone.

```python
# line 75
if __name__ == "__main__":
    print(wait_for_control("Calculator", "Equals", timeout=5))
```

*Full explanation with example and common mistakes: [[06 - Concepts/Standalone file and demo guard|Standalone file and demo guard]].*

<!-- concepts:end -->

## Windows API and libraries used
- **Third-party libraries:** `pywinauto`
- No network call is made by the code in this file.

## Errors it handles
Not found in time returns None; an empty name raises ValueError.

## How to call it
```python
pc.apps.launch('calculator')
pc.ui_control.wait_for_control('Calculator', 'Equals', timeout=15)
```

Names in [[04 - pc_control/pc_control|pc_control.py]]:

| Direct call | Guarded call with logging | Function in this file |
|---|---|---|
| `pc.ui_control.wait_for_control(...)` | `pc.run("ui_control.wait_for_control", ...)` | `wait_for_control()` |

## Run this file alone
```powershell
cd ui_control
python wait_for_control.py
```
Most demos wait 3 seconds first, so you can click into a text box; the demo then uses the real mouse, keyboard or screen.

## Core code
```python
def wait_for_control(window_title, name, timeout=10, interval=0.5, control_type=None):
    end = time.time() + timeout
    while True:
        try:
            c = find_control(window_title, name, control_type)
        except LookupError:  # the window is not open yet
            c = None
        if c is not None:
            return describe(c)
        if time.time() >= end:
            return None
        time.sleep(interval)
```

> [!example]- Full code of wait_for_control.py (76 lines)
> ```python
> """wait_for_control.py - wait until a control (button, textbox...) exists in a window.
>
> Standalone file. Run it with:  python wait_for_control.py
> Needs pywinauto (already installed: pip install pywinauto).
> wait_for_control("Calculator", "Equals", timeout=10)  -> info dict, or None after 10 seconds
> Options: interval=0.5, control_type="Button".
> """
> import time
>
> from pywinauto import Desktop
>
>
> def get_window(window_title):
>     """The first open window whose title contains `window_title` (any case)."""
>     if not isinstance(window_title, str) or not window_title.strip():
>         raise ValueError("window title is empty")
>     wanted = window_title.lower()
>     for w in Desktop(backend="uia").windows():
>         if wanted in (w.window_text() or "").lower():
>             return w
>     raise LookupError("no window matches %r" % window_title)
>
>
> def find_control(window_title, name, control_type=None):
>     """Find a button, textbox, checkbox... in a window by its name or automation id.
>     An exact name wins over a partial one. Returns None if there is no such control."""
>     if not isinstance(name, str) or not name.strip():
>         raise ValueError("control name is empty")
>     window = get_window(window_title)
>     kwargs = {"control_type": control_type} if control_type else {}
>     name = name.strip()
>     wanted = name.lower()
>     partial = None
>     for c in window.descendants(**kwargs):
>         info = c.element_info
>         label = (info.name or "").lower()
>         if label == wanted or info.automation_id == name:
>             return c
>         if partial is None and wanted in label:
>             partial = c
>     return partial
>
>
> def need_control(window_title, name, control_type=None):
>     c = find_control(window_title, name, control_type)
>     if c is None:
>         raise LookupError("no control %r in window %r" % (name, window_title))
>     return c
>
>
> def describe(c):
>     info = c.element_info
>     r = c.rectangle()
>     return {
>         "name": info.name or "", "control_type": info.control_type or "",
>         "automation_id": info.automation_id or "", "enabled": bool(info.enabled),
>         "x": r.left, "y": r.top, "width": r.width(), "height": r.height(),
>     }
>
>
> def wait_for_control(window_title, name, timeout=10, interval=0.5, control_type=None):
>     end = time.time() + timeout
>     while True:
>         try:
>             c = find_control(window_title, name, control_type)
>         except LookupError:  # the window is not open yet
>             c = None
>         if c is not None:
>             return describe(c)
>         if time.time() >= end:
>             return None
>         time.sleep(interval)
>
>
> if __name__ == "__main__":
>     print(wait_for_control("Calculator", "Equals", timeout=5))
> ```

## Tests
Checked by [[tests/test_ui_control|test_ui_control.py]], [[tests/test_pc_control|test_pc_control.py]]. See [[02 - Overview/Tests overview]].

## Related
- [[window/wait_for_window]] - wait for the window first
- Same folder: [[ui_control/list_controls]], [[ui_control/click_control]], [[ui_control/set_text]], [[ui_control/get_text]], [[ui_control/select_item]], [[ui_control/check_control]], [[ui_control/uncheck_control]], [[ui_control/expand_control]]
- Folder overview: [[03 - Folder overviews/Folder - ui_control]] · Home: [[00 - MAIN INFO]]
