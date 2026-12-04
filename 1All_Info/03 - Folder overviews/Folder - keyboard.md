---
title: "Folder - keyboard"
aliases:
  - "keyboard folder"
type: "folder-overview"
project-folder: "keyboard"
files: 7
lines: 441
tags:
  - "voice-pc-assistant"
  - "folder-overview"
  - "folder/keyboard"
---
# Folder: keyboard

> keyboard - type, press, shortcuts, hold, media keys

Project path `keyboard/` · 7 standalone files · 441 lines of code in total.

## The idea
A keyboard press is also just an event: Windows (keybd_event) is told that a virtual key went down or up. Every key has a virtual-key code (Enter = 0x0D, Esc = 0x1B, F5 = 0x74, letters use their capital ASCII code). A few keys (arrows, Home, End, Delete, Win...) are 'extended' keys and need an extra flag.

Typing text is harder than it looks: a capital letter or '@' needs Shift held at the right moment, and characters that are not on the keyboard at all (Hindi, emoji) cannot be typed with any key. The files below solve this by asking Windows which key and Shift state produce a character (VkKeyScanW) and by pasting through the clipboard for everything else.

## Files in this folder
| File | Functions | What it does |
|---|---|---|
| [[keyboard/type_text\|type_text.py]] | `type_text`, `needs_paste`, `paste_char`, `type_char` | Types text into the focused window key by key, like a person. |
| [[keyboard/paste_text\|paste_text.py]] | `paste_text`, `set_clipboard` | Puts text on the clipboard and pastes it with Ctrl+V - instant, and works for any language or emoji. |
| [[keyboard/press_key\|press_key.py]] | `press`, `key_code`, `key_event` | Presses and releases one key: Enter, Esc, Tab, F1-F12, arrows, letters, digits, symbols. |
| [[keyboard/hotkey\|hotkey.py]] | `hotkey` | Presses key combinations such as Ctrl+C, Alt+Tab, Win+D or Ctrl+Shift+Esc. |
| [[keyboard/hold_key\|hold_key.py]] | `hold_key` | Presses a key and keeps it held down (for example Shift) until release_key.py lets go. |
| [[keyboard/release_key\|release_key.py]] | `release_key` | Releases a key that hold_key is holding down - also the cure if a key ever feels stuck. |
| [[keyboard/media_keys\|media_keys.py]] | `volume_up`, `volume_down`, `volume_mute`, `play_pause`, `next_track`, `prev_track`, `stop` | Volume and media keys: volume up/down/mute, play/pause, next, previous, stop. |

## Names in pc_control.py
| Direct call | Guarded call |
|---|---|
| `pc.keyboard.type_text(...)` | `pc.run("keyboard.type_text", ...)` |
| `pc.keyboard.paste_text(...)` | `pc.run("keyboard.paste_text", ...)` |
| `pc.keyboard.press(...)` | `pc.run("keyboard.press", ...)` |
| `pc.keyboard.hotkey(...)` | `pc.run("keyboard.hotkey", ...)` |
| `pc.keyboard.hold_key(...)` | `pc.run("keyboard.hold_key", ...)` |
| `pc.keyboard.release_key(...)` | `pc.run("keyboard.release_key", ...)` |
| `pc.keyboard.volume_up(...)` | `pc.run("keyboard.volume_up", ...)` |
| `pc.keyboard.volume_down(...)` | `pc.run("keyboard.volume_down", ...)` |
| `pc.keyboard.volume_mute(...)` | `pc.run("keyboard.volume_mute", ...)` |
| `pc.keyboard.play_pause(...)` | `pc.run("keyboard.play_pause", ...)` |
| `pc.keyboard.next_track(...)` | `pc.run("keyboard.next_track", ...)` |
| `pc.keyboard.prev_track(...)` | `pc.run("keyboard.prev_track", ...)` |
| `pc.keyboard.media_stop(...)` | `pc.run("keyboard.media_stop", ...)` |

## What this folder is built on
- **Windows functions:** `CloseClipboard`, `EmptyClipboard`, `GlobalAlloc`, `GlobalLock`, `GlobalUnlock`, `OpenClipboard`, `SetClipboardData`, `VkKeyScanW`, `keybd_event`
- **Third-party libraries:** none (Python standard library only)

## Tests
[[tests/test_keyboard|test_keyboard.py]] · registry checks in [[tests/test_pc_control]].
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
