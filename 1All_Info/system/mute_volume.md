---
title: "mute_volume.py"
aliases:
  - "mute_volume.py"
  - "mute_volume"
type: "code-file"
project-folder: "system"
path: "system/mute_volume.py"
source: "C:\\Users\\samir\\OneDrive\\Desktop\\BBT\\Voice-Controlled PC Assistant\\system\\mute_volume.py"
lines: 32
functions:
  - "endpoint"
  - "is_muted"
  - "mute_volume"
  - "unmute_volume"
  - "toggle_mute"
windows-api: []
libraries:
  - "pycaw"
tested-by:
  - "[[tests/test_system]]"
  - "[[tests/test_pc_control]]"
concepts:
  - "[[06 - Concepts/pycaw]]"
  - "[[06 - Concepts/Standalone file and demo guard]]"
tags:
  - "voice-pc-assistant"
  - "code"
  - "folder/system"
---
# mute_volume.py

> Mutes, unmutes, toggles or checks the speakers.

Part of [[03 - Folder overviews/Folder - system|the system folder]] · Project path `system/mute_volume.py` · Python 3.11 · 32 lines · **standalone file**: it imports no other project file.

## What it does
Mutes, unmutes, toggles or checks the speakers.

## Functions
| Function | Signature | Meaning |
|---|---|---|
| `mute_volume` | `mute_volume()` | mute_volume() |
| `unmute_volume` | `unmute_volume()` | unmute_volume() |
| `toggle_mute` | `toggle_mute()` | returns the new state. |
| `is_muted` | `is_muted()` | True / False. |

## How it works
Uses the endpoint's Mute switch. Muting does not change the volume level, so unmuting restores the same loudness.

<!-- concepts:start -->
## Concepts explained

> [!info] What this section is
> It explains, in plain language, every tool, library and Windows idea this file relies on. For each one you get **what it is**, then **exactly how this file uses it**, with the real lines of code. Longer versions with examples and common mistakes are in the concept notes (folder `06 - Concepts`).

**In this file:** [[06 - Concepts/pycaw|pycaw (speaker volume and mute)]] · [[06 - Concepts/Standalone file and demo guard|The standalone file and its demo guard]]

### 1. pycaw (speaker volume and mute)

**What it is.** `pycaw` is a Python wrapper for the Windows **Core Audio** interface, which is built on **COM** (Component Object Model, Windows' way for programs to expose objects). `AudioUtilities.GetSpeakers()` returns the default speakers; its `.EndpointVolume` object offers `GetMasterVolumeLevelScalar()` / `SetMasterVolumeLevelScalar(value, None)` (a number from 0.0 to 1.0) and `GetMute()` / `SetMute(value, None)`.

**How this file uses it.** `GetMute()` reads the mute switch; `SetMute(1, None)` mutes and `SetMute(0, None)` unmutes. The volume level is not touched, so unmuting restores the same loudness.

**In the code:**

```python
# line 7
from pycaw.pycaw import AudioUtilities

# line 11
    return AudioUtilities.GetSpeakers().EndpointVolume

# line 15
    return bool(endpoint().GetMute())

# line 19
    endpoint().SetMute(1, None)
```

*Full explanation with example and common mistakes: [[06 - Concepts/pycaw|pycaw]].*

### 2. The standalone file and its demo guard

**What it is.** Every project file ends with `if __name__ == "__main__":` followed by a small demo. Python sets the special name `__name__` to `"__main__"` only when the file is **run directly** (`python click.py`). When another program loads the file, `__name__` is the module's name and the block is skipped. So one file can be both a **library** (other code calls its functions) and a **runnable demo**.

**How this file uses it.** The file ends with a demo that runs only when you start the file directly. Because the file imports no other project file, it works alone.

```python
# line 31
if __name__ == "__main__":
    print("muted:", is_muted())
```

*Full explanation with example and common mistakes: [[06 - Concepts/Standalone file and demo guard|Standalone file and demo guard]].*

<!-- concepts:end -->

## Windows API and libraries used
- **Third-party libraries:** `pycaw`
- No network call is made by the code in this file.

## Errors it handles
None.

## How to call it
```python
pc.system.mute_volume()
print(pc.system.is_muted())   # True
```

Names in [[04 - pc_control/pc_control|pc_control.py]]:

| Direct call | Guarded call with logging | Function in this file |
|---|---|---|
| `pc.system.mute_volume(...)` | `pc.run("system.mute_volume", ...)` | `mute_volume()` |
| `pc.system.unmute_volume(...)` | `pc.run("system.unmute_volume", ...)` | `unmute_volume()` |
| `pc.system.toggle_mute(...)` | `pc.run("system.toggle_mute", ...)` | `toggle_mute()` |
| `pc.system.is_muted(...)` | `pc.run("system.is_muted", ...)` | `is_muted()` |

## Run this file alone
```powershell
cd system
python mute_volume.py
```
Most demos wait 3 seconds first, so you can click into a text box; the demo then uses the real mouse, keyboard or screen.

## Core code
```python
def is_muted():
    return bool(endpoint().GetMute())

def mute_volume():
    endpoint().SetMute(1, None)

def unmute_volume():
    endpoint().SetMute(0, None)

def toggle_mute():
    endpoint().SetMute(0 if is_muted() else 1, None)
    return is_muted()
```

> [!example]- Full code of mute_volume.py (32 lines)
> ```python
> """mute_volume.py - mute, unmute or check the speakers.
>
> Standalone file. Run it with:  python mute_volume.py
> Needs pycaw (already installed: pip install pycaw).
> mute_volume()   unmute_volume()   toggle_mute()   is_muted()
> """
> from pycaw.pycaw import AudioUtilities
>
>
> def endpoint():
>     return AudioUtilities.GetSpeakers().EndpointVolume
>
>
> def is_muted():
>     return bool(endpoint().GetMute())
>
>
> def mute_volume():
>     endpoint().SetMute(1, None)
>
>
> def unmute_volume():
>     endpoint().SetMute(0, None)
>
>
> def toggle_mute():
>     endpoint().SetMute(0 if is_muted() else 1, None)
>     return is_muted()
>
>
> if __name__ == "__main__":
>     print("muted:", is_muted())
> ```

## Tests
Checked by [[tests/test_system|test_system.py]], [[tests/test_pc_control|test_pc_control.py]]. See [[02 - Overview/Tests overview]].

## Related
- Same folder: [[system/get_volume]], [[system/set_volume]], [[system/brightness_control]], [[system/lock_pc]], [[system/sleep_pc]], [[system/shutdown_pc]], [[system/restart_pc]], [[system/wifi_control]], [[system/bluetooth_control]], [[system/battery_status]], [[system/screenshot_save]]
- Folder overview: [[03 - Folder overviews/Folder - system]] · Home: [[00 - MAIN INFO]]
