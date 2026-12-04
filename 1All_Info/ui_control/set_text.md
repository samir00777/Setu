---
title: "set_text.py"
aliases:
  - "set_text.py"
  - "set_text"
type: "code-file"
project-folder: "ui_control"
path: "ui_control/set_text.py"
source: "C:\\Users\\samir\\OneDrive\\Desktop\\BBT\\Voice-Controlled PC Assistant\\ui_control\\set_text.py"
lines: 81
functions:
  - "get_window"
  - "find_control"
  - "need_control"
  - "describe"
  - "escape_keys"
  - "set_text"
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
# set_text.py

> Fills a text box, replacing what was in it.

Part of [[03 - Folder overviews/Folder - ui_control|the ui_control folder]] · Project path `ui_control/set_text.py` · Python 3.11 · 81 lines · **standalone file**: it imports no other project file.

## What it does
Fills a text box, replacing what was in it.

## Functions
| Function | Signature | Meaning |
|---|---|---|
| `set_text` | `set_text(window_title, name, text, control_type=None)` | True when done. |
| `escape_keys` | `escape_keys(text)` | protects special characters for the typing fallback. |

## How it works
First it tries the UIA Value pattern (set_edit_text), which sets the text directly and instantly. If the box does not support that, it clicks into the box, selects all, deletes, and types the text with pywinauto's send_keys after escaping its special characters (+ ^ % ~ ( ) { } [ ]) and spaces.

<!-- concepts:start -->
## Concepts explained

> [!info] What this section is
> It explains, in plain language, every tool, library and Windows idea this file relies on. For each one you get **what it is**, then **exactly how this file uses it**, with the real lines of code. Longer versions with examples and common mistakes are in the concept notes (folder `06 - Concepts`).

**In this file:** [[06 - Concepts/pywinauto and UI Automation|pywinauto and UI Automation (pressing buttons by name)]] · [[06 - Concepts/Input validation|Input validation]] · [[06 - Concepts/Standalone file and demo guard|The standalone file and its demo guard]]

### 1. pywinauto and UI Automation (pressing buttons by name)

**What it is.** Clicking at fixed pixel positions breaks as soon as a window moves. **UI Automation (UIA)** is the Windows interface in which every button, text box, checkbox, menu and tab publishes its **name**, its **type** and its **abilities** (called *patterns*). `pywinauto` is a Python library on top of UIA. With it the assistant can say *press the button named Send* and it works wherever the window is, without moving the mouse.

**How this file uses it.** First the **Value** pattern: `control.set_edit_text(text)` sets the text directly. If that is not supported, it clicks into the box, presses Ctrl+A and Backspace with `pywinauto.keyboard.send_keys`, and types the text after escaping the characters that `send_keys` treats as special (`+ ^ % ~ ( ) { } [ ]`) and replacing spaces with `{SPACE}`. The window is found with `Desktop(backend="uia").windows()` by part of its title; the control by its name or automation id (an exact name wins over a partial one).

**In the code:**

```python
# line 9
from pywinauto.keyboard import send_keys

# line 12
from pywinauto import Desktop

# line 20
    for w in Desktop(backend="uia").windows():

# line 36
    for c in window.descendants(**kwargs):

# line 70
        c.set_edit_text(text)
```

*Full explanation with example and common mistakes: [[06 - Concepts/pywinauto and UI Automation|pywinauto and UI Automation]].*

### 2. Input validation

**What it is.** *Check first, act second.* Before a function presses a key, moves the cursor, deletes a file or starts a program, it checks that every argument makes sense. A wrong command then stops with a clear error message instead of doing something half-way or something unwanted. The checks use `isinstance(...)` and `raise TypeError(...)` / `raise ValueError(...)`.

**How this file uses it.** Before anything is done, the file checks its arguments and raises a clear error for a wrong one. The errors it can raise by itself are listed below.

- line 18: `ValueError` - window title is empty
- line 23: `LookupError` - no window matches ...
- line 30: `ValueError` - control name is empty
- line 49: `LookupError` - no control ... in window ...

*Full explanation with example and common mistakes: [[06 - Concepts/Input validation|Input validation]].*

### 3. The standalone file and its demo guard

**What it is.** Every project file ends with `if __name__ == "__main__":` followed by a small demo. Python sets the special name `__name__` to `"__main__"` only when the file is **run directly** (`python click.py`). When another program loads the file, `__name__` is the module's name and the block is skipped. So one file can be both a **library** (other code calls its functions) and a **runnable demo**.

**How this file uses it.** The file ends with a demo that runs only when you start the file directly. Because the file imports no other project file, it works alone.

```python
# line 80
if __name__ == "__main__":
    print("example: set_text('Settings', 'Search', 'bluetooth')")
```

*Full explanation with example and common mistakes: [[06 - Concepts/Standalone file and demo guard|Standalone file and demo guard]].*

<!-- concepts:end -->

## Windows API and libraries used
- **Third-party libraries:** `pywinauto`
- No network call is made by the code in this file.

## Errors it handles
Unknown control raises LookupError.

## How to call it
```python
pc.ui_control.set_text('Settings', 'Search', 'bluetooth')
```

Names in [[04 - pc_control/pc_control|pc_control.py]]:

| Direct call | Guarded call with logging | Function in this file |
|---|---|---|
| `pc.ui_control.set_text(...)` | `pc.run("ui_control.set_text", ...)` | `set_text()` |

> [!note] `set_text` is a **medium** action: it asks for confirmation only when safe mode is `strict`.

## Run this file alone
```powershell
cd ui_control
python set_text.py
```
Most demos wait 3 seconds first, so you can click into a text box; the demo then uses the real mouse, keyboard or screen.

## Core code
```python
def set_text(window_title, name, text, control_type=None):
    c = need_control(window_title, name, control_type)
    try:
        c.set_edit_text(text)
        return True
    except Exception:
        pass
    c.click_input()
    send_keys("^a{BACKSPACE}")
    send_keys(escape_keys(text), pause=0.01)
    return True
```

> [!example]- Full code of set_text.py (81 lines)
> ```python
> """set_text.py - fill a textbox inside a window.
>
> Standalone file. Run it with:  python set_text.py
> Needs pywinauto (already installed: pip install pywinauto).
> set_text("Settings", "Search", "bluetooth")
> Replaces whatever was in the box. If the box cannot be filled directly, it clicks into
> the box, clears it and types the text.
> """
> from pywinauto.keyboard import send_keys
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
> def escape_keys(text):
>     return "".join("{%s}" % ch if ch in "+^%~(){}[]" else ch for ch in text).replace(" ", "{SPACE}")
>
>
> def set_text(window_title, name, text, control_type=None):
>     c = need_control(window_title, name, control_type)
>     try:
>         c.set_edit_text(text)
>         return True
>     except Exception:
>         pass
>     c.click_input()
>     send_keys("^a{BACKSPACE}")
>     send_keys(escape_keys(text), pause=0.01)
>     return True
>
>
> if __name__ == "__main__":
>     print("example: set_text('Settings', 'Search', 'bluetooth')")
> ```

## Tests
Checked by [[tests/test_ui_control|test_ui_control.py]], [[tests/test_pc_control|test_pc_control.py]]. See [[02 - Overview/Tests overview]].

## Related
- [[keyboard/type_text]] - typing into whatever has focus
- [[ui_control/get_text]] - read it back
- Same folder: [[ui_control/list_controls]], [[ui_control/click_control]], [[ui_control/get_text]], [[ui_control/select_item]], [[ui_control/check_control]], [[ui_control/uncheck_control]], [[ui_control/expand_control]], [[ui_control/wait_for_control]]
- Folder overview: [[03 - Folder overviews/Folder - ui_control]] · Home: [[00 - MAIN INFO]]
