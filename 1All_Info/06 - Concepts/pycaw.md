---
title: "pycaw (speaker volume and mute)"
aliases:
  - "pycaw (speaker volume and mute)"
  - "pycaw"
type: "concept"
kind: "Third-party library"
used-in-files: 3
tags:
  - "voice-pc-assistant"
  - "concept"
---
# pycaw (speaker volume and mute)

> `pycaw` is a Python wrapper for the Windows **Core Audio** interface, which is built on **COM** (Component Object Model, Windows' way for programs to expose objects).

*Third-party library* · used by **3** files of this project · [[06 - Concepts/Concepts index|all concepts]] · Home: [[00 - MAIN INFO]]

## What it is
`pycaw` is a Python wrapper for the Windows **Core Audio** interface, which is built on **COM** (Component Object Model, Windows' way for programs to expose objects). `AudioUtilities.GetSpeakers()` returns the default speakers; its `.EndpointVolume` object offers `GetMasterVolumeLevelScalar()` / `SetMasterVolumeLevelScalar(value, None)` (a number from 0.0 to 1.0) and `GetMute()` / `SetMute(value, None)`.

The project multiplies by 100 to show a percentage and clamps requests to 0-100, so a typo cannot exceed 100 %.

Muting does not change the volume level: unmuting returns to the same loudness.

The second argument of the Set functions is an *event context*; `None` means no context.

## A small example
```python
from pycaw.pycaw import AudioUtilities

endpoint = AudioUtilities.GetSpeakers().EndpointVolume
print(round(endpoint.GetMasterVolumeLevelScalar() * 100))   # e.g. 36
endpoint.SetMasterVolumeLevelScalar(0.4, None)               # 40 %
```

## Common mistakes and limits
- It controls the *default* playback device only.

## How this project uses it
| File | How it uses it |
|---|---|
| [[system/get_volume\|get_volume.py]] | `AudioUtilities.GetSpeakers().EndpointVolume.GetMasterVolumeLevelScalar()` returns the volume as 0.0-1.0; the code multiplies by 100 and rounds it to a whole number. |
| [[system/mute_volume\|mute_volume.py]] | `GetMute()` reads the mute switch; `SetMute(1, None)` mutes and `SetMute(0, None)` unmutes. |
| [[system/set_volume\|set_volume.py]] | `SetMasterVolumeLevelScalar(percent / 100, None)` sets the volume after the percent was clamped to 0-100. |

## Related concepts
[[06 - Concepts/Windows API|The Windows API (user32, kernel32, gdi32 ...)]] · [[06 - Concepts/Keyboard events|Keyboard events (keybd_event and virtual-key codes)]]

## Where to learn more
pycaw project page; Microsoft Learn: Core Audio APIs. (Search for that name; the official documentation is the reference.)
