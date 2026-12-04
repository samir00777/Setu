---
title: "Mouse events (mouse_event)"
aliases:
  - "Mouse events (mouse_event)"
  - "Mouse events"
type: "concept"
kind: "Windows"
used-in-files: 8
tags:
  - "voice-pc-assistant"
  - "concept"
---
# Mouse events (mouse_event)

> `mouse_event` tells Windows that something happened with the mouse: a button went down, a button went up, or the wheel turned.

*Windows* · used by **8** files of this project · [[06 - Concepts/Concepts index|all concepts]] · Home: [[00 - MAIN INFO]]

## What it is
`mouse_event` tells Windows that something happened with the mouse: a button went down, a button went up, or the wheel turned. Windows delivers it to the window under the cursor exactly like a real mouse, so the target program cannot tell the difference. A click is two events (down, then up); a drag is down, movement, up; a scroll is one wheel event. The cursor itself is moved separately with `SetCursorPos`.

`mouse_event(flags, dx, dy, data, extra)` - only `flags` and (for the wheel) `data` are used here; `dx`, `dy` and `extra` are 0 because the position was already set.

**A mouse wheel notch is 120 units.** Positive `data` scrolls up/right, negative scrolls down/left; a negative number is passed as an unsigned 32-bit value (`& 0xFFFFFFFF`), because that is what the function expects.

**Injected events are normal events.** Programs running as administrator ignore events from a normal program (a Windows safety rule), so those windows cannot be controlled.

## A small example
```python
import ctypes

user32 = ctypes.windll.user32
user32.SetCursorPos(500, 300)                 # move there
user32.mouse_event(0x0002, 0, 0, 0, 0)        # left button DOWN
user32.mouse_event(0x0004, 0, 0, 0, 0)        # left button UP   -> a click
```

## Key things to know
| Flag | Value | Meaning |
|---|---|---|
| MOUSEEVENTF_LEFTDOWN / LEFTUP | 0x0002 / 0x0004 | left button down / up |
| MOUSEEVENTF_RIGHTDOWN / RIGHTUP | 0x0008 / 0x0010 | right button down / up |
| MOUSEEVENTF_MIDDLEDOWN / MIDDLEUP | 0x0020 / 0x0040 | middle (wheel) button down / up |
| MOUSEEVENTF_WHEEL | 0x0800 | vertical wheel; `data` = 120 per notch |
| MOUSEEVENTF_HWHEEL | 0x1000 | horizontal wheel |

## Common mistakes and limits
- A button pressed and never released keeps the whole PC in a pressed state; the project always releases in `finally` and the kill switch releases everything.
- `mouse_event` is the older function (the newer one is `SendInput`); it is simple and sufficient here.

## How this project uses it
| File | How it uses it |
|---|---|
| [[control/kill_switch\|kill_switch.py]] | `release_everything()` lets go of any held mouse button: `for up in (0x0004, 0x0010, 0x0040): user32.mouse_event(up, 0, 0, 0, 0)` (left, right and middle button up). |
| [[mouse/click\|click.py]] | A click is `user32.mouse_event(DOWN[button], 0, 0, 0, 0)` followed by `user32.mouse_event(UP[button], 0, 0, 0, 0)`. |
| [[mouse/drag\|drag.py]] | Presses with `mouse_event(DOWN[button], ...)` at the start point, moves the cursor in small steps with `SetCursorPos`, and releases with `mouse_event(UP[button], ...)` inside `finally`, so the button is let go even when something fails in ... |
| [[mouse/hold_release\|hold_release.py]] | `hold` sends only the button-down event, `release` only the button-up event, using the same `DOWN` / `UP` flag tables. |
| [[mouse/scroll\|scroll.py]] | Scrolling is a different event: `user32.mouse_event(flag, 0, 0, int(amount * 120) & 0xFFFFFFFF, 0)` with `WHEEL = 0x0800` for vertical and `HWHEEL = 0x1000` for horizontal scrolling. |
| [[tests/conftest\|conftest.py]] | The shared test window (`lab`) records every mouse event it receives (`<ButtonPress-1>`, `<MouseWheel>`, ...). |
| [[tests/test_control\|test_control.py]] | One test holds Shift, Ctrl and the left mouse button (`keybd_event` and `mouse_event(0x0002, ...)`), calls `release_everything()` and checks with `GetAsyncKeyState` that all three are up again. |
| [[tests/test_mouse\|test_mouse.py]] | Two ways of checking events: a real window that receives them, and a `Spy` that records the exact `mouse_event` calls (flags and wheel values) without sending them. |

## Related concepts
[[06 - Concepts/Windows API|The Windows API (user32, kernel32, gdi32 ...)]] · [[06 - Concepts/Screen coordinates and DPI|Screen coordinates and display scaling (DPI)]] · [[06 - Concepts/Smoothstep movement|Smooth movement (the smoothstep curve)]] · [[06 - Concepts/try except finally|try / except / finally]] · [[06 - Concepts/Hotkeys and message loop|Global hotkeys and the message loop]]

## Where to learn more
Microsoft Learn: `mouse_event` function. (Search for that name; the official documentation is the reference.)
