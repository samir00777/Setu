---
title: "hello3.py"
type: "other-code"
concepts:
  - "[[06 - Concepts/pywinauto and UI Automation]]"
  - "[[06 - Concepts/pywin32]]"
  - "[[06 - Concepts/time - pausing and polling]]"
tags:
  - "voice-pc-assistant"
  - "other-files"
source: "C:\\Users\\samir\\OneDrive\\Desktop\\BBT\\Voice-Controlled PC Assistant\\hello3.py"
---
# hello3.py

> One of your earlier experiment scripts. Project path `hello3.py` (34 lines). **Not used by the project.**

## What it does
Looks for the Windows taskbar (`Shell_TrayWnd`, and the second-monitor taskbar), finds the button named *Start* with UI Automation and clicks it; if it is not found it presses the Windows key. An early test of UI control - the idea behind [[ui_control/click_control]].

<!-- concepts:start -->
## Concepts explained

> [!info] What this section is
> It explains, in plain language, every tool, library and Windows idea this file relies on. For each one you get **what it is**, then **exactly how this file uses it**, with the real lines of code. Longer versions with examples and common mistakes are in the concept notes (folder `06 - Concepts`).

**In this file:** [[06 - Concepts/pywinauto and UI Automation|pywinauto and UI Automation (pressing buttons by name)]] · [[06 - Concepts/pywin32|pywin32 (win32gui)]] · [[06 - Concepts/time - pausing and polling|time: pausing and polling]]

### 1. pywinauto and UI Automation (pressing buttons by name)

**What it is.** Clicking at fixed pixel positions breaks as soon as a window moves. **UI Automation (UIA)** is the Windows interface in which every button, text box, checkbox, menu and tab publishes its **name**, its **type** and its **abilities** (called *patterns*). `pywinauto` is a Python library on top of UIA. With it the assistant can say *press the button named Send* and it works wherever the window is, without moving the mouse.

**How this file uses it.** An early experiment: it wraps the taskbar window in a pywinauto object (`UIAWrapper(UIAElementInfo(hwnd))`), looks through its `Button` controls for the one named *Start* (or with automation id `StartButton`), and clicks the middle of its rectangle with `pywinauto.mouse.click`. If it is not found it presses the Windows key with `send_keys`.

**In the code:**

```python
# line 3
from pywinauto import mouse

# line 4
from pywinauto.keyboard import send_keys

# line 5
from pywinauto.uia_element_info import UIAElementInfo

# line 6
from pywinauto.controls.uiawrapper import UIAWrapper

# line 16
        for btn in taskbar.descendants(control_type="Button"):
```

*Full explanation with example and common mistakes: [[06 - Concepts/pywinauto and UI Automation|pywinauto and UI Automation]].*

### 2. pywin32 (win32gui)

**What it is.** `pywin32` is a Python wrapper around many Windows functions. The experiment `hello3.py` uses its `win32gui.FindWindow(class_name, None)` to find the taskbar window. The project's own files do not use pywin32; they call the same kind of Windows functions through `ctypes` instead, so nothing extra has to be installed.

**How this file uses it.** `win32gui.FindWindow(cls, None)` looks up a top-level window by its class name: `Shell_TrayWnd` (the main taskbar) and `Shell_SecondaryTrayWnd` (the taskbar on a second monitor). It returns a window handle, or 0 if there is none.

**In the code:**

```python
# line 2
import win32gui

# line 11
        hwnd = win32gui.FindWindow(cls, None)
```

*Full explanation with example and common mistakes: [[06 - Concepts/pywin32|pywin32]].*

### 3. time: pausing and polling

**What it is.** `time.sleep(seconds)` pauses the program, and `time.time()` reads the clock. Together they make two patterns used all over this project: a **short pause** so another program has time to react (for example 0.05 s after moving the cursor), and **polling** - checking something again and again until it is true or a deadline passes (for example waiting for a window to open).

**How this file uses it.** This file uses `time.sleep(...)` pauses so the other program has time to react or so a waiting loop does not use the whole processor.

**In the code:**

```python
# line 23
time.sleep(1)
```

*Full explanation with example and common mistakes: [[06 - Concepts/time - pausing and polling|time - pausing and polling]].*

<!-- concepts:end -->

> [!example]- Full code of hello3.py
> ```python
> import time
> import win32gui
> from pywinauto import mouse
> from pywinauto.keyboard import send_keys
> from pywinauto.uia_element_info import UIAElementInfo
> from pywinauto.controls.uiawrapper import UIAWrapper
>
> def find_start_button():
>     # Main taskbar plus the taskbar on a second monitor, if any
>     for cls in ("Shell_TrayWnd", "Shell_SecondaryTrayWnd"):
>         hwnd = win32gui.FindWindow(cls, None)
>         print(f"{cls}: handle = {hwnd}")
>         if not hwnd:
>             continue
>         taskbar = UIAWrapper(UIAElementInfo(hwnd))
>         for btn in taskbar.descendants(control_type="Button"):
>             name = btn.window_text()
>             auto_id = btn.element_info.automation_id
>             if auto_id == "StartButton" or name.strip().lower() == "start":
>                 return btn
>     return None
>
> time.sleep(1)
> btn = find_start_button()
>
> if btn:
>     rect = btn.rectangle()
>     x, y = rect.mid_point().x, rect.mid_point().y
>     print("Start button at:", rect)
>     mouse.click(button="left", coords=(x, y))
>     print("Clicked Start button")
> else:
>     print("Start button not found, pressing the Windows key instead")
>     send_keys("{VK_LWIN}")
> ```

Home: [[00 - MAIN INFO]] · All items: [[02 - Overview/Project structure]]
