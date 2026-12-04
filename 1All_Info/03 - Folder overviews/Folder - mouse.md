---
title: "Folder - mouse"
aliases:
  - "mouse folder"
type: "folder-overview"
project-folder: "mouse"
files: 5
lines: 269
tags:
  - "voice-pc-assistant"
  - "folder-overview"
  - "folder/mouse"
---
# Folder: mouse

> mouse - move, click, drag, scroll, hold

Project path `mouse/` · 5 standalone files · 269 lines of code in total.

## The idea
The screen is a grid of pixels. The point (0, 0) is the top-left corner; x grows to the right and y grows downward, so a bigger y means lower on the screen. On this PC the grid is 1920 x 1080.

Windows keeps exactly one cursor position. A program can ask Windows for two things: put the cursor at a point (SetCursorPos) and create a mouse event such as button down, button up or wheel turn (mouse_event). Windows delivers the event to the window under the cursor exactly as for a real mouse, so the target program cannot tell the difference. That is why this works with every app, with no plug-in and no API.

All five files call only these two Windows functions through Python's built-in ctypes library, so nothing has to be installed. Every input is checked before anything is sent (numbers must be numbers, button names must be valid), so a wrong command stops with a clear error instead of clicking something by accident.

## Files in this folder
| File | Functions | What it does |
|---|---|---|
| [[mouse/move\|move.py]] | `move`, `get_position` | Moves the cursor to a point, instantly or smoothly, and reports where the cursor is. |
| [[mouse/click\|click.py]] | `click`, `double_click`, `right_click`, `middle_click` | Left, double, right and middle click at the current position or at a given point. |
| [[mouse/drag\|drag.py]] | `drag` | Press at one point, drag to another and release - for moving windows, selecting text, sliders and drawing. |
| [[mouse/hold_release\|hold_release.py]] | `hold`, `release` | Presses a mouse button and keeps it held (hold), or lets it go (release) - the two halves of a click. |
| [[mouse/scroll\|scroll.py]] | `scroll`, `scroll_up`, `scroll_down`, `scroll_left`, `scroll_right` | Scrolls up, down, left or right with the mouse wheel. |

## Names in pc_control.py
| Direct call | Guarded call |
|---|---|
| `pc.mouse.move(...)` | `pc.run("mouse.move", ...)` |
| `pc.mouse.get_position(...)` | `pc.run("mouse.get_position", ...)` |
| `pc.mouse.click(...)` | `pc.run("mouse.click", ...)` |
| `pc.mouse.double_click(...)` | `pc.run("mouse.double_click", ...)` |
| `pc.mouse.right_click(...)` | `pc.run("mouse.right_click", ...)` |
| `pc.mouse.middle_click(...)` | `pc.run("mouse.middle_click", ...)` |
| `pc.mouse.drag(...)` | `pc.run("mouse.drag", ...)` |
| `pc.mouse.scroll(...)` | `pc.run("mouse.scroll", ...)` |
| `pc.mouse.scroll_up(...)` | `pc.run("mouse.scroll_up", ...)` |
| `pc.mouse.scroll_down(...)` | `pc.run("mouse.scroll_down", ...)` |
| `pc.mouse.scroll_left(...)` | `pc.run("mouse.scroll_left", ...)` |
| `pc.mouse.scroll_right(...)` | `pc.run("mouse.scroll_right", ...)` |
| `pc.mouse.hold(...)` | `pc.run("mouse.hold", ...)` |
| `pc.mouse.release(...)` | `pc.run("mouse.release", ...)` |

## What this folder is built on
- **Windows functions:** `GetCursorPos`, `SetCursorPos`, `SetProcessDpiAwareness`, `mouse_event`
- **Third-party libraries:** none (Python standard library only)

## Tests
[[tests/test_mouse|test_mouse.py]] · registry checks in [[tests/test_pc_control]].
<!-- concepts-folder:start -->
## Concepts used in this folder
- [[06 - Concepts/Mouse events|Mouse events (mouse_event)]]
- [[06 - Concepts/Smoothstep movement|Smooth movement (the smoothstep curve)]]
- [[06 - Concepts/Windows API|The Windows API (user32, kernel32, gdi32 ...)]]
- [[06 - Concepts/ctypes|ctypes (calling Windows from Python)]]
- [[06 - Concepts/Screen coordinates and DPI|Screen coordinates and display scaling (DPI)]]
- [[06 - Concepts/time - pausing and polling|time: pausing and polling]]
- [[06 - Concepts/try except finally|try / except / finally]]
- [[06 - Concepts/Input validation|Input validation]]
- [[06 - Concepts/Standalone file and demo guard|The standalone file and its demo guard]]

Each file's note explains how it uses them, with the real lines of code.
<!-- concepts-folder:end -->


Home: [[00 - MAIN INFO]] · How the files connect: [[04 - pc_control/pc_control]]
