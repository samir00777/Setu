---
title: "The Windows API (user32, kernel32, gdi32 ...)"
aliases:
  - "The Windows API (user32, kernel32, gdi32 ...)"
  - "Windows API"
type: "concept"
kind: "Windows"
used-in-files: 43
tags:
  - "voice-pc-assistant"
  - "concept"
---
# The Windows API (user32, kernel32, gdi32 ...)

> The *Windows API* (also called Win32) is the set of thousands of functions Windows offers to programs: open windows, read keys, draw pixels, query processes, change power state.

*Windows* · used by **43** files of this project · [[06 - Concepts/Concepts index|all concepts]] · Home: [[00 - MAIN INFO]]

## What it is
The *Windows API* (also called Win32) is the set of thousands of functions Windows offers to programs: open windows, read keys, draw pixels, query processes, change power state. They live in system libraries. This project calls only the handful it needs, always through `ctypes`, and every call is explained in the table of each file.

**Library meanings.** `user32` = windows, mouse, keyboard, clipboard. `kernel32` = processes, memory, handles. `gdi32` = graphics, pixels. `dwmapi` = Desktop Window Manager (how windows are composed). `shcore` = display scaling (DPI). `powrprof` = power states.

**Names ending in `W`.** `GetWindowTextW` is the *wide* (Unicode) version of a function; the `A` version would use old 8-bit text. The project always uses the `W` versions so any language works.

**Handles.** Windows gives programs numbers called handles to refer to things it owns: a window handle (`hwnd`), a process handle, a device context. A handle opened with `OpenProcess` must be closed with `CloseHandle`.

**Return values.** Many functions return a non-zero number for success and 0 for failure. The wrapper code turns that into Python values (`True`/`False`, `None`) or an error.

## A small example
```python
import ctypes

user32 = ctypes.windll.user32
width = user32.GetSystemMetrics(0)    # screen width in pixels
height = user32.GetSystemMetrics(1)   # screen height in pixels
print(width, height)                  # 1920 1080 on this PC
```

## Common mistakes and limits
- The API is old and C-shaped (numbers, flags, pointers); that is why every file validates arguments before calling it.
- Some calls only work for programs at the same or lower privilege level; a normal program cannot control an administrator window.

## How this project uses it
This idea is used all over the project, so the files are listed by folder. Each file's own note explains exactly how it uses it, with the real lines of code.

- **mouse:** [[mouse/click|click.py]], [[mouse/drag|drag.py]], [[mouse/hold_release|hold_release.py]], [[mouse/move|move.py]], [[mouse/scroll|scroll.py]]
- **keyboard:** [[keyboard/hold_key|hold_key.py]], [[keyboard/hotkey|hotkey.py]], [[keyboard/media_keys|media_keys.py]], [[keyboard/paste_text|paste_text.py]], [[keyboard/press_key|press_key.py]], [[keyboard/release_key|release_key.py]], [[keyboard/type_text|type_text.py]]
- **screen:** [[screen/find_image|find_image.py]], [[screen/find_text|find_text.py]], [[screen/get_pixel_color|get_pixel_color.py]], [[screen/get_screen_size|get_screen_size.py]], [[screen/read_text|read_text.py]], [[screen/screenshot|screenshot.py]], [[screen/wait_for_image|wait_for_image.py]], [[screen/wait_for_text|wait_for_text.py]]
- **window:** [[window/close_window|close_window.py]], [[window/find_window|find_window.py]], [[window/focus_window|focus_window.py]], [[window/get_active_window|get_active_window.py]], [[window/list_windows|list_windows.py]], [[window/maximize_window|maximize_window.py]], [[window/minimize_window|minimize_window.py]], [[window/move_window|move_window.py]], [[window/resize_window|resize_window.py]], [[window/restore_window|restore_window.py]], [[window/wait_for_window|wait_for_window.py]]
- **apps:** [[apps/is_running|is_running.py]]
- **clipboard:** [[clipboard/copy_selection|copy_selection.py]], [[clipboard/get_clipboard|get_clipboard.py]], [[clipboard/paste|paste.py]], [[clipboard/set_clipboard|set_clipboard.py]]
- **system:** [[system/lock_pc|lock_pc.py]], [[system/screenshot_save|screenshot_save.py]], [[system/sleep_pc|sleep_pc.py]]
- **control:** [[control/kill_switch|kill_switch.py]]
- **tests:** [[tests/conftest|conftest.py]], [[tests/test_control|test_control.py]]
- **other:** [[05 - Other files and folders/hello2.py|hello2.py]]

## Related concepts
[[06 - Concepts/ctypes|ctypes (calling Windows from Python)]] · [[06 - Concepts/Windows and handles|Windows, handles and window states]] · [[06 - Concepts/Mouse events|Mouse events (mouse_event)]] · [[06 - Concepts/Keyboard events|Keyboard events (keybd_event and virtual-key codes)]] · [[06 - Concepts/Windows clipboard|The Windows clipboard]]

## Where to learn more
Microsoft Learn: Windows API reference (`user32.h`, `winuser.h`). (Search for that name; the official documentation is the reference.)
