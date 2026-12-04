---
title: "time: pausing and polling"
aliases:
  - "time: pausing and polling"
  - "time - pausing and polling"
type: "concept"
kind: "Python standard library"
used-in-files: 41
tags:
  - "voice-pc-assistant"
  - "concept"
---
# time: pausing and polling

> `time.sleep(seconds)` pauses the program, and `time.time()` reads the clock.

*Python standard library* · used by **41** files of this project · [[06 - Concepts/Concepts index|all concepts]] · Home: [[00 - MAIN INFO]]

## What it is
`time.sleep(seconds)` pauses the program, and `time.time()` reads the clock. Together they make two patterns used all over this project: a **short pause** so another program has time to react (for example 0.05 s after moving the cursor), and **polling** - checking something again and again until it is true or a deadline passes (for example waiting for a window to open).

**Why pauses are needed.** The assistant acts faster than programs react. If it moves the mouse and clicks in the same instant, the target window may not have noticed the cursor yet. A tiny `sleep` gives the other program time.

**The polling pattern.** `end = time.time() + timeout`, then loop: check the condition; if true, return; if `time.time() >= end`, give up and return `None`; otherwise `sleep(interval)` and check again. The `interval` keeps the loop from using the whole processor.

**Timeout of 0.** The functions that poll (`wait_for_window`, `wait_for_text`, `wait_until` ...) check at least once even with a timeout of 0, so "wait 0 seconds" means "look once".

**`time.strftime`.** Formats the current date and time as text; used to name screenshot files and log lines.

## A small example
```python
import time

def wait_until_true(check, timeout=10, interval=0.3):
    end = time.time() + timeout          # the deadline
    while True:
        value = check()
        if value:
            return value                 # success
        if time.time() >= end:
            return None                  # gave up
        time.sleep(interval)             # rest, then look again
```

## Common mistakes and limits
- `time.time()` follows the wall clock, which can jump if the clock is changed; for short waits this is fine.
- Sleeping blocks the program: nothing else in that thread runs during the pause.
- A too-short interval wastes processor time; a too-long one makes the assistant feel slow.

## How this project uses it
This idea is used all over the project, so the files are listed by folder. Each file's own note explains exactly how it uses it, with the real lines of code.

- **mouse:** [[mouse/click|click.py]], [[mouse/drag|drag.py]], [[mouse/move|move.py]]
- **keyboard:** [[keyboard/hold_key|hold_key.py]], [[keyboard/hotkey|hotkey.py]], [[keyboard/media_keys|media_keys.py]], [[keyboard/paste_text|paste_text.py]], [[keyboard/press_key|press_key.py]], [[keyboard/type_text|type_text.py]]
- **screen:** [[screen/get_pixel_color|get_pixel_color.py]], [[screen/wait_for_image|wait_for_image.py]], [[screen/wait_for_text|wait_for_text.py]]
- **window:** [[window/focus_window|focus_window.py]], [[window/get_active_window|get_active_window.py]], [[window/wait_for_window|wait_for_window.py]]
- **ui_control:** [[ui_control/select_item|select_item.py]], [[ui_control/wait_for_control|wait_for_control.py]]
- **browser:** [[browser/start_browser|start_browser.py]]
- **clipboard:** [[clipboard/copy_selection|copy_selection.py]], [[clipboard/get_clipboard|get_clipboard.py]], [[clipboard/paste|paste.py]], [[clipboard/set_clipboard|set_clipboard.py]]
- **files:** [[files/search_file|search_file.py]]
- **control:** [[control/kill_switch|kill_switch.py]], [[control/retry|retry.py]], [[control/wait|wait.py]], [[control/wait_until|wait_until.py]]
- **tests:** [[tests/conftest|conftest.py]], [[tests/test_apps|test_apps.py]], [[tests/test_browser|test_browser.py]], [[tests/test_clipboard|test_clipboard.py]], [[tests/test_control|test_control.py]], [[tests/test_keyboard|test_keyboard.py]], [[tests/test_mouse|test_mouse.py]], [[tests/test_open_app|test_open_app.py]], [[tests/test_pc_control|test_pc_control.py]], [[tests/test_screen|test_screen.py]], [[tests/test_ui_control|test_ui_control.py]], [[tests/test_window|test_window.py]]
- **other:** [[05 - Other files and folders/hello2.py|hello2.py]], [[05 - Other files and folders/hello3.py|hello3.py]]

## Related concepts
[[06 - Concepts/threading|threading]] · [[06 - Concepts/try except finally|try / except / finally]]

## Where to learn more
Python documentation: the `time` module. (Search for that name; the official documentation is the reference.)
