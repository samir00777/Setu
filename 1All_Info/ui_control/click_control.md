---
title: "click_control.py"
aliases:
  - "click_control.py"
  - "click_control"
type: "code-file"
project-folder: "ui_control"
path: "ui_control/click_control.py"
source: "C:\\Users\\samir\\OneDrive\\Desktop\\BBT\\Voice-Controlled PC Assistant\\ui_control\\click_control.py"
lines: 80
functions:
  - "get_window"
  - "find_control"
  - "need_control"
  - "describe"
  - "click_control"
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
# click_control.py

> Presses a named button, or clicks any control, inside a window.

Part of [[03 - Folder overviews/Folder - ui_control|the ui_control folder]] · Project path `ui_control/click_control.py` · Python 3.11 · 80 lines · **standalone file**: it imports no other project file.

## What it does
Presses a named button, or clicks any control, inside a window.

## Functions
| Function | Signature | Meaning |
|---|---|---|
| `click_control` | `click_control(window_title, name, control_type=None, use_mouse=False)` | True when done. |

## How it works
First the control is found and checked: a disabled control is refused. Then the UIA 'Invoke' pattern is used, which presses the button through Windows itself - the mouse does not move and the window does not even need to be in front. Controls that have no Invoke pattern are clicked in the middle with a real mouse click (click_input). use_mouse=True forces the real click.

<!-- concepts:start -->
## Concepts explained

> [!info] What this section is
> It explains, in plain language, every tool, library and Windows idea this file relies on. For each one you get **what it is**, then **exactly how this file uses it**, with the real lines of code. Longer versions with examples and common mistakes are in the concept notes (folder `06 - Concepts`).

**In this file:** [[06 - Concepts/pywinauto and UI Automation|pywinauto and UI Automation (pressing buttons by name)]] · [[06 - Concepts/Input validation|Input validation]] · [[06 - Concepts/Standalone file and demo guard|The standalone file and its demo guard]]

### 1. pywinauto and UI Automation (pressing buttons by name)

**What it is.** Clicking at fixed pixel positions breaks as soon as a window moves. **UI Automation (UIA)** is the Windows interface in which every button, text box, checkbox, menu and tab publishes its **name**, its **type** and its **abilities** (called *patterns*). `pywinauto` is a Python library on top of UIA. With it the assistant can say *press the button named Send* and it works wherever the window is, without moving the mouse.

**How this file uses it.** Refuses a disabled control (`is_enabled()`), then tries the **Invoke** pattern (`control.invoke()`), which presses the button through Windows without moving the mouse. If the control has no Invoke pattern, it falls back to `click_input()`, a real mouse click in the middle of the control. The window is found with `Desktop(backend="uia").windows()` by part of its title; the control by its name or automation id (an exact name wins over a partial one).

**In the code:**

```python
# line 13
from pywinauto import Desktop

# line 21
    for w in Desktop(backend="uia").windows():

# line 37
    for c in window.descendants(**kwargs):

# line 70
            c.invoke()

# line 74
    c.click_input()
```

*Full explanation with example and common mistakes: [[06 - Concepts/pywinauto and UI Automation|pywinauto and UI Automation]].*

### 2. Input validation

**What it is.** *Check first, act second.* Before a function presses a key, moves the cursor, deletes a file or starts a program, it checks that every argument makes sense. A wrong command then stops with a clear error message instead of doing something half-way or something unwanted. The checks use `isinstance(...)` and `raise TypeError(...)` / `raise ValueError(...)`.

**How this file uses it.** Before anything is done, the file checks its arguments and raises a clear error for a wrong one. The errors it can raise by itself are listed below.

- line 19: `ValueError` - window title is empty
- line 24: `LookupError` - no window matches ...
- line 31: `ValueError` - control name is empty
- line 50: `LookupError` - no control ... in window ...
- line 67: `RuntimeError` - control ... is disabled and cannot be clicked

*Full explanation with example and common mistakes: [[06 - Concepts/Input validation|Input validation]].*

### 3. The standalone file and its demo guard

**What it is.** Every project file ends with `if __name__ == "__main__":` followed by a small demo. Python sets the special name `__name__` to `"__main__"` only when the file is **run directly** (`python click.py`). When another program loads the file, `__name__` is the module's name and the block is skipped. So one file can be both a **library** (other code calls its functions) and a **runnable demo**.

**How this file uses it.** The file ends with a demo that runs only when you start the file directly. Because the file imports no other project file, it works alone.

```python
# line 78
if __name__ == "__main__":
    click_control("Calculator", "Seven")
    print("pressed Seven")
```

*Full explanation with example and common mistakes: [[06 - Concepts/Standalone file and demo guard|Standalone file and demo guard]].*

<!-- concepts:end -->

## Windows API and libraries used
- **Third-party libraries:** `pywinauto`
- No network call is made by the code in this file.

## Errors it handles
Disabled control raises RuntimeError (an earlier version reported success and did nothing); unknown control raises LookupError.

## How to call it
```python
pc.ui_control.click_control('Calculator', 'Seven')
pc.ui_control.click_control('WhatsApp', 'Send', control_type='Button')
```

Names in [[04 - pc_control/pc_control|pc_control.py]]:

| Direct call | Guarded call with logging | Function in this file |
|---|---|---|
| `pc.ui_control.click_control(...)` | `pc.run("ui_control.click_control", ...)` | `click_control()` |

## Run this file alone
```powershell
cd ui_control
python click_control.py
```
Most demos wait 3 seconds first, so you can click into a text box; the demo then uses the real mouse, keyboard or screen.

## Core code
```python
def click_control(window_title, name, control_type=None, use_mouse=False):
    c = need_control(window_title, name, control_type)
    if not c.is_enabled():
        raise RuntimeError("control %r is disabled and cannot be clicked" % name)
    if not use_mouse:
        try:
            c.invoke()
            return True
        except Exception:
            pass
    c.click_input()
    return True
```

> [!example]- Full code of click_control.py (80 lines)
> ```python
> """click_control.py - press a named button (or click any control) inside a window.
>
> Standalone file. Run it with:  python click_control.py
> Needs pywinauto (already installed: pip install pywinauto).
> click_control("Calculator", "Seven")
> click_control("WhatsApp", "Send", control_type="Button")
> It presses the button through Windows itself, so the mouse does not move. If that
> is not possible it clicks the middle of the control with the real mouse.
> use_mouse=True forces a real mouse click.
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
> def click_control(window_title, name, control_type=None, use_mouse=False):
>     c = need_control(window_title, name, control_type)
>     if not c.is_enabled():
>         raise RuntimeError("control %r is disabled and cannot be clicked" % name)
>     if not use_mouse:
>         try:
>             c.invoke()
>             return True
>         except Exception:
>             pass
>     c.click_input()
>     return True
>
>
> if __name__ == "__main__":
>     click_control("Calculator", "Seven")
>     print("pressed Seven")
> ```

## Tests
Checked by [[tests/test_ui_control|test_ui_control.py]], [[tests/test_pc_control|test_pc_control.py]]. See [[02 - Overview/Tests overview]].

## Related
- [[ui_control/list_controls]] - find the control names
- [[mouse/click]] - coordinates instead of names
- Same folder: [[ui_control/list_controls]], [[ui_control/set_text]], [[ui_control/get_text]], [[ui_control/select_item]], [[ui_control/check_control]], [[ui_control/uncheck_control]], [[ui_control/expand_control]], [[ui_control/wait_for_control]]
- Folder overview: [[03 - Folder overviews/Folder - ui_control]] · Home: [[00 - MAIN INFO]]
