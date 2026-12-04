---
title: "Input validation"
aliases:
  - "Input validation"
type: "concept"
kind: "Programming idea"
used-in-files: 71
tags:
  - "voice-pc-assistant"
  - "concept"
---
# Input validation

> *Check first, act second.* Before a function presses a key, moves the cursor, deletes a file or starts a program, it checks that every argument makes sense.

*Programming idea* · used by **71** files of this project · [[06 - Concepts/Concepts index|all concepts]] · Home: [[00 - MAIN INFO]]

## What it is
*Check first, act second.* Before a function presses a key, moves the cursor, deletes a file or starts a program, it checks that every argument makes sense. A wrong command then stops with a clear error message instead of doing something half-way or something unwanted. The checks use `isinstance(...)` and `raise TypeError(...)` / `raise ValueError(...)`.

**Which error for which mistake.** `TypeError` = the value is the wrong *kind* (text where a number is needed). `ValueError` = the kind is right but the value is not allowed (a negative duration, an unknown button name, an empty title).

**The `bool` trap.** In Python `True` is a kind of integer (`isinstance(True, int)` is `True`), so `click(clicks=True)` would otherwise sneak through as `1`. The project explicitly rejects `bool` wherever a number is expected.

**The NaN trap.** *Not-a-number* is the only value that is not equal to itself, so the check `value != value` catches it.

**Why it matters for an assistant.** Later, a language model will produce the arguments. Strict checks mean a wrong guess can never turn into a wrong action on the PC.

## A small example
```python
def set_volume(percent):
    if isinstance(percent, bool) or not isinstance(percent, (int, float)) or percent != percent:
        raise TypeError("percent must be a number, got %r" % (percent,))
    percent = max(0, min(100, percent))      # clamp to the allowed range
    ...
```

## Common mistakes and limits
- A check placed after the action is useless; validation must come first.
- A very long list of checks is a sign the function does too much; each file here keeps its checks short.

## How this project uses it
This idea is used all over the project, so the files are listed by folder. Each file's own note explains exactly how it uses it, with the real lines of code.

- **mouse:** [[mouse/click|click.py]], [[mouse/drag|drag.py]], [[mouse/hold_release|hold_release.py]], [[mouse/move|move.py]], [[mouse/scroll|scroll.py]]
- **keyboard:** [[keyboard/hold_key|hold_key.py]], [[keyboard/hotkey|hotkey.py]], [[keyboard/paste_text|paste_text.py]], [[keyboard/press_key|press_key.py]], [[keyboard/release_key|release_key.py]], [[keyboard/type_text|type_text.py]]
- **screen:** [[screen/find_image|find_image.py]], [[screen/find_text|find_text.py]], [[screen/read_text|read_text.py]], [[screen/screenshot|screenshot.py]], [[screen/wait_for_image|wait_for_image.py]], [[screen/wait_for_text|wait_for_text.py]]
- **window:** [[window/close_window|close_window.py]], [[window/find_window|find_window.py]], [[window/focus_window|focus_window.py]], [[window/maximize_window|maximize_window.py]], [[window/minimize_window|minimize_window.py]], [[window/move_window|move_window.py]], [[window/resize_window|resize_window.py]], [[window/restore_window|restore_window.py]], [[window/wait_for_window|wait_for_window.py]]
- **ui_control:** [[ui_control/check_control|check_control.py]], [[ui_control/click_control|click_control.py]], [[ui_control/expand_control|expand_control.py]], [[ui_control/get_text|get_text.py]], [[ui_control/list_controls|list_controls.py]], [[ui_control/select_item|select_item.py]], [[ui_control/set_text|set_text.py]], [[ui_control/uncheck_control|uncheck_control.py]], [[ui_control/wait_for_control|wait_for_control.py]]
- **apps:** [[apps/find_app|find_app.py]], [[apps/is_running|is_running.py]], [[apps/kill|kill.py]], [[apps/launch|launch.py]], [[apps/open_url|open_url.py]]
- **browser:** [[browser/click_element|click_element.py]], [[browser/close_tab|close_tab.py]], [[browser/goto_url|goto_url.py]], [[browser/open_default_browser|open_default_browser.py]], [[browser/read_page_text|read_page_text.py]], [[browser/start_browser|start_browser.py]], [[browser/switch_tab|switch_tab.py]], [[browser/type_in_element|type_in_element.py]], [[browser/wait_for_element|wait_for_element.py]]
- **clipboard:** [[clipboard/copy_selection|copy_selection.py]], [[clipboard/set_clipboard|set_clipboard.py]]
- **system:** [[system/brightness_control|brightness_control.py]], [[system/restart_pc|restart_pc.py]], [[system/screenshot_save|screenshot_save.py]], [[system/set_volume|set_volume.py]], [[system/shutdown_pc|shutdown_pc.py]]
- **files:** [[files/copy_file|copy_file.py]], [[files/create_file|create_file.py]], [[files/create_folder|create_folder.py]], [[files/delete_file|delete_file.py]], [[files/move_file|move_file.py]], [[files/read_file|read_file.py]], [[files/rename_file|rename_file.py]], [[files/search_file|search_file.py]], [[files/write_file|write_file.py]]
- **control:** [[control/kill_switch|kill_switch.py]], [[control/retry|retry.py]], [[control/safe_mode|safe_mode.py]], [[control/wait_until|wait_until.py]]
- **tests:** [[tests/test_control|test_control.py]]
- **other:** [[04 - pc_control/pc_control|pc_control.py]]

## Related concepts
[[06 - Concepts/try except finally|try / except / finally]] · [[06 - Concepts/pytest|pytest (the test framework)]]

## Where to learn more
Python documentation: built-in exceptions. (Search for that name; the official documentation is the reference.)
