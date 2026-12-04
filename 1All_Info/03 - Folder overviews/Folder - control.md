---
title: "Folder - control"
aliases:
  - "control folder"
type: "folder-overview"
project-folder: "control"
files: 6
lines: 286
tags:
  - "voice-pc-assistant"
  - "folder-overview"
  - "folder/control"
---
# Folder: control

> control - timing, retries, kill switch, log, safe mode

Project path `control/` · 6 standalone files · 286 lines of code in total.

## The idea
These files do not touch the PC. They make the other parts safe and reliable: waiting for things to be ready, retrying when something is flaky, stopping everything at once, recording what happened and asking before dangerous actions. The `logs` folder inside holds actions.log.

## Files in this folder
| File | Functions | What it does |
|---|---|---|
| [[control/wait\|wait.py]] | `wait` | Pauses for a number of seconds. |
| [[control/wait_until\|wait_until.py]] | `wait_until` | Keeps checking a condition until it becomes true. |
| [[control/retry\|retry.py]] | `retry` | Runs an action again if it fails. |
| [[control/kill_switch\|kill_switch.py]] | `start_kill_switch`, `is_stopped`, `release_everything` | A global hotkey (default Ctrl+Alt+Esc) that stops everything at once. |
| [[control/action_log\|action_log.py]] | `log_action`, `logged`, `read_log` | Records every action and its result in a log file. |
| [[control/safe_mode\|safe_mode.py]] | `level_of`, `confirm_action`, `set_safe_mode` | Asks for confirmation before dangerous actions. |

## Names in pc_control.py
| Direct call | Guarded call |
|---|---|
| `pc.control.wait(...)` | `pc.run("control.wait", ...)` |
| `pc.control.wait_until(...)` | `pc.run("control.wait_until", ...)` |
| `pc.control.retry(...)` | `pc.run("control.retry", ...)` |
| `pc.control.start_kill_switch(...)` | `pc.run("control.start_kill_switch", ...)` |
| `pc.control.is_stopped(...)` | `pc.run("control.is_stopped", ...)` |
| `pc.control.release_everything(...)` | `pc.run("control.release_everything", ...)` |
| `pc.control.log_action(...)` | `pc.run("control.log_action", ...)` |
| `pc.control.logged(...)` | `pc.run("control.logged", ...)` |
| `pc.control.read_log(...)` | `pc.run("control.read_log", ...)` |
| `pc.control.set_safe_mode(...)` | `pc.run("control.set_safe_mode", ...)` |
| `pc.control.level_of(...)` | `pc.run("control.level_of", ...)` |
| `pc.control.confirm_action(...)` | `pc.run("control.confirm_action", ...)` |

## What this folder is built on
- **Windows functions:** `GetMessageW`, `RegisterHotKey`, `keybd_event`, `mouse_event`
- **Third-party libraries:** none (Python standard library only)

## Tests
[[tests/test_control|test_control.py]] · registry checks in [[tests/test_pc_control]].
<!-- concepts-folder:start -->
## Concepts used in this folder
- [[06 - Concepts/Mouse events|Mouse events (mouse_event)]]
- [[06 - Concepts/Keyboard events|Keyboard events (keybd_event and virtual-key codes)]]
- [[06 - Concepts/Hotkeys and message loop|Global hotkeys and the message loop]]
- [[06 - Concepts/threading|threading]]
- [[06 - Concepts/json|json]]
- [[06 - Concepts/Decorators|decorators (functools.wraps)]]
- [[06 - Concepts/Windows API|The Windows API (user32, kernel32, gdi32 ...)]]
- [[06 - Concepts/ctypes|ctypes (calling Windows from Python)]]
- [[06 - Concepts/os module and paths|os and os.path (files and folders)]]
- [[06 - Concepts/time - pausing and polling|time: pausing and polling]]
- [[06 - Concepts/Input validation|Input validation]]
- [[06 - Concepts/Standalone file and demo guard|The standalone file and its demo guard]]

Each file's note explains how it uses them, with the real lines of code.
<!-- concepts-folder:end -->


Home: [[00 - MAIN INFO]] · How the files connect: [[04 - pc_control/pc_control]]
