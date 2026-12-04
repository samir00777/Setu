---
title: "ctypes (calling Windows from Python)"
aliases:
  - "ctypes (calling Windows from Python)"
  - "ctypes"
type: "concept"
kind: "Python standard library"
used-in-files: 43
tags:
  - "voice-pc-assistant"
  - "concept"
---
# ctypes (calling Windows from Python)

> `ctypes` lets Python call functions that live in Windows' own system libraries (DLL files such as `user32.dll`) without installing anything.

*Python standard library* · used by **43** files of this project · [[06 - Concepts/Concepts index|all concepts]] · Home: [[00 - MAIN INFO]]

## What it is
`ctypes` lets Python call functions that live in Windows' own system libraries (DLL files such as `user32.dll`) without installing anything. `ctypes.windll.user32` loads `user32.dll`; after that `user32.SetCursorPos(100, 200)` is an ordinary-looking Python call that moves the real cursor. This is how the mouse, keyboard, window, clipboard and screen files work.

**DLL.** A *dynamic-link library* is a file of ready-made functions. Windows itself is built from them: `user32` (windows, mouse, keyboard, clipboard), `kernel32` (processes, memory), `gdi32` (drawing and pixels), `dwmapi` (the desktop window manager), `shcore` (display scaling), `powrprof` (power).

**`argtypes` and `restype`.** Python does not know what kind of value a Windows function expects. Writing `user32.GetWindowTextW.argtypes = [wintypes.HWND, wintypes.LPWSTR, ctypes.c_int]` tells ctypes the exact types, so values (especially 64-bit window handles) are passed correctly. A missing declaration can crash or give garbage.

**`wintypes`.** Windows' type names for Python: `HWND` (window handle), `DWORD` (32-bit number), `RECT`, `POINT` and `MSG` (small records), `LPARAM`/`WPARAM` (message values).

**`byref(x)` and `POINTER(T)`.** Many Windows functions *fill in* a value you give them; `byref(rect)` passes the address of `rect` so Windows can write into it.

**`create_unicode_buffer(n)`** makes a text buffer of `n` characters that Windows can fill (a window title, for example).

**Callbacks (`WINFUNCTYPE`).** `EnumWindows` calls *back* a function once for each window. `ctypes.WINFUNCTYPE(...)` wraps a Python function so Windows can call it.

## A small example
```python
import ctypes
from ctypes import wintypes

user32 = ctypes.windll.user32
pt = wintypes.POINT()                       # an empty (x, y) record
user32.GetCursorPos(ctypes.byref(pt))       # Windows fills it in
print(pt.x, pt.y)                           # where the cursor is
```

## Common mistakes and limits
- Windows only. On another operating system `ctypes.windll` does not exist.
- A wrong `argtypes` declaration can crash Python without a helpful message, so the project declares them for every function that takes handles or pointers.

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
[[06 - Concepts/Windows API|The Windows API (user32, kernel32, gdi32 ...)]] · [[06 - Concepts/Screen coordinates and DPI|Screen coordinates and display scaling (DPI)]] · [[06 - Concepts/Windows and handles|Windows, handles and window states]]

## Where to learn more
Python documentation: `ctypes`, `ctypes.wintypes`. (Search for that name; the official documentation is the reference.)
