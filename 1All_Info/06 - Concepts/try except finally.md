---
title: "try / except / finally"
aliases:
  - "try / except / finally"
  - "try except finally"
type: "concept"
kind: "Python language"
used-in-files: 41
tags:
  - "voice-pc-assistant"
  - "concept"
---
# try / except / finally

> `try` runs code that might fail.

*Python language* · used by **41** files of this project · [[06 - Concepts/Concepts index|all concepts]] · Home: [[00 - MAIN INFO]]

## What it is
`try` runs code that might fail. `except` catches a failure, and `finally` is a block that runs **no matter what** - whether the code succeeded, failed or returned early. This project relies on `finally` for one important promise: *whatever you pressed, you let go*. A key, a mouse button, a clipboard, a temporary file or a browser connection is always released, even if an error happens in the middle.

**Typical use here.** `hotkey(...)` presses keys and releases them in `finally`; `drag(...)` holds the mouse button and releases it in `finally`; the OCR reader creates temporary files and deletes them in `finally`; the browser helper detaches its short debugging session from a tab in `finally`.

**`except Exception` versus Ctrl+C.** `except Exception` catches ordinary errors but not `KeyboardInterrupt` (the user pressing Ctrl+C) or `SystemExit`, so a retry loop never swallows a user's attempt to stop it.

**`raise ... from None`.** When a low-level error is replaced by a clearer one, `from None` hides the confusing original so the user sees only the readable message.

**The family of errors used.** `TypeError` (wrong kind of value), `ValueError` (right kind, wrong value), `LookupError` (something not found), `RuntimeError` (could not be done), `OSError` and its children `FileNotFoundError`, `FileExistsError`, `PermissionError`.

## A small example
```python
def press_and_always_release():
    key_down()                  # something is now "held"
    try:
        do_something_that_may_fail()
    finally:
        key_up()                # ALWAYS runs, even after an error or return
```

## Common mistakes and limits
- Code in `finally` must itself be safe; if it fails, the original error can be hidden.
- Catching `Exception` everywhere hides bugs; the project catches only the specific errors it can handle.

## How this project uses it
This idea is used all over the project, so the files are listed by folder. Each file's own note explains exactly how it uses it, with the real lines of code.

- **mouse:** [[mouse/drag|drag.py]]
- **keyboard:** [[keyboard/hotkey|hotkey.py]]
- **screen:** [[screen/find_text|find_text.py]], [[screen/get_pixel_color|get_pixel_color.py]], [[screen/read_text|read_text.py]], [[screen/wait_for_text|wait_for_text.py]]
- **window:** [[window/close_window|close_window.py]], [[window/find_window|find_window.py]], [[window/focus_window|focus_window.py]], [[window/get_active_window|get_active_window.py]], [[window/list_windows|list_windows.py]], [[window/maximize_window|maximize_window.py]], [[window/minimize_window|minimize_window.py]], [[window/move_window|move_window.py]], [[window/resize_window|resize_window.py]], [[window/restore_window|restore_window.py]], [[window/wait_for_window|wait_for_window.py]]
- **browser:** [[browser/click_element|click_element.py]], [[browser/close_tab|close_tab.py]], [[browser/goto_url|goto_url.py]], [[browser/new_tab|new_tab.py]], [[browser/read_page_text|read_page_text.py]], [[browser/stop_browser|stop_browser.py]], [[browser/switch_tab|switch_tab.py]], [[browser/type_in_element|type_in_element.py]], [[browser/wait_for_element|wait_for_element.py]]
- **clipboard:** [[clipboard/copy_selection|copy_selection.py]], [[clipboard/get_clipboard|get_clipboard.py]], [[clipboard/set_clipboard|set_clipboard.py]]
- **system:** [[system/bluetooth_control|bluetooth_control.py]], [[system/wifi_control|wifi_control.py]]
- **tests:** [[tests/test_apps|test_apps.py]], [[tests/test_browser|test_browser.py]], [[tests/test_clipboard|test_clipboard.py]], [[tests/test_control|test_control.py]], [[tests/test_keyboard|test_keyboard.py]], [[tests/test_mouse|test_mouse.py]], [[tests/test_open_app|test_open_app.py]], [[tests/test_pc_control|test_pc_control.py]], [[tests/test_system|test_system.py]], [[tests/test_window|test_window.py]]

## Related concepts
[[06 - Concepts/Input validation|Input validation]] · [[06 - Concepts/tempfile|tempfile (temporary folders)]] · [[06 - Concepts/Mouse events|Mouse events (mouse_event)]]

## Where to learn more
Python documentation: errors and exceptions. (Search for that name; the official documentation is the reference.)
