---
title: "get_volume.py"
aliases:
  - "get_volume.py"
  - "get_volume"
type: "code-file"
project-folder: "system"
path: "system/get_volume.py"
source: "C:\\Users\\samir\\OneDrive\\Desktop\\BBT\\Voice-Controlled PC Assistant\\system\\get_volume.py"
lines: 18
functions:
  - "endpoint"
  - "get_volume"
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
# get_volume.py

> Reads the speaker volume (0-100).

Part of [[03 - Folder overviews/Folder - system|the system folder]] · Project path `system/get_volume.py` · Python 3.11 · 18 lines · **standalone file**: it imports no other project file.

## What it does
Reads the speaker volume (0-100).

## Functions
| Function | Signature | Meaning |
|---|---|---|
| `get_volume` | `get_volume()` | the volume as a whole number. |
| `endpoint` | `endpoint()` | the Windows audio endpoint (pycaw). |

## How it works
pycaw opens the default speakers' endpoint; GetMasterVolumeLevelScalar returns 0.0-1.0, which is multiplied by 100 and rounded.

<!-- concepts:start -->
## Concepts explained

> [!info] What this section is
> It explains, in plain language, every tool, library and Windows idea this file relies on. For each one you get **what it is**, then **exactly how this file uses it**, with the real lines of code. Longer versions with examples and common mistakes are in the concept notes (folder `06 - Concepts`).

**In this file:** [[06 - Concepts/pycaw|pycaw (speaker volume and mute)]] · [[06 - Concepts/Standalone file and demo guard|The standalone file and its demo guard]]

### 1. pycaw (speaker volume and mute)

**What it is.** `pycaw` is a Python wrapper for the Windows **Core Audio** interface, which is built on **COM** (Component Object Model, Windows' way for programs to expose objects). `AudioUtilities.GetSpeakers()` returns the default speakers; its `.EndpointVolume` object offers `GetMasterVolumeLevelScalar()` / `SetMasterVolumeLevelScalar(value, None)` (a number from 0.0 to 1.0) and `GetMute()` / `SetMute(value, None)`.

**How this file uses it.** `AudioUtilities.GetSpeakers().EndpointVolume.GetMasterVolumeLevelScalar()` returns the volume as 0.0-1.0; the code multiplies by 100 and rounds it to a whole number.

**In the code:**

```python
# line 6
from pycaw.pycaw import AudioUtilities

# line 10
    return AudioUtilities.GetSpeakers().EndpointVolume

# line 14
    return round(endpoint().GetMasterVolumeLevelScalar() * 100)
```

*Full explanation with example and common mistakes: [[06 - Concepts/pycaw|pycaw]].*

### 2. The standalone file and its demo guard

**What it is.** Every project file ends with `if __name__ == "__main__":` followed by a small demo. Python sets the special name `__name__` to `"__main__"` only when the file is **run directly** (`python click.py`). When another program loads the file, `__name__` is the module's name and the block is skipped. So one file can be both a **library** (other code calls its functions) and a **runnable demo**.

**How this file uses it.** The file ends with a demo that runs only when you start the file directly. Because the file imports no other project file, it works alone.

```python
# line 17
if __name__ == "__main__":
    print("volume:", get_volume())
```

*Full explanation with example and common mistakes: [[06 - Concepts/Standalone file and demo guard|Standalone file and demo guard]].*

<!-- concepts:end -->

## Windows API and libraries used
- **Third-party libraries:** `pycaw`
- No network call is made by the code in this file.

## Errors it handles
None - read-only.

## How to call it
```python
print(pc.system.get_volume())
```

Names in [[04 - pc_control/pc_control|pc_control.py]]:

| Direct call | Guarded call with logging | Function in this file |
|---|---|---|
| `pc.system.get_volume(...)` | `pc.run("system.get_volume", ...)` | `get_volume()` |

## Run this file alone
```powershell
cd system
python get_volume.py
```
Most demos wait 3 seconds first, so you can click into a text box; the demo then uses the real mouse, keyboard or screen.

## Core code
```python
def get_volume():
    return round(endpoint().GetMasterVolumeLevelScalar() * 100)
```

> [!example]- Full code of get_volume.py (18 lines)
> ```python
> """get_volume.py - read the speaker volume (0-100).
>
> Standalone file. Run it with:  python get_volume.py
> Needs pycaw (already installed: pip install pycaw).
> """
> from pycaw.pycaw import AudioUtilities
>
>
> def endpoint():
>     return AudioUtilities.GetSpeakers().EndpointVolume
>
>
> def get_volume():
>     return round(endpoint().GetMasterVolumeLevelScalar() * 100)
>
>
> if __name__ == "__main__":
>     print("volume:", get_volume())
> ```

## Tests
Checked by [[tests/test_system|test_system.py]], [[tests/test_pc_control|test_pc_control.py]]. See [[02 - Overview/Tests overview]].

## Related
- Same folder: [[system/set_volume]], [[system/mute_volume]], [[system/brightness_control]], [[system/lock_pc]], [[system/sleep_pc]], [[system/shutdown_pc]], [[system/restart_pc]], [[system/wifi_control]], [[system/bluetooth_control]], [[system/battery_status]], [[system/screenshot_save]]
- Folder overview: [[03 - Folder overviews/Folder - system]] · Home: [[00 - MAIN INFO]]
