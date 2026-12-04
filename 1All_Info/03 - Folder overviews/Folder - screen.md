---
title: "Folder - screen"
aliases:
  - "screen folder"
type: "folder-overview"
project-folder: "screen"
files: 8
lines: 841
tags:
  - "voice-pc-assistant"
  - "folder-overview"
  - "folder/screen"
---
# Folder: screen

> screen - the assistant's eyes

Project path `screen/` · 8 standalone files · 841 lines of code in total.

## The idea
The eyes work in pixels. A screenshot is a grid of colours; from it the assistant can read one pixel, read text with OCR, or search for a picture. Every position it returns is a SCREEN coordinate, so it can be passed straight to pc.mouse.click(x, y). All files make the process DPI-aware first, so coordinates are real pixels even when Windows display scaling is on.

Everything is offline: screenshots use Pillow, picture matching uses OpenCV on your own PC, and text reading uses the OCR engine that is built into Windows 10/11. No API and no internet are involved.

## Files in this folder
| File | Functions | What it does |
|---|---|---|
| [[screen/get_screen_size\|get_screen_size.py]] | `get_screen_size`, `get_monitors` | Screen resolution and the layout of all monitors. |
| [[screen/screenshot\|screenshot.py]] | `screenshot`, `monitor_rect`, `check_region` | Captures the whole desktop, one monitor or a region and returns a Pillow image (optionally saving it). |
| [[screen/get_pixel_color\|get_pixel_color.py]] | `get_pixel_color`, `get_pixel_hex` | Reads the colour of one pixel on the screen. |
| [[screen/read_text\|read_text.py]] | `read_text` | OCR: reads the text on the screen and tells where every word is. |
| [[screen/find_text\|find_text.py]] | `find_text`, `find_all_text` | Finds a word or phrase on the screen and returns the spot to click. |
| [[screen/find_image\|find_image.py]] | `find_image` | Finds an icon or button picture on the screen. |
| [[screen/wait_for_text\|wait_for_text.py]] | `wait_for_text` | Waits until a word or phrase appears on the screen. |
| [[screen/wait_for_image\|wait_for_image.py]] | `wait_for_image` | Waits until a picture appears on the screen. |

## Names in pc_control.py
| Direct call | Guarded call |
|---|---|
| `pc.screen.get_screen_size(...)` | `pc.run("screen.get_screen_size", ...)` |
| `pc.screen.get_monitors(...)` | `pc.run("screen.get_monitors", ...)` |
| `pc.screen.screenshot(...)` | `pc.run("screen.screenshot", ...)` |
| `pc.screen.get_pixel_color(...)` | `pc.run("screen.get_pixel_color", ...)` |
| `pc.screen.get_pixel_hex(...)` | `pc.run("screen.get_pixel_hex", ...)` |
| `pc.screen.read_text(...)` | `pc.run("screen.read_text", ...)` |
| `pc.screen.find_text(...)` | `pc.run("screen.find_text", ...)` |
| `pc.screen.find_all_text(...)` | `pc.run("screen.find_all_text", ...)` |
| `pc.screen.find_image(...)` | `pc.run("screen.find_image", ...)` |
| `pc.screen.wait_for_text(...)` | `pc.run("screen.wait_for_text", ...)` |
| `pc.screen.wait_for_image(...)` | `pc.run("screen.wait_for_image", ...)` |

## What this folder is built on
- **Windows functions:** `EnumDisplayMonitors`, `GetCursorPos`, `GetDC`, `GetPixel`, `GetSystemMetrics`, `ReleaseDC`, `SetProcessDpiAwareness`
- **Third-party libraries:** `PIL`, `cv2`, `numpy`

## Tests
[[tests/test_screen|test_screen.py]] · registry checks in [[tests/test_pc_control]].
<!-- concepts-folder:start -->
## Concepts used in this folder
- [[06 - Concepts/subprocess|subprocess]]
- [[06 - Concepts/Windows PowerShell|Windows PowerShell]]
- [[06 - Concepts/OCR (Windows built-in)|OCR with the Windows built-in engine]]
- [[06 - Concepts/Pillow|Pillow (images and screenshots)]]
- [[06 - Concepts/OpenCV and NumPy|OpenCV and NumPy (finding a picture on the screen)]]
- [[06 - Concepts/tempfile|tempfile (temporary folders)]]
- [[06 - Concepts/Windows API|The Windows API (user32, kernel32, gdi32 ...)]]
- [[06 - Concepts/ctypes|ctypes (calling Windows from Python)]]
- [[06 - Concepts/Screen coordinates and DPI|Screen coordinates and display scaling (DPI)]]
- [[06 - Concepts/os module and paths|os and os.path (files and folders)]]
- [[06 - Concepts/time - pausing and polling|time: pausing and polling]]
- [[06 - Concepts/try except finally|try / except / finally]]
- [[06 - Concepts/Input validation|Input validation]]
- [[06 - Concepts/Standalone file and demo guard|The standalone file and its demo guard]]

Each file's note explains how it uses them, with the real lines of code.
<!-- concepts-folder:end -->


Home: [[00 - MAIN INFO]] · How the files connect: [[04 - pc_control/pc_control]]
