---
title: "media_keys.py"
aliases:
  - "media_keys.py"
  - "media_keys"
type: "code-file"
project-folder: "keyboard"
path: "keyboard/media_keys.py"
source: "C:\\Users\\samir\\OneDrive\\Desktop\\BBT\\Voice-Controlled PC Assistant\\keyboard\\media_keys.py"
lines: 57
functions:
  - "media_key"
  - "volume_up"
  - "volume_down"
  - "volume_mute"
  - "play_pause"
  - "next_track"
  - "prev_track"
  - "stop"
windows-api:
  - "keybd_event"
libraries: []
tested-by:
  - "[[tests/test_keyboard]]"
  - "[[tests/test_pc_control]]"
concepts:
  - "[[06 - Concepts/Keyboard events]]"
  - "[[06 - Concepts/Windows API]]"
  - "[[06 - Concepts/ctypes]]"
  - "[[06 - Concepts/time - pausing and polling]]"
  - "[[06 - Concepts/Standalone file and demo guard]]"
tags:
  - "voice-pc-assistant"
  - "code"
  - "folder/keyboard"
---
# media_keys.py

> Volume and media keys: volume up/down/mute, play/pause, next, previous, stop.

Part of [[03 - Folder overviews/Folder - keyboard|the keyboard folder]] · Project path `keyboard/media_keys.py` · Python 3.11 · 57 lines · **standalone file**: it imports no other project file.

## What it does
Volume and media keys: volume up/down/mute, play/pause, next, previous, stop.

## Functions
| Function | Signature | Meaning |
|---|---|---|
| `volume_up` | `volume_up(times=1)` | volume_up(times=1) |
| `volume_down` | `volume_down(times=1)` | volume_down(times=1) |
| `volume_mute` | `volume_mute()` | volume_mute() |
| `play_pause` | `play_pause()` | play_pause() |
| `next_track` | `next_track()` | next_track() |
| `prev_track` | `prev_track()` | prev_track() |
| `stop` | `stop()` | exported as pc.keyboard.media_stop to avoid confusion. |

## How it works
These are the special keys on a keyboard (virtual keys 0xAD-0xB3). Windows sends them to whichever media player is active, so they control Spotify, a browser video or VLC without touching any of them directly. One volume step is about 2 percent. For an exact volume use system/set_volume.py instead.

<!-- concepts:start -->
## Concepts explained

> [!info] What this section is
> It explains, in plain language, every tool, library and Windows idea this file relies on. For each one you get **what it is**, then **exactly how this file uses it**, with the real lines of code. Longer versions with examples and common mistakes are in the concept notes (folder `06 - Concepts`).

**In this file:** [[06 - Concepts/Keyboard events|Keyboard events (keybd_event and virtual-key codes)]] · [[06 - Concepts/Windows API|The Windows API (user32, kernel32, gdi32 ...)]] · [[06 - Concepts/ctypes|ctypes (calling Windows from Python)]] · [[06 - Concepts/time - pausing and polling|time: pausing and polling]] · [[06 - Concepts/Standalone file and demo guard|The standalone file and its demo guard]]

### 1. Keyboard events (keybd_event and virtual-key codes)

**What it is.** `keybd_event(vk, scan, flags, extra)` tells Windows that a keyboard key went down or up. The key is named by a **virtual-key code** - a number such as `0x0D` for Enter, `0x1B` for Esc or `0x74` for F5. Letters use the code of the capital letter (`A` is `0x41`), digits use their ASCII code. Windows delivers the event to the window that has the keyboard focus, so the target program sees a real key press.

**How this file uses it.** The media keys are ordinary virtual keys: mute `0xAD`, volume down `0xAE`, volume up `0xAF`, next `0xB0`, previous `0xB1`, stop `0xB2`, play/pause `0xB3`. `media_key(vk, times)` sends down and up, waits 0.03 s and repeats. Windows hands them to whichever media player is active.

**In the code:**

```python
# line 21
        user32.keybd_event(vk, 0, 0, 0)

# line 22
        user32.keybd_event(vk, 0, 0x0002, 0)
```

*Full explanation with example and common mistakes: [[06 - Concepts/Keyboard events|Keyboard events]].*

### 2. The Windows API (user32, kernel32, gdi32 ...)

**What it is.** The *Windows API* (also called Win32) is the set of thousands of functions Windows offers to programs: open windows, read keys, draw pixels, query processes, change power state. They live in system libraries. This project calls only the handful it needs, always through `ctypes`, and every call is explained in the table of each file.

**How this file uses it.** This file calls the Windows functions listed below (libraries: `user32`). Each call goes through `ctypes`; the table says what every function does.

| Windows function | Library | What it does |
|---|---|---|
| `keybd_event` | user32 | Sends a keyboard event: arguments are the virtual-key code, a scan code (0), flags (0x0001 extended key, 0x0002 key up) and extra info (0). |

*Full explanation with example and common mistakes: [[06 - Concepts/Windows API|Windows API]].*

### 3. ctypes (calling Windows from Python)

**What it is.** `ctypes` lets Python call functions that live in Windows' own system libraries (DLL files such as `user32.dll`) without installing anything. `ctypes.windll.user32` loads `user32.dll`; after that `user32.SetCursorPos(100, 200)` is an ordinary-looking Python call that moves the real cursor. This is how the mouse, keyboard, window, clipboard and screen files work.

**How this file uses it.** The file loads `user32` with `ctypes.windll` and calls its functions like Python functions.

**In the code:**

```python
# line 8
user32 = ctypes.windll.user32
```

*Full explanation with example and common mistakes: [[06 - Concepts/ctypes|ctypes]].*

### 4. time: pausing and polling

**What it is.** `time.sleep(seconds)` pauses the program, and `time.time()` reads the clock. Together they make two patterns used all over this project: a **short pause** so another program has time to react (for example 0.05 s after moving the cursor), and **polling** - checking something again and again until it is true or a deadline passes (for example waiting for a window to open).

**How this file uses it.** `time.sleep(0.03)` after each media key press, so repeated volume steps (`times=3`) arrive one after another instead of all at once.

**In the code:**

```python
# line 23
        time.sleep(0.03)
```

*Full explanation with example and common mistakes: [[06 - Concepts/time - pausing and polling|time - pausing and polling]].*

### 5. The standalone file and its demo guard

**What it is.** Every project file ends with `if __name__ == "__main__":` followed by a small demo. Python sets the special name `__name__` to `"__main__"` only when the file is **run directly** (`python click.py`). When another program loads the file, `__name__` is the module's name and the block is skipped. So one file can be both a **library** (other code calls its functions) and a **runnable demo**.

**How this file uses it.** The file ends with a demo that runs only when you start the file directly. Because the file imports no other project file, it works alone.

```python
# line 54
if __name__ == "__main__":
    volume_up(2)
    volume_down(2)
    print("volume up 2, then down 2")
```

*Full explanation with example and common mistakes: [[06 - Concepts/Standalone file and demo guard|Standalone file and demo guard]].*

<!-- concepts:end -->

## Windows API and libraries used
- **Windows functions called** (through Python's built-in `ctypes`): `keybd_event`
- No network call is made by the code in this file.

## Errors it handles
times of 0 sends nothing; the only possible error is a `times` that is not a whole number (TypeError from Python).

## How to call it
```python
pc.keyboard.volume_up(3)
pc.keyboard.play_pause()
pc.keyboard.next_track()
```

Names in [[04 - pc_control/pc_control|pc_control.py]]:

| Direct call | Guarded call with logging | Function in this file |
|---|---|---|
| `pc.keyboard.volume_up(...)` | `pc.run("keyboard.volume_up", ...)` | `volume_up()` |
| `pc.keyboard.volume_down(...)` | `pc.run("keyboard.volume_down", ...)` | `volume_down()` |
| `pc.keyboard.volume_mute(...)` | `pc.run("keyboard.volume_mute", ...)` | `volume_mute()` |
| `pc.keyboard.play_pause(...)` | `pc.run("keyboard.play_pause", ...)` | `play_pause()` |
| `pc.keyboard.next_track(...)` | `pc.run("keyboard.next_track", ...)` | `next_track()` |
| `pc.keyboard.prev_track(...)` | `pc.run("keyboard.prev_track", ...)` | `prev_track()` |
| `pc.keyboard.media_stop(...)` | `pc.run("keyboard.media_stop", ...)` | `stop()` |

## Run this file alone
```powershell
cd keyboard
python media_keys.py
```
Most demos wait 3 seconds first, so you can click into a text box; the demo then uses the real mouse, keyboard or screen.

## Core code
```python
def media_key(vk, times=1):
    for _ in range(times):
        user32.keybd_event(vk, 0, 0, 0)
        user32.keybd_event(vk, 0, 0x0002, 0)
        time.sleep(0.03)

def volume_up(times=1):
    media_key(VOLUME_UP, times)

def play_pause():
    media_key(PLAY_PAUSE)
```

> [!example]- Full code of media_keys.py (57 lines)
> ```python
> """media_keys.py - volume and media keys: volume up/down/mute, play/pause, next, previous, stop.
>
> Standalone file: needs nothing except Python. Run it with:  python media_keys.py
> """
> import ctypes
> import time
>
> user32 = ctypes.windll.user32
>
> VOLUME_MUTE = 0xAD
> VOLUME_DOWN = 0xAE
> VOLUME_UP = 0xAF
> NEXT_TRACK = 0xB0
> PREV_TRACK = 0xB1
> STOP = 0xB2
> PLAY_PAUSE = 0xB3
>
>
> def media_key(vk, times=1):
>     for _ in range(times):
>         user32.keybd_event(vk, 0, 0, 0)
>         user32.keybd_event(vk, 0, 0x0002, 0)
>         time.sleep(0.03)
>
>
> def volume_up(times=1):
>     media_key(VOLUME_UP, times)
>
>
> def volume_down(times=1):
>     media_key(VOLUME_DOWN, times)
>
>
> def volume_mute():
>     media_key(VOLUME_MUTE)
>
>
> def play_pause():
>     media_key(PLAY_PAUSE)
>
>
> def next_track():
>     media_key(NEXT_TRACK)
>
>
> def prev_track():
>     media_key(PREV_TRACK)
>
>
> def stop():
>     media_key(STOP)
>
>
> if __name__ == "__main__":
>     volume_up(2)
>     volume_down(2)
>     print("volume up 2, then down 2")
> ```

## Tests
Checked by [[tests/test_keyboard|test_keyboard.py]], [[tests/test_pc_control|test_pc_control.py]]. See [[02 - Overview/Tests overview]].

## Related
- [[system/set_volume]] - an exact volume instead of steps
- [[system/mute_volume]] - mute state
- Same folder: [[keyboard/type_text]], [[keyboard/paste_text]], [[keyboard/press_key]], [[keyboard/hotkey]], [[keyboard/hold_key]], [[keyboard/release_key]]
- Folder overview: [[03 - Folder overviews/Folder - keyboard]] · Home: [[00 - MAIN INFO]]
