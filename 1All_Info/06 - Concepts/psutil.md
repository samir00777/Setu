---
title: "psutil (processes and battery)"
aliases:
  - "psutil (processes and battery)"
  - "psutil"
type: "concept"
kind: "Third-party library"
used-in-files: 5
tags:
  - "voice-pc-assistant"
  - "concept"
---
# psutil (processes and battery)

> `psutil` reads information about running processes and the hardware.

*Third-party library* · used by **5** files of this project · [[06 - Concepts/Concepts index|all concepts]] · Home: [[00 - MAIN INFO]]

## What it is
`psutil` reads information about running processes and the hardware. This project uses it to list processes by name (`process_iter`), end them (`terminate`, `kill`, `wait_procs`) and read the battery (`sensors_battery`). It gives the same answers on every system, so the code does not need Windows-specific calls for these jobs.

`process_iter(["pid", "name"])` walks all processes and pre-reads the listed fields.

`terminate()` asks a process to stop (it can still clean up); `kill()` ends it at once. `wait_procs(list, timeout)` waits until they are gone and returns `(gone, alive)`; the project kills the survivors and counts only the processes really gone.

`sensors_battery()` returns percent, power-plugged and seconds left, or `None` on a PC without a battery. Seconds left can be `-1` (unknown) or `-2` (unlimited while charging); the project turns those into `None`.

`psutil.AccessDenied` means the process belongs to someone else or is protected; the code reports it as *not ended*.

## A small example
```python
import psutil

for p in psutil.process_iter(["pid", "name"]):
    if p.info["name"] == "notepad.exe":
        p.terminate()
print(psutil.sensors_battery())     # sbattery(percent=100, secsleft=..., power_plugged=True)
```

## Common mistakes and limits
- Ending a process loses its unsaved work; `kill` refuses protected Windows processes and never ends its own process.

## How this project uses it
| File | How it uses it |
|---|---|
| [[apps/is_running\|is_running.py]] | `psutil.process_iter(["pid", "name"])` lists all processes; the code compares the normalised program names (without `.exe`) with the wanted name. |
| [[apps/kill\|kill.py]] | `psutil.process_iter(["name"])` finds the processes with the exact name; `terminate()` asks them to stop, `psutil.wait_procs(..., timeout=wait)` waits, `kill()` ends the survivors, and the result counts only processes that are really gone. |
| [[system/battery_status\|battery_status.py]] | `psutil.sensors_battery()` returns percent, power-plugged and seconds left (or `None` without a battery). |
| [[tests/test_apps\|test_apps.py]] | Starts real `ping` processes to test `kill`, and replaces `psutil.process_iter` / `wait_procs` with fakes to test the \*own process is never killed\* and \*access denied\* cases. |
| [[tests/test_system\|test_system.py]] | Replaces `psutil.sensors_battery` with fake battery values to test every mapping (charging, unknown time, no battery). |

## Related concepts
[[06 - Concepts/Windows and handles|Windows, handles and window states]] · [[06 - Concepts/try except finally|try / except / finally]]

## Where to learn more
psutil documentation: `Process`, `sensors_battery`. (Search for that name; the official documentation is the reference.)
