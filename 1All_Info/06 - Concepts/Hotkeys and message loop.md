---
title: "Global hotkeys and the message loop"
aliases:
  - "Global hotkeys and the message loop"
  - "Hotkeys and message loop"
type: "concept"
kind: "Windows"
used-in-files: 2
tags:
  - "voice-pc-assistant"
  - "concept"
---
# Global hotkeys and the message loop

> Windows delivers events to a program as **messages** in a queue.

*Windows* · used by **2** files of this project · [[06 - Concepts/Concepts index|all concepts]] · Home: [[00 - MAIN INFO]]

## What it is
Windows delivers events to a program as **messages** in a queue. A program that wants to react waits in a *message loop*: `GetMessageW` blocks until a message arrives, then the program handles it. `RegisterHotKey` asks Windows to send a special message (`WM_HOTKEY`, `0x0312`) whenever a key combination such as Ctrl+Alt+Esc is pressed - **even when another window is in front**. The kill switch uses this to stop everything at once.

`RegisterHotKey(None, id, modifiers, vk)` registers for the calling thread's queue. Modifier values: Alt `1`, Ctrl `2`, Shift `4`, Win `8`; `0x4000` means *no auto-repeat*.

The registration and the loop must be in the **same thread**, so the kill switch runs both in one background thread while the main program carries on.

If another program already owns that hotkey, `RegisterHotKey` returns 0 and the project raises `RuntimeError('could not register ...')`.

When the hotkey arrives, the kill switch sets a stopped flag, releases every key and mouse button, and then ends the program (`os._exit`) or calls your function.

## A small example
```python
import ctypes
from ctypes import wintypes

user32 = ctypes.windll.user32
user32.RegisterHotKey(None, 1, 0x0002 | 0x0001 | 0x4000, 0x7A)   # Ctrl+Alt+F11
msg = wintypes.MSG()
while user32.GetMessageW(ctypes.byref(msg), None, 0, 0) != 0:     # wait for messages
    if msg.message == 0x0312:                                      # WM_HOTKEY
        print("hotkey pressed")
        break
```

## Key things to know
| Modifier | Value |
|---|---|
| MOD_ALT | 0x0001 |
| MOD_CONTROL | 0x0002 |
| MOD_SHIFT | 0x0004 |
| MOD_WIN | 0x0008 |
| MOD_NOREPEAT | 0x4000 |

## Common mistakes and limits
- A hotkey that is already taken cannot be registered.
- Some hotkeys (for example Ctrl+Alt+Del) are reserved by Windows.

## How this project uses it
| File | How it uses it |
|---|---|
| [[control/kill_switch\|kill_switch.py]] | Inside the thread: `user32.RegisterHotKey(None, 1, modifiers \| 0x4000, vk)` registers the hotkey (`0x4000` = no auto-repeat). |
| [[tests/test_control\|test_control.py]] | A fake `user32` records the `RegisterHotKey` call so the tests can check the parsed modifier and key codes (for example `ctrl+alt+esc` -&gt; `0x0002 \| 0x0001 \| 0x4000` and `0x1B`) without really registering a hotkey; one test fires the real ... |

## Related concepts
[[06 - Concepts/threading|threading]] · [[06 - Concepts/Mouse events|Mouse events (mouse_event)]] · [[06 - Concepts/Keyboard events|Keyboard events (keybd_event and virtual-key codes)]] · [[06 - Concepts/Windows API|The Windows API (user32, kernel32, gdi32 ...)]]

## Where to learn more
Microsoft Learn: `RegisterHotKey`, `GetMessage`. (Search for that name; the official documentation is the reference.)
