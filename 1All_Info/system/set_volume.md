---
title: "set_volume.py"
aliases:
  - "set_volume.py"
  - "set_volume"
type: "code-file"
project-folder: "system"
path: "system/set_volume.py"
source: "C:\\Users\\samir\\OneDrive\\Desktop\\BBT\\Voice-Controlled PC Assistant\\system\\set_volume.py"
lines: 32
functions:
  - "endpoint"
  - "set_volume"
  - "change_volume"
windows-api: []
libraries:
  - "pycaw"
tested-by:
  - "[[tests/test_system]]"
  - "[[tests/test_pc_control]]"
concepts:
  - "[[06 - Concepts/pycaw]]"
  - "[[06 - Concepts/Input validation]]"
  - "[[06 - Concepts/Standalone file and demo guard]]"
tags:
  - "voice-pc-assistant"
  - "code"
  - "folder/system"
---
# set_volume.py

> Sets or changes the speaker volume.

Part of [[03 - Folder overviews/Folder - system|the system folder]] · Project path `system/set_volume.py` · Python 3.11 · 32 lines · **standalone file**: it imports no other project file.

## What it does
Sets or changes the speaker volume.

## Functions
| Function | Signature | Meaning |
|---|---|---|
| `set_volume` | `set_volume(percent)` | sets it, clamped to 0-100, returns the value. |
| `change_volume` | `change_volume(delta)` | louder (+) or quieter (-). |

## How it works
SetMasterVolumeLevelScalar with percent/100. Values below 0 or above 100 are pulled to the limits, so a typo cannot blast the speakers beyond 100.

<!-- concepts:start -->
## Concepts explained

> [!info] What this section is
> It explains, in plain language, every tool, library and Windows idea this file relies on. For each one you get **what it is**, then **exactly how this file uses it**, with the real lines of code. Longer versions with examples and common mistakes are in the concept notes (folder `06 - Concepts`).

**In this file:** [[06 - Concepts/pycaw|pycaw (speaker volume and mute)]] · [[06 - Concepts/Input validation|Input validation]] · [[06 - Concepts/Standalone file and demo guard|The standalone file and its demo guard]]

### 1. pycaw (speaker volume and mute)

**What it is.** `pycaw` is a Python wrapper for the Windows **Core Audio** interface, which is built on **COM** (Component Object Model, Windows' way for programs to expose objects). `AudioUtilities.GetSpeakers()` returns the default speakers; its `.EndpointVolume` object offers `GetMasterVolumeLevelScalar()` / `SetMasterVolumeLevelScalar(value, None)` (a number from 0.0 to 1.0) and `GetMute()` / `SetMute(value, None)`.

**How this file uses it.** `SetMasterVolumeLevelScalar(percent / 100, None)` sets the volume after the percent was clamped to 0-100. `change_volume(delta)` reads the current level, adds the change and calls `set_volume`.

**In the code:**

```python
# line 9
from pycaw.pycaw import AudioUtilities

# line 13
    return AudioUtilities.GetSpeakers().EndpointVolume

# line 20
    endpoint().SetMasterVolumeLevelScalar(percent / 100, None)

# line 27
    current = round(endpoint().GetMasterVolumeLevelScalar() * 100)
```

*Full explanation with example and common mistakes: [[06 - Concepts/pycaw|pycaw]].*

### 2. Input validation

**What it is.** *Check first, act second.* Before a function presses a key, moves the cursor, deletes a file or starts a program, it checks that every argument makes sense. A wrong command then stops with a clear error message instead of doing something half-way or something unwanted. The checks use `isinstance(...)` and `raise TypeError(...)` / `raise ValueError(...)`.

**How this file uses it.** Before anything is done, the file checks its arguments and raises a clear error for a wrong one. The errors it can raise by itself are listed below.

- line 18: `TypeError` - percent must be a number, got ...
- line 26: `TypeError` - delta must be a number, got ...

*Full explanation with example and common mistakes: [[06 - Concepts/Input validation|Input validation]].*

### 3. The standalone file and its demo guard

**What it is.** Every project file ends with `if __name__ == "__main__":` followed by a small demo. Python sets the special name `__name__` to `"__main__"` only when the file is **run directly** (`python click.py`). When another program loads the file, `__name__` is the module's name and the block is skipped. So one file can be both a **library** (other code calls its functions) and a **runnable demo**.

**How this file uses it.** The file ends with a demo that runs only when you start the file directly. Because the file imports no other project file, it works alone.

```python
# line 31
if __name__ == "__main__":
    print("example: set_volume(40)")
```

*Full explanation with example and common mistakes: [[06 - Concepts/Standalone file and demo guard|Standalone file and demo guard]].*

<!-- concepts:end -->

## Windows API and libraries used
- **Third-party libraries:** `pycaw`
- No network call is made by the code in this file.

## Errors it handles
Non-numbers (text, None, True, NaN) raise TypeError and the volume is not touched.

## How to call it
```python
pc.system.set_volume(40)
pc.system.change_volume(+10)
```

Names in [[04 - pc_control/pc_control|pc_control.py]]:

| Direct call | Guarded call with logging | Function in this file |
|---|---|---|
| `pc.system.set_volume(...)` | `pc.run("system.set_volume", ...)` | `set_volume()` |
| `pc.system.change_volume(...)` | `pc.run("system.change_volume", ...)` | `change_volume()` |

## Run this file alone
```powershell
cd system
python set_volume.py
```
Most demos wait 3 seconds first, so you can click into a text box; the demo then uses the real mouse, keyboard or screen.

## Core code
```python
def set_volume(percent):
    if isinstance(percent, bool) or not isinstance(percent, (int, float)) or percent != percent:
        raise TypeError("percent must be a number, got %r" % (percent,))
    percent = max(0, min(100, percent))
    endpoint().SetMasterVolumeLevelScalar(percent / 100, None)
    return percent

def change_volume(delta):
    if isinstance(delta, bool) or not isinstance(delta, (int, float)) or delta != delta:
        raise TypeError("delta must be a number, got %r" % (delta,))
    current = round(endpoint().GetMasterVolumeLevelScalar() * 100)
    return set_volume(current + delta)
```

> [!example]- Full code of set_volume.py (32 lines)
> ```python
> """set_volume.py - set or change the speaker volume.
>
> Standalone file. Run it with:  python set_volume.py
> Needs pycaw (already installed: pip install pycaw).
> set_volume(40)      -> volume becomes 40 (0-100)
> change_volume(+10)  -> 10 louder   (-10 = quieter)
> Both return the new volume.
> """
> from pycaw.pycaw import AudioUtilities
>
>
> def endpoint():
>     return AudioUtilities.GetSpeakers().EndpointVolume
>
>
> def set_volume(percent):
>     if isinstance(percent, bool) or not isinstance(percent, (int, float)) or percent != percent:
>         raise TypeError("percent must be a number, got %r" % (percent,))
>     percent = max(0, min(100, percent))
>     endpoint().SetMasterVolumeLevelScalar(percent / 100, None)
>     return percent
>
>
> def change_volume(delta):
>     if isinstance(delta, bool) or not isinstance(delta, (int, float)) or delta != delta:
>         raise TypeError("delta must be a number, got %r" % (delta,))
>     current = round(endpoint().GetMasterVolumeLevelScalar() * 100)
>     return set_volume(current + delta)
>
>
> if __name__ == "__main__":
>     print("example: set_volume(40)")
> ```

## Tests
Checked by [[tests/test_system|test_system.py]], [[tests/test_pc_control|test_pc_control.py]]. See [[02 - Overview/Tests overview]].

## Related
- [[keyboard/media_keys]] - volume keys
- [[system/get_volume]] - read the level
- Same folder: [[system/get_volume]], [[system/mute_volume]], [[system/brightness_control]], [[system/lock_pc]], [[system/sleep_pc]], [[system/shutdown_pc]], [[system/restart_pc]], [[system/wifi_control]], [[system/bluetooth_control]], [[system/battery_status]], [[system/screenshot_save]]
- Folder overview: [[03 - Folder overviews/Folder - system]] · Home: [[00 - MAIN INFO]]
