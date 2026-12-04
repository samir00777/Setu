---
title: "pywinauto and UI Automation (pressing buttons by name)"
aliases:
  - "pywinauto and UI Automation (pressing buttons by name)"
  - "pywinauto and UI Automation"
type: "concept"
kind: "Third-party library"
used-in-files: 10
tags:
  - "voice-pc-assistant"
  - "concept"
---
# pywinauto and UI Automation (pressing buttons by name)

> Clicking at fixed pixel positions breaks as soon as a window moves.

*Third-party library* · used by **10** files of this project · [[06 - Concepts/Concepts index|all concepts]] · Home: [[00 - MAIN INFO]]

## What it is
Clicking at fixed pixel positions breaks as soon as a window moves. **UI Automation (UIA)** is the Windows interface in which every button, text box, checkbox, menu and tab publishes its **name**, its **type** and its **abilities** (called *patterns*). `pywinauto` is a Python library on top of UIA. With it the assistant can say *press the button named Send* and it works wherever the window is, without moving the mouse.

**Finding things.** `Desktop(backend="uia").windows()` lists the windows; `window.descendants(control_type=...)` lists the controls inside; each control has `element_info.name`, `.control_type` and `.automation_id`.

**Patterns.** *Invoke* presses a button (`control.invoke()`); *Value* sets a text box (`set_edit_text`); *Toggle* ticks a checkbox (`toggle()`, `get_toggle_state()`); *Selection* chooses an item (`select(item)`); *ExpandCollapse* opens a dropdown (`expand()`, `collapse()`).

**Fallback.** `click_input()` moves the real mouse to the control and clicks, for controls that have no Invoke pattern.

**Errors.** A control without the needed pattern raises `NoPatternInterfaceError`; the project turns it into a readable `RuntimeError`.

## A small example
```python
from pywinauto import Desktop

window = Desktop(backend="uia").window(title_re=".*Calculator.*")
button = window.child_window(title="Seven", control_type="Button")
button.invoke()                 # presses it, no mouse movement
```

## Common mistakes and limits
- Some apps (parts of chat and game clients) expose few or no controls to UI Automation.
- Names can change with the app's language.

## How this project uses it
| File | How it uses it |
|---|---|
| [[05 - Other files and folders/hello3.py\|hello3.py]] | An early experiment: it wraps the taskbar window in a pywinauto object (`UIAWrapper(UIAElementInfo(hwnd))`), looks through its `Button` controls for the one named \*Start\* (or with automation id `StartButton`), and clicks the middle of its ... |
| [[ui_control/check_control\|check_control.py]] | Uses the Toggle pattern: `get_toggle_state()` (0 off, 1 on, 2 in between) and `toggle()`. |
| [[ui_control/click_control\|click_control.py]] | Refuses a disabled control (`is_enabled()`), then tries the Invoke pattern (`control.invoke()`), which presses the button through Windows without moving the mouse. |
| [[ui_control/expand_control\|expand_control.py]] | Uses the ExpandCollapse pattern through `expand()` and `collapse()`. |
| [[ui_control/get_text\|get_text.py]] | Tries the Value pattern (`get_value()`); if there is none it returns the control's visible text, and finally its name. |
| [[ui_control/list_controls\|list_controls.py]] | Walks `window.descendants(...)` and describes every control that has a name or automation id: name, type, automation id, enabled, and its rectangle. |
| [[ui_control/select_item\|select_item.py]] | Tries the Selection pattern directly (`control.select(item)`). |
| [[ui_control/set_text\|set_text.py]] | First the Value pattern: `control.set_edit_text(text)` sets the text directly. |
| [[ui_control/uncheck_control\|uncheck_control.py]] | The mirror image of `check_control`: reads `get_toggle_state()` and calls `toggle()` only when the box is on. |
| [[ui_control/wait_for_control\|wait_for_control.py]] | Repeats the control search every `interval` seconds. |

## Related concepts
[[06 - Concepts/Windows and handles|Windows, handles and window states]] · [[06 - Concepts/Mouse events|Mouse events (mouse_event)]]

## Where to learn more
pywinauto documentation; Microsoft Learn: UI Automation overview. (Search for that name; the official documentation is the reference.)
