---
title: "Screen coordinates and display scaling (DPI)"
aliases:
  - "Screen coordinates and display scaling (DPI)"
  - "Screen coordinates and DPI"
type: "concept"
kind: "Windows"
used-in-files: 26
tags:
  - "voice-pc-assistant"
  - "concept"
---
# Screen coordinates and display scaling (DPI)

> Positions on the screen are counted in **pixels** from the top-left corner: x grows to the right, y grows **down**.

*Windows* · used by **26** files of this project · [[06 - Concepts/Concepts index|all concepts]] · Home: [[00 - MAIN INFO]]

## What it is
Positions on the screen are counted in **pixels** from the top-left corner: x grows to the right, y grows **down**. On a PC with display scaling (for example 125 %), Windows can lie to a program and report "scaled" coordinates. The files in this project therefore call `SetProcessDpiAwareness(2)` first, which tells Windows: *give me the real pixels*. After that, every number from `GetSystemMetrics`, `GetCursorPos`, `GetWindowRect` or a screenshot refers to the same real pixel grid.

**Virtual desktop.** With several monitors, Windows joins them into one big desktop. A monitor to the left of or above the main one has negative x or y. `GetSystemMetrics(76..79)` gives the position and size of the whole desktop; `EnumDisplayMonitors` visits each monitor.

**Why DPI awareness matters here.** If the mouse files used scaled numbers and the screenshot files used real pixels, a click would land in the wrong place. Every file that deals with positions makes itself DPI-aware at the top, so all of them agree.

**Value 2.** `PROCESS_PER_MONITOR_DPI_AWARE`: the program handles each monitor's own scaling. The call must happen before the program creates windows; if it was already set the call fails harmlessly, which is why it sits in `try/except`.

## A small example
```python
import ctypes

try:
    ctypes.windll.shcore.SetProcessDpiAwareness(2)   # real pixels, per monitor
except Exception:
    pass                                              # already set: fine

user32 = ctypes.windll.user32
print(user32.GetSystemMetrics(0), user32.GetSystemMetrics(1))   # real width, height
```

## Common mistakes and limits
- Mixing aware and unaware code gives clicks that are off by the scaling factor.
- The call can be made only once per process.

## How this project uses it
This idea is used all over the project, so the files are listed by folder. Each file's own note explains exactly how it uses it, with the real lines of code.

- **mouse:** [[mouse/click|click.py]], [[mouse/drag|drag.py]], [[mouse/hold_release|hold_release.py]], [[mouse/move|move.py]], [[mouse/scroll|scroll.py]]
- **screen:** [[screen/find_image|find_image.py]], [[screen/find_text|find_text.py]], [[screen/get_pixel_color|get_pixel_color.py]], [[screen/get_screen_size|get_screen_size.py]], [[screen/read_text|read_text.py]], [[screen/screenshot|screenshot.py]], [[screen/wait_for_image|wait_for_image.py]], [[screen/wait_for_text|wait_for_text.py]]
- **window:** [[window/close_window|close_window.py]], [[window/find_window|find_window.py]], [[window/focus_window|focus_window.py]], [[window/get_active_window|get_active_window.py]], [[window/list_windows|list_windows.py]], [[window/maximize_window|maximize_window.py]], [[window/minimize_window|minimize_window.py]], [[window/move_window|move_window.py]], [[window/resize_window|resize_window.py]], [[window/restore_window|restore_window.py]], [[window/wait_for_window|wait_for_window.py]]
- **system:** [[system/screenshot_save|screenshot_save.py]]
- **other:** [[05 - Other files and folders/hello2.py|hello2.py]]

## Related concepts
[[06 - Concepts/Windows API|The Windows API (user32, kernel32, gdi32 ...)]] · [[06 - Concepts/Mouse events|Mouse events (mouse_event)]] · [[06 - Concepts/Pillow|Pillow (images and screenshots)]]

## Where to learn more
Microsoft Learn: High DPI desktop application development on Windows. (Search for that name; the official documentation is the reference.)
