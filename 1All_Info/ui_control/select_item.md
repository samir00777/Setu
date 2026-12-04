---
title: "select_item.py"
aliases:
  - "select_item.py"
  - "select_item"
type: "code-file"
project-folder: "ui_control"
path: "ui_control/select_item.py"
source: "C:\\Users\\samir\\OneDrive\\Desktop\\BBT\\Voice-Controlled PC Assistant\\ui_control\\select_item.py"
lines: 83
functions:
  - "get_window"
  - "find_control"
  - "need_control"
  - "describe"
  - "select_item"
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
# select_item.py

> Chooses an item in a dropdown, list or tab strip.

Part of [[03 - Folder overviews/Folder - ui_control|the ui_control folder]] · Project path `ui_control/select_item.py` · Python 3.11 · 83 lines · **standalone file**: it imports no other project file.

## What it does
Chooses an item in a dropdown, list or tab strip.

## Functions
| Function | Signature | Meaning |
|---|---|---|
| `select_item` | `select_item(window_title, name, item, control_type=None)` | True when done. |

## How it works
Tries the UIA Selection pattern directly (select(item)). If that fails, it opens the dropdown (expand, or a click), looks for an entry with the item's name inside the window and selects or clicks it.

<!-- concepts:start -->
## Concepts explained

> [!info] What this section is
> It explains, in plain language, every tool, library and Windows idea this file relies on. For each one you get **what it is**, then **exactly how this file uses it**, with the real lines of code. Longer versions with examples and common mistakes are in the concept notes (folder `06 - Concepts`).

**In this file:** [[06 - Concepts/pywinauto and UI Automation|pywinauto and UI Automation (pressing buttons by name)]] · [[06 - Concepts/time - pausing and polling|time: pausing and polling]] · [[06 - Concepts/Input validation|Input validation]] · [[06 - Concepts/Standalone file and demo guard|The standalone file and its demo guard]]

### 1. pywinauto and UI Automation (pressing buttons by name)

**What it is.** Clicking at fixed pixel positions breaks as soon as a window moves. **UI Automation (UIA)** is the Windows interface in which every button, text box, checkbox, menu and tab publishes its **name**, its **type** and its **abilities** (called *patterns*). `pywinauto` is a Python library on top of UIA. With it the assistant can say *press the button named Send* and it works wherever the window is, without moving the mouse.

**How this file uses it.** Tries the **Selection** pattern directly (`control.select(item)`). If that fails it opens the dropdown (`expand()` or a click), looks for an entry with the item's name in the window, and selects or clicks it. An item that does not exist raises `LookupError`. The window is found with `Desktop(backend="uia").windows()` by part of its title; the control by its name or automation id (an exact name wins over a partial one).

**In the code:**

```python
# line 9
from pywinauto import Desktop

# line 17
    for w in Desktop(backend="uia").windows():

# line 33
    for c in window.descendants(**kwargs):

# line 63
        c.select(item)

# line 68
        c.expand()
```

*Full explanation with example and common mistakes: [[06 - Concepts/pywinauto and UI Automation|pywinauto and UI Automation]].*

### 2. time: pausing and polling

**What it is.** `time.sleep(seconds)` pauses the program, and `time.time()` reads the clock. Together they make two patterns used all over this project: a **short pause** so another program has time to react (for example 0.05 s after moving the cursor), and **polling** - checking something again and again until it is true or a deadline passes (for example waiting for a window to open).

**How this file uses it.** `time.sleep(0.3)` after opening a dropdown, so its list of items has time to appear before the code looks for the item to select.

**In the code:**

```python
# line 71
    time.sleep(0.3)
```

*Full explanation with example and common mistakes: [[06 - Concepts/time - pausing and polling|time - pausing and polling]].*

### 3. Input validation

**What it is.** *Check first, act second.* Before a function presses a key, moves the cursor, deletes a file or starts a program, it checks that every argument makes sense. A wrong command then stops with a clear error message instead of doing something half-way or something unwanted. The checks use `isinstance(...)` and `raise TypeError(...)` / `raise ValueError(...)`.

**How this file uses it.** Before anything is done, the file checks its arguments and raises a clear error for a wrong one. The errors it can raise by itself are listed below.

- line 15: `ValueError` - window title is empty
- line 20: `LookupError` - no window matches ...
- line 27: `ValueError` - control name is empty
- line 46: `LookupError` - no control ... in window ...
- line 74: `LookupError` - item ... not found in ...

*Full explanation with example and common mistakes: [[06 - Concepts/Input validation|Input validation]].*

### 4. The standalone file and its demo guard

**What it is.** Every project file ends with `if __name__ == "__main__":` followed by a small demo. Python sets the special name `__name__` to `"__main__"` only when the file is **run directly** (`python click.py`). When another program loads the file, `__name__` is the module's name and the block is skipped. So one file can be both a **library** (other code calls its functions) and a **runnable demo**.

**How this file uses it.** The file ends with a demo that runs only when you start the file directly. Because the file imports no other project file, it works alone.

```python
# line 82
if __name__ == "__main__":
    print("example: select_item('Settings', 'Language', 'English')")
```

*Full explanation with example and common mistakes: [[06 - Concepts/Standalone file and demo guard|Standalone file and demo guard]].*

<!-- concepts:end -->

## Windows API and libraries used
- **Third-party libraries:** `pywinauto`
- No network call is made by the code in this file.

## Errors it handles
An item that does not exist raises LookupError; an unknown dropdown raises LookupError.

## How to call it
```python
pc.ui_control.select_item('Settings', 'Language', 'English')
```

Names in [[04 - pc_control/pc_control|pc_control.py]]:

| Direct call | Guarded call with logging | Function in this file |
|---|---|---|
| `pc.ui_control.select_item(...)` | `pc.run("ui_control.select_item", ...)` | `select_item()` |

## Run this file alone
```powershell
cd ui_control
python select_item.py
```
Most demos wait 3 seconds first, so you can click into a text box; the demo then uses the real mouse, keyboard or screen.

## Core code
```python
def select_item(window_title, name, item, control_type=None):
    c = need_control(window_title, name, control_type)
    try:
        c.select(item)
        return True
    except Exception:
        pass
    try:
        c.expand()
    except Exception:
        c.click_input()
    time.sleep(0.3)
    entry = find_control(window_title, item)
    if entry is None:
        raise LookupError("item %r not found in %r" % (item, name))
    try:
        entry.select()
    except Exception:
        entry.click_input()
    return True
```

> [!example]- Full code of select_item.py (83 lines)
> ```python
> """select_item.py - choose an item in a dropdown, list or tab strip.
>
> Standalone file. Run it with:  python select_item.py
> Needs pywinauto (already installed: pip install pywinauto).
> select_item("Settings", "Language", "English")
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
> def select_item(window_title, name, item, control_type=None):
>     c = need_control(window_title, name, control_type)
>     try:
>         c.select(item)
>         return True
>     except Exception:
>         pass
>     try:
>         c.expand()
>     except Exception:
>         c.click_input()
>     time.sleep(0.3)
>     entry = find_control(window_title, item)
>     if entry is None:
>         raise LookupError("item %r not found in %r" % (item, name))
>     try:
>         entry.select()
>     except Exception:
>         entry.click_input()
>     return True
>
>
> if __name__ == "__main__":
>     print("example: select_item('Settings', 'Language', 'English')")
> ```

## Tests
Checked by [[tests/test_ui_control|test_ui_control.py]], [[tests/test_pc_control|test_pc_control.py]]. See [[02 - Overview/Tests overview]].

## Related
- Same folder: [[ui_control/list_controls]], [[ui_control/click_control]], [[ui_control/set_text]], [[ui_control/get_text]], [[ui_control/check_control]], [[ui_control/uncheck_control]], [[ui_control/expand_control]], [[ui_control/wait_for_control]]
- Folder overview: [[03 - Folder overviews/Folder - ui_control]] · Home: [[00 - MAIN INFO]]
