---
title: "Folder - clipboard"
aliases:
  - "clipboard folder"
type: "folder-overview"
project-folder: "clipboard"
files: 4
lines: 219
tags:
  - "voice-pc-assistant"
  - "folder-overview"
  - "folder/clipboard"
---
# Folder: clipboard

> clipboard - read, write, copy the selection, paste

Project path `clipboard/` · 4 standalone files · 219 lines of code in total.

## The idea
The Windows clipboard holds data in several formats at once; text uses the Unicode format CF_UNICODETEXT (13). Programs share one clipboard, so it can be 'busy' for a moment while another program uses it. Every file retries opening it 20 times at 0.05 s intervals and then raises RuntimeError('could not open the clipboard').

## Files in this folder
| File | Functions | What it does |
|---|---|---|
| [[clipboard/get_clipboard\|get_clipboard.py]] | `get_clipboard` | Reads the text on the clipboard. |
| [[clipboard/set_clipboard\|set_clipboard.py]] | `set_clipboard` | Puts text on the clipboard. |
| [[clipboard/copy_selection\|copy_selection.py]] | `copy_selection` | Copies whatever is selected in the front window and returns it as text. |
| [[clipboard/paste\|paste.py]] | `paste` | Pastes the clipboard into the front window. |

## Names in pc_control.py
| Direct call | Guarded call |
|---|---|
| `pc.clipboard.get_clipboard(...)` | `pc.run("clipboard.get_clipboard", ...)` |
| `pc.clipboard.set_clipboard(...)` | `pc.run("clipboard.set_clipboard", ...)` |
| `pc.clipboard.copy_selection(...)` | `pc.run("clipboard.copy_selection", ...)` |
| `pc.clipboard.paste(...)` | `pc.run("clipboard.paste", ...)` |

## What this folder is built on
- **Windows functions:** `CloseClipboard`, `EmptyClipboard`, `GetClipboardData`, `GlobalAlloc`, `GlobalLock`, `GlobalUnlock`, `IsClipboardFormatAvailable`, `OpenClipboard`, `SetClipboardData`, `keybd_event`
- **Third-party libraries:** none (Python standard library only)

## Tests
[[tests/test_clipboard|test_clipboard.py]] · registry checks in [[tests/test_pc_control]].
<!-- concepts-folder:start -->
## Concepts used in this folder
- [[06 - Concepts/Keyboard events|Keyboard events (keybd_event and virtual-key codes)]]
- [[06 - Concepts/Windows clipboard|The Windows clipboard]]
- [[06 - Concepts/Unicode and UTF-16|Unicode and UTF-16]]
- [[06 - Concepts/Windows API|The Windows API (user32, kernel32, gdi32 ...)]]
- [[06 - Concepts/ctypes|ctypes (calling Windows from Python)]]
- [[06 - Concepts/time - pausing and polling|time: pausing and polling]]
- [[06 - Concepts/try except finally|try / except / finally]]
- [[06 - Concepts/Input validation|Input validation]]
- [[06 - Concepts/Standalone file and demo guard|The standalone file and its demo guard]]

Each file's note explains how it uses them, with the real lines of code.
<!-- concepts-folder:end -->


Home: [[00 - MAIN INFO]] · How the files connect: [[04 - pc_control/pc_control]]
