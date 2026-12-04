---
title: "list_controls.py"
aliases:
  - "list_controls.py"
  - "list_controls"
type: "code-file"
project-folder: "ui_control"
path: "ui_control/list_controls.py"
source: "C:\\Users\\samir\\OneDrive\\Desktop\\BBT\\Voice-Controlled PC Assistant\\ui_control\\list_controls.py"
lines: 79
functions:
  - "get_window"
  - "find_control"
  - "need_control"
  - "describe"
  - "list_controls"
windows-api: []
libraries:
  - "pywinauto"
tested-by:
  - "[[tests/test_ui_control]]"
  - "[[tests/test_pc_control]]"
concepts:
  - "[[06 - Concepts/pywinauto and UI Automation]]"
  - "[[06 - Concepts/Input validation]]"
  - "[[06 - Concepts/Standalone file and demo guard]]"
tags:
  - "voice-pc-assistant"
  - "code"
  - "folder/ui_control"
---
# list_controls.py

> Lists every button, text box, menu and tab in a window - the first thing to run for an app you have never automated.

Part of [[03 - Folder overviews/Folder - ui_control|the ui_control folder]] · Project path `ui_control/list_controls.py` · Python 3.11 · 79 lines · **standalone file**: it imports no other project file.

## What it does
Lists every button, text box, menu and tab in a window - the first thing to run for an app you have never automated.

## Functions
| Function | Signature | Meaning |
|---|---|---|
| `list_controls` | `list_controls(window_title, control_type=None, max_controls=500)` | a list of dicts {'name', 'control_type', 'automation_id', 'enabled', 'x', 'y', 'width', 'height'}. |

## How it works
Walks all descendants of the window and keeps those that have a name or an automation id. The names it prints are the ones to use with click_control, set_text and the other files. max_controls limits the list (0 gives an empty list).

<!-- concepts:start -->
## Concepts explained

> [!info] What this section is
> It explains, in plain language, every tool, library and Windows idea this file relies on. For each one you get **what it is**, then **exactly how this file uses it**, with the real lines of code. Longer versions with examples and common mistakes are in the concept notes (folder `06 - Concepts`).

**In this file:** [[06 - Concepts/pywinauto and UI Automation|pywinauto and UI Automation (pressing buttons by name)]] · [[06 - Concepts/Input validation|Input validation]] · [[06 - Concepts/Standalone file and demo guard|The standalone file and its demo guard]]

### 1. pywinauto and UI Automation (pressing buttons by name)

**What it is.** Clicking at fixed pixel positions breaks as soon as a window moves. **UI Automation (UIA)** is the Windows interface in which every button, text box, checkbox, menu and tab publishes its **name**, its **type** and its **abilities** (called *patterns*). `pywinauto` is a Python library on top of UIA. With it the assistant can say *press the button named Send* and it works wherever the window is, without moving the mouse.

**How this file uses it.** Walks `window.descendants(...)` and describes every control that has a name or automation id: name, type, automation id, enabled, and its rectangle. Use it first to learn what names an app offers. The window is found with `Desktop(backend="uia").windows()` by part of its title; the control by its name or automation id (an exact name wins over a partial one).

**In the code:**

```python
# line 11
from pywinauto import Desktop

# line 19
    for w in Desktop(backend="uia").windows():

# line 35
    for c in window.descendants(**kwargs):

# line 68
    for c in window.descendants(**kwargs):
```

*Full explanation with example and common mistakes: [[06 - Concepts/pywinauto and UI Automation|pywinauto and UI Automation]].*

### 2. Input validation

**What it is.** *Check first, act second.* Before a function presses a key, moves the cursor, deletes a file or starts a program, it checks that every argument makes sense. A wrong command then stops with a clear error message instead of doing something half-way or something unwanted. The checks use `isinstance(...)` and `raise TypeError(...)` / `raise ValueError(...)`.

**How this file uses it.** Before anything is done, the file checks its arguments and raises a clear error for a wrong one. The errors it can raise by itself are listed below.

- line 17: `ValueError` - window title is empty
- line 22: `LookupError` - no window matches ...
- line 29: `ValueError` - control name is empty
- line 48: `LookupError` - no control ... in window ...

*Full explanation with example and common mistakes: [[06 - Concepts/Input validation|Input validation]].*

### 3. The standalone file and its demo guard

**What it is.** Every project file ends with `if __name__ == "__main__":` followed by a small demo. Python sets the special name `__name__` to `"__main__"` only when the file is **run directly** (`python click.py`). When another program loads the file, `__name__` is the module's name and the block is skipped. So one file can be both a **library** (other code calls its functions) and a **runnable demo**.

**How this file uses it.** The file ends with a demo that runs only when you start the file directly. Because the file imports no other project file, it works alone.

```python
# line 77
if __name__ == "__main__":
    for d in list_controls("Calculator")[:25]:
        print("%-12s %-28s %s" % (d["control_type"], d["name"][:28], d["automation_id"]))
```

*Full explanation with example and common mistakes: [[06 - Concepts/Standalone file and demo guard|Standalone file and demo guard]].*

<!-- concepts:end -->

## Windows API and libraries used
- **Third-party libraries:** `pywinauto`
- No network call is made by the code in this file.

## Errors it handles
Unknown window raises LookupError; an unknown control_type raises an error from pywinauto.

## How to call it
```python
for c in pc.ui_control.list_controls('Calculator', control_type='Button')[:5]:
    print(c['name'], c['automation_id'])
```

Names in [[04 - pc_control/pc_control|pc_control.py]]:

| Direct call | Guarded call with logging | Function in this file |
|---|---|---|
| `pc.ui_control.list_controls(...)` | `pc.run("ui_control.list_controls", ...)` | `list_controls()` |

## Run this file alone
```powershell
cd ui_control
python list_controls.py
```
Most demos wait 3 seconds first, so you can click into a text box; the demo then uses the real mouse, keyboard or screen.

## Core code
```python
def list_controls(window_title, control_type=None, max_controls=500):
    window = get_window(window_title)
    if max_controls <= 0:
        return []
    kwargs = {"control_type": control_type} if control_type else {}
    out = []
    for c in window.descendants(**kwargs):
        d = describe(c)
        if d["name"] or d["automation_id"]:
            out.append(d)
        if len(out) >= max_controls:
            break
    return out
```

> [!example]- Full code of list_controls.py (79 lines)
> ```python
> """list_controls.py - list every button, textbox, menu, tab... inside a window.
>
> Standalone file. Run it with:  python list_controls.py
> Needs pywinauto (already installed: pip install pywinauto).
> list_controls("Calculator")  -> [{'name', 'control_type', 'automation_id', 'enabled', 'x', 'y', 'width', 'height'}, ...]
> Use the names it shows with click_control, set_text, get_text and the other files here.
> Options: control_type="Button" (only that kind), max_controls=500.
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
> def list_controls(window_title, control_type=None, max_controls=500):
>     window = get_window(window_title)
>     if max_controls <= 0:
>         return []
>     kwargs = {"control_type": control_type} if control_type else {}
>     out = []
>     for c in window.descendants(**kwargs):
>         d = describe(c)
>         if d["name"] or d["automation_id"]:
>             out.append(d)
>         if len(out) >= max_controls:
>             break
>     return out
>
>
> if __name__ == "__main__":
>     for d in list_controls("Calculator")[:25]:
>         print("%-12s %-28s %s" % (d["control_type"], d["name"][:28], d["automation_id"]))
> ```

## Tests
Checked by [[tests/test_ui_control|test_ui_control.py]], [[tests/test_pc_control|test_pc_control.py]]. See [[02 - Overview/Tests overview]].

## Related
- [[ui_control/click_control]] - use the names it prints
- Same folder: [[ui_control/click_control]], [[ui_control/set_text]], [[ui_control/get_text]], [[ui_control/select_item]], [[ui_control/check_control]], [[ui_control/uncheck_control]], [[ui_control/expand_control]], [[ui_control/wait_for_control]]
- Folder overview: [[03 - Folder overviews/Folder - ui_control]] · Home: [[00 - MAIN INFO]]
