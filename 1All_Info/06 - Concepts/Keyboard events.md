---
title: "Keyboard events (keybd_event and virtual-key codes)"
aliases:
  - "Keyboard events (keybd_event and virtual-key codes)"
  - "Keyboard events"
type: "concept"
kind: "Windows"
used-in-files: 13
tags:
  - "voice-pc-assistant"
  - "concept"
---
# Keyboard events (keybd_event and virtual-key codes)

> `keybd_event(vk, scan, flags, extra)` tells Windows that a keyboard key went down or up.

*Windows* · used by **13** files of this project · [[06 - Concepts/Concepts index|all concepts]] · Home: [[00 - MAIN INFO]]

## What it is
`keybd_event(vk, scan, flags, extra)` tells Windows that a keyboard key went down or up. The key is named by a **virtual-key code** - a number such as `0x0D` for Enter, `0x1B` for Esc or `0x74` for F5. Letters use the code of the capital letter (`A` is `0x41`), digits use their ASCII code. Windows delivers the event to the window that has the keyboard focus, so the target program sees a real key press.

**Flags.** `0x0001` means *extended key* (arrows, Home, End, Page Up/Down, Insert, Delete, the Windows key and a few others); `0x0002` means *key up*. A press is a down event followed by an up event.

**`VkKeyScanW(char)`.** Asks Windows which key and which Shift state produce a character on the *current keyboard layout*. The low byte of the answer is the virtual-key code, the high byte holds the Shift state (1 = Shift, 2 = Ctrl, 4 = Alt). The answer `-1` means *no key makes this character* (Hindi letters, emoji) - the project then pastes the text through the clipboard instead.

**Shortcuts.** `hotkey('ctrl', 'c')` presses the keys in order and releases them in reverse order.

**Held keys.** `hold_key` sends only the down event; `release_key` sends only the up event.

## A small example
```python
import ctypes, time

user32 = ctypes.windll.user32
user32.keybd_event(0x11, 0, 0, 0)        # Ctrl down
user32.keybd_event(0x41, 0, 0, 0)        # A down
user32.keybd_event(0x41, 0, 2, 0)        # A up
user32.keybd_event(0x11, 0, 2, 0)        # Ctrl up   -> Ctrl+A (select all)
```

## Key things to know
| Key | Virtual-key code |
|---|---|
| Enter | 0x0D |
| Esc | 0x1B |
| Tab | 0x09 |
| Space | 0x20 |
| Backspace | 0x08 |
| Shift / Ctrl / Alt | 0x10 / 0x11 / 0x12 |
| Left / Up / Right / Down | 0x25 / 0x26 / 0x27 / 0x28 |
| F1 ... F12 | 0x70 ... 0x7B |
| Volume down / up / mute | 0xAE / 0xAF / 0xAD |

## Common mistakes and limits
- Keys go to whichever window has the focus; focus the right window first.
- Key codes depend on the keyboard layout for symbols; letters and digits are stable.
- A key left pressed stays pressed; every file releases what it pressed.

## How this project uses it
| File | How it uses it |
|---|---|
| [[clipboard/copy_selection\|copy_selection.py]] | Sends Ctrl+C (Ctrl `0x11`, C `0x43`: down, down, up, up) to copy whatever is selected in the front window, then reads the clipboard. |
| [[clipboard/paste\|paste.py]] | Sends Ctrl+V - Ctrl down `0x11`, V down `0x56`, V up, Ctrl up - and waits 0.1 s for the program to take the text. |
| [[control/kill_switch\|kill_switch.py]] | `release_everything()` sends key-up events for the modifier keys: Shift `0x10`, Ctrl `0x11`, Alt `0x12` and the Windows key `0x5B`, so none of them stays stuck after the program is stopped. |
| [[keyboard/hold_key\|hold_key.py]] | Sends only the key-down event: `user32.keybd_event(vk, 0, 0x0001 if vk in EXTENDED else 0, 0)`. |
| [[keyboard/hotkey\|hotkey.py]] | `key_event(vk, up=False)` sends a down or up event. |
| [[keyboard/media_keys\|media_keys.py]] | The media keys are ordinary virtual keys: mute `0xAD`, volume down `0xAE`, volume up `0xAF`, next `0xB0`, previous `0xB1`, stop `0xB2`, play/pause `0xB3`. |
| [[keyboard/paste_text\|paste_text.py]] | After the text is on the clipboard, Ctrl+V is sent: Ctrl down (`0x11`), V down (`0x56`), V up, Ctrl up. |
| [[keyboard/press_key\|press_key.py]] | `key_code(name)` turns a name into a virtual-key code: a table for names like `enter` or `f5`, and `VkKeyScanW` for single characters (`-1` means no key, which raises `ValueError`). |
| [[keyboard/release_key\|release_key.py]] | Sends only the key-up event: `user32.keybd_event(vk, 0, (0x0001 if vk in EXTENDED else 0) \| 0x0002, 0)`. |
| [[keyboard/type_text\|type_text.py]] | `VkKeyScanW(ord(ch))` tells which key and Shift state produce each character. |
| [[tests/conftest\|conftest.py]] | `key_is_down(vk)` asks `GetAsyncKeyState` whether a key is physically down. |
| [[tests/test_control\|test_control.py]] | The kill-switch test \*presses the hotkey for real\* by sending Ctrl, Alt and F11 down and up with `keybd_event`, and waits for the callback to fire. |
| [[tests/test_keyboard\|test_keyboard.py]] | Types into a real text box and checks the result; a `Spy` records the exact key events for hotkeys, held keys and media keys, so tests can prove, for example, that an unknown key sends nothing at all. |

## Related concepts
[[06 - Concepts/Windows API|The Windows API (user32, kernel32, gdi32 ...)]] · [[06 - Concepts/Windows clipboard|The Windows clipboard]] · [[06 - Concepts/Unicode and UTF-16|Unicode and UTF-16]] · [[06 - Concepts/try except finally|try / except / finally]]

## Where to learn more
Microsoft Learn: `keybd_event` function; Virtual-Key Codes. (Search for that name; the official documentation is the reference.)
