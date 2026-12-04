---
title: "Power commands: lock, sleep, shutdown, restart"
aliases:
  - "Power commands: lock, sleep, shutdown, restart"
  - "Power commands"
type: "concept"
kind: "Windows"
used-in-files: 6
tags:
  - "voice-pc-assistant"
  - "concept"
---
# Power commands: lock, sleep, shutdown, restart

> Four different Windows mechanisms are used.

*Windows* · used by **6** files of this project · [[06 - Concepts/Concepts index|all concepts]] · Home: [[00 - MAIN INFO]]

## What it is
Four different Windows mechanisms are used. **Lock:** `user32.LockWorkStation()`. **Sleep:** `powrprof.SetSuspendState(0, 0, 0)` (the first 0 means sleep; a 1 would hibernate). **Shutdown and restart:** the program `shutdown.exe`, started with `subprocess`: `shutdown /s /t 60` (shut down in 60 seconds), `shutdown /r /t 60` (restart), and `shutdown /a` (abort a scheduled shutdown).

The delay must be between 0 and 315,360,000 seconds (10 years); the default is 30 seconds, so there is time to cancel.

These actions are classed as dangerous in `safe_mode`, so `pc.run()` asks for a clear *yes* first.

The tests check only the exact command that would be sent (against fakes); nothing real is shut down.

## A small example
```python
import subprocess
subprocess.run(["shutdown", "/s", "/t", "60"], check=True)   # shut down in 60 s
subprocess.run(["shutdown", "/a"])                          # changed my mind: abort
```

## Key things to know
| Option | Meaning |
|---|---|
| `/s` | shut down |
| `/r` | restart |
| `/t N` | wait N seconds first |
| `/a` | abort a scheduled shutdown |

## Common mistakes and limits
- Unsaved work is lost on shutdown or restart.

## How this project uses it
| File | How it uses it |
|---|---|
| [[system/lock_pc\|lock_pc.py]] | `ctypes.windll.user32.LockWorkStation()` - one call, no arguments. |
| [[system/restart_pc\|restart_pc.py]] | Same as `shutdown_pc` but with `shutdown /r`. |
| [[system/shutdown_pc\|shutdown_pc.py]] | The delay is validated (0 to 315,360,000 seconds; a number, not a bool or NaN) and passed to `shutdown /s /t <seconds>`. |
| [[system/sleep_pc\|sleep_pc.py]] | `ctypes.windll.powrprof.SetSuspendState(0, 0, 0)`: the first argument `0` means \*sleep\* (a `1` would hibernate), the other two are \*force\* and \*disable wake events\*, both off. |
| [[tests/conftest\|conftest.py]] | The `Spy` class lists `LockWorkStation` among the calls it records instead of performing, so a test can never really lock the PC. |
| [[tests/test_system\|test_system.py]] | Lock, sleep, shutdown and restart are tested only as \*commands\*: a fake `ctypes` module records `LockWorkStation()` and `SetSuspendState(0, 0, 0)`, and a recorder replaces `subprocess.run`. |

## Related concepts
[[06 - Concepts/subprocess|subprocess]] · [[06 - Concepts/Windows API|The Windows API (user32, kernel32, gdi32 ...)]]

## Where to learn more
Microsoft Learn: `shutdown` command; `SetSuspendState`. (Search for that name; the official documentation is the reference.)
