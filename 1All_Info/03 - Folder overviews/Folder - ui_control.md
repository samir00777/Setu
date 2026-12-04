---
title: "Folder - ui_control"
aliases:
  - "ui_control folder"
type: "folder-overview"
project-folder: "ui_control"
files: 9
lines: 712
tags:
  - "voice-pc-assistant"
  - "folder-overview"
  - "folder/ui_control"
---
# Folder: ui_control

> ui_control - press buttons and fill boxes inside apps

Project path `ui_control/` · 9 standalone files · 712 lines of code in total.

## The idea
Clicking at fixed pixel positions breaks as soon as a window moves or the screen resolution changes. Windows has a better way: UI Automation (UIA). Every button, text box, checkbox, menu and tab in a program publishes its name, type and abilities ('patterns' such as Invoke, Value, Toggle, ExpandCollapse). These files use the pywinauto library on top of UIA, so the assistant can say 'press the button named Send' and it works wherever the window is.

Common rules of all files here: the window is found by part of its title (any case), a control by its name or its automation id (an exact name wins over a partial one), and an optional control_type such as 'Button' narrows the search. An unknown window or control raises LookupError; an empty window title or control name raises ValueError. Each file carries its own copy of the small helpers get_window, find_control, need_control and describe so that it works alone.

## Files in this folder
| File | Functions | What it does |
|---|---|---|
| [[ui_control/list_controls\|list_controls.py]] | `list_controls` | Lists every button, text box, menu and tab in a window - the first thing to run for an app you have never automated. |
| [[ui_control/click_control\|click_control.py]] | `click_control` | Presses a named button, or clicks any control, inside a window. |
| [[ui_control/set_text\|set_text.py]] | `set_text`, `escape_keys` | Fills a text box, replacing what was in it. |
| [[ui_control/get_text\|get_text.py]] | `get_text` | Reads the text of a control: a label, a text box, a button. |
| [[ui_control/select_item\|select_item.py]] | `select_item` | Chooses an item in a dropdown, list or tab strip. |
| [[ui_control/check_control\|check_control.py]] | `check_control`, `is_checked`, `toggle_state` | Ticks a checkbox or switches a toggle on, and reads its state. |
| [[ui_control/uncheck_control\|uncheck_control.py]] | `uncheck_control` | Unticks a checkbox or switches a toggle off. |
| [[ui_control/expand_control\|expand_control.py]] | `expand_control`, `collapse_control`, `run_on` | Opens (expands) or closes (collapses) a dropdown, menu or tree item. |
| [[ui_control/wait_for_control\|wait_for_control.py]] | `wait_for_control` | Waits until a control exists in a window. |

## Names in pc_control.py
| Direct call | Guarded call |
|---|---|
| `pc.ui_control.list_controls(...)` | `pc.run("ui_control.list_controls", ...)` |
| `pc.ui_control.click_control(...)` | `pc.run("ui_control.click_control", ...)` |
| `pc.ui_control.set_text(...)` | `pc.run("ui_control.set_text", ...)` |
| `pc.ui_control.get_text(...)` | `pc.run("ui_control.get_text", ...)` |
| `pc.ui_control.select_item(...)` | `pc.run("ui_control.select_item", ...)` |
| `pc.ui_control.check_control(...)` | `pc.run("ui_control.check_control", ...)` |
| `pc.ui_control.is_checked(...)` | `pc.run("ui_control.is_checked", ...)` |
| `pc.ui_control.uncheck_control(...)` | `pc.run("ui_control.uncheck_control", ...)` |
| `pc.ui_control.expand_control(...)` | `pc.run("ui_control.expand_control", ...)` |
| `pc.ui_control.collapse_control(...)` | `pc.run("ui_control.collapse_control", ...)` |
| `pc.ui_control.wait_for_control(...)` | `pc.run("ui_control.wait_for_control", ...)` |

## What this folder is built on
- **Windows functions:** none
- **Third-party libraries:** `pywinauto`

## Tests
[[tests/test_ui_control|test_ui_control.py]] · registry checks in [[tests/test_pc_control]].
<!-- concepts-folder:start -->
## Concepts used in this folder
- [[06 - Concepts/pywinauto and UI Automation|pywinauto and UI Automation (pressing buttons by name)]]
- [[06 - Concepts/time - pausing and polling|time: pausing and polling]]
- [[06 - Concepts/Input validation|Input validation]]
- [[06 - Concepts/Standalone file and demo guard|The standalone file and its demo guard]]

Each file's note explains how it uses them, with the real lines of code.
<!-- concepts-folder:end -->


Home: [[00 - MAIN INFO]] · How the files connect: [[04 - pc_control/pc_control]]
