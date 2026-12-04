---
title: "battery_status.py"
aliases:
  - "battery_status.py"
  - "battery_status"
type: "code-file"
project-folder: "system"
path: "system/battery_status.py"
source: "C:\\Users\\samir\\OneDrive\\Desktop\\BBT\\Voice-Controlled PC Assistant\\system\\battery_status.py"
lines: 20
functions:
  - "battery_status"
windows-api: []
libraries:
  - "psutil"
tested-by:
  - "[[tests/test_system]]"
  - "[[tests/test_pc_control]]"
concepts:
  - "[[06 - Concepts/psutil]]"
  - "[[06 - Concepts/Standalone file and demo guard]]"
tags:
  - "voice-pc-assistant"
  - "code"
  - "folder/system"
---
# battery_status.py

> Battery level and charging state.

Part of [[03 - Folder overviews/Folder - system|the system folder]] · Project path `system/battery_status.py` · Python 3.11 · 20 lines · **standalone file**: it imports no other project file.

## What it does
Battery level and charging state.

## Functions
| Function | Signature | Meaning |
|---|---|---|
| `battery_status` | `battery_status()` | {'percent', 'plugged_in', 'minutes_left'} or None on a PC without a battery. |

## How it works
psutil.sensors_battery gives percent, power-plugged and seconds left; seconds become minutes, and Windows' special values (-1 unknown, -2 unlimited while charging) become None.

<!-- concepts:start -->
## Concepts explained

> [!info] What this section is
> It explains, in plain language, every tool, library and Windows idea this file relies on. For each one you get **what it is**, then **exactly how this file uses it**, with the real lines of code. Longer versions with examples and common mistakes are in the concept notes (folder `06 - Concepts`).

**In this file:** [[06 - Concepts/psutil|psutil (processes and battery)]] · [[06 - Concepts/Standalone file and demo guard|The standalone file and its demo guard]]

### 1. psutil (processes and battery)

**What it is.** `psutil` reads information about running processes and the hardware. This project uses it to list processes by name (`process_iter`), end them (`terminate`, `kill`, `wait_procs`) and read the battery (`sensors_battery`). It gives the same answers on every system, so the code does not need Windows-specific calls for these jobs.

**How this file uses it.** `psutil.sensors_battery()` returns percent, power-plugged and seconds left (or `None` without a battery). The code rounds the percent, turns seconds into minutes, and replaces Windows' special values (-1, -2) by `None`.

**In the code:**

```python
# line 12
    b = psutil.sensors_battery()
```

*Full explanation with example and common mistakes: [[06 - Concepts/psutil|psutil]].*

### 2. The standalone file and its demo guard

**What it is.** Every project file ends with `if __name__ == "__main__":` followed by a small demo. Python sets the special name `__name__` to `"__main__"` only when the file is **run directly** (`python click.py`). When another program loads the file, `__name__` is the module's name and the block is skipped. So one file can be both a **library** (other code calls its functions) and a **runnable demo**.

**How this file uses it.** The file ends with a demo that runs only when you start the file directly. Because the file imports no other project file, it works alone.

```python
# line 19
if __name__ == "__main__":
    print(battery_status())
```

*Full explanation with example and common mistakes: [[06 - Concepts/Standalone file and demo guard|Standalone file and demo guard]].*

<!-- concepts:end -->

## Windows API and libraries used
- **Third-party libraries:** `psutil`
- No network call is made by the code in this file.

## Errors it handles
None.

## How to call it
```python
print(pc.system.battery_status())   # {'percent': 100, 'plugged_in': True, 'minutes_left': None}
```

Names in [[04 - pc_control/pc_control|pc_control.py]]:

| Direct call | Guarded call with logging | Function in this file |
|---|---|---|
| `pc.system.battery_status(...)` | `pc.run("system.battery_status", ...)` | `battery_status()` |

## Run this file alone
```powershell
cd system
python battery_status.py
```
Most demos wait 3 seconds first, so you can click into a text box; the demo then uses the real mouse, keyboard or screen.

## Core code
```python
def battery_status():
    b = psutil.sensors_battery()
    if b is None:
        return None
    left = b.secsleft // 60 if isinstance(b.secsleft, int) and b.secsleft >= 0 else None
    return {"percent": round(b.percent), "plugged_in": bool(b.power_plugged), "minutes_left": left}
```

> [!example]- Full code of battery_status.py (20 lines)
> ```python
> """battery_status.py - battery level and charging state.
>
> Standalone file. Run it with:  python battery_status.py
> Needs psutil (already installed: pip install psutil).
> battery_status() -> {'percent': 80, 'plugged_in': True, 'minutes_left': 95 or None}
> Returns None on a PC without a battery.
> """
> import psutil
>
>
> def battery_status():
>     b = psutil.sensors_battery()
>     if b is None:
>         return None
>     left = b.secsleft // 60 if isinstance(b.secsleft, int) and b.secsleft >= 0 else None
>     return {"percent": round(b.percent), "plugged_in": bool(b.power_plugged), "minutes_left": left}
>
>
> if __name__ == "__main__":
>     print(battery_status())
> ```

## Tests
Checked by [[tests/test_system|test_system.py]], [[tests/test_pc_control|test_pc_control.py]]. See [[02 - Overview/Tests overview]].

## Related
- Same folder: [[system/get_volume]], [[system/set_volume]], [[system/mute_volume]], [[system/brightness_control]], [[system/lock_pc]], [[system/sleep_pc]], [[system/shutdown_pc]], [[system/restart_pc]], [[system/wifi_control]], [[system/bluetooth_control]], [[system/screenshot_save]]
- Folder overview: [[03 - Folder overviews/Folder - system]] · Home: [[00 - MAIN INFO]]
