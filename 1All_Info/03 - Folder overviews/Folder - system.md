---
title: "Folder - system"
aliases:
  - "system folder"
type: "folder-overview"
project-folder: "system"
files: 12
lines: 393
tags:
  - "voice-pc-assistant"
  - "folder-overview"
  - "folder/system"
---
# Folder: system

> system - volume, brightness, power, radios, battery, screenshots

Project path `system/` · 12 standalone files · 393 lines of code in total.

## The idea
These files talk to Windows itself instead of to a window: the audio system (pycaw), the display (WMI through PowerShell), the power commands, the radio devices (Wi-Fi, Bluetooth) and the battery (psutil). Actions that can interrupt your work (lock, sleep, shutdown, restart) are tested only against fakes, and in pc.run() shutdown and restart always ask for confirmation.

## Files in this folder
| File | Functions | What it does |
|---|---|---|
| [[system/get_volume\|get_volume.py]] | `get_volume`, `endpoint` | Reads the speaker volume (0-100). |
| [[system/set_volume\|set_volume.py]] | `set_volume`, `change_volume` | Sets or changes the speaker volume. |
| [[system/mute_volume\|mute_volume.py]] | `mute_volume`, `unmute_volume`, `toggle_mute`, `is_muted` | Mutes, unmutes, toggles or checks the speakers. |
| [[system/brightness_control\|brightness_control.py]] | `get_brightness`, `set_brightness` | Reads or sets the screen brightness (0-100) on laptop screens and monitors that support it. |
| [[system/lock_pc\|lock_pc.py]] | `lock_pc` | Locks the computer (like Win+L). |
| [[system/sleep_pc\|sleep_pc.py]] | `sleep_pc` | Puts the computer to sleep. |
| [[system/shutdown_pc\|shutdown_pc.py]] | `shutdown_pc`, `cancel_shutdown` | Shuts the computer down after a delay, and cancels it. |
| [[system/restart_pc\|restart_pc.py]] | `restart_pc`, `cancel_restart` | Restarts the computer after a delay, and cancels it. |
| [[system/wifi_control\|wifi_control.py]] | `wifi_state`, `wifi_on`, `wifi_off` | Turns Wi-Fi on or off, or checks it. |
| [[system/bluetooth_control\|bluetooth_control.py]] | `bluetooth_state`, `bluetooth_on`, `bluetooth_off` | Turns Bluetooth on or off, or checks it. |
| [[system/battery_status\|battery_status.py]] | `battery_status` | Battery level and charging state. |
| [[system/screenshot_save\|screenshot_save.py]] | `screenshot_save` | Takes a screenshot and saves it as a PNG file. |

## Names in pc_control.py
| Direct call | Guarded call |
|---|---|
| `pc.system.get_volume(...)` | `pc.run("system.get_volume", ...)` |
| `pc.system.set_volume(...)` | `pc.run("system.set_volume", ...)` |
| `pc.system.change_volume(...)` | `pc.run("system.change_volume", ...)` |
| `pc.system.mute_volume(...)` | `pc.run("system.mute_volume", ...)` |
| `pc.system.unmute_volume(...)` | `pc.run("system.unmute_volume", ...)` |
| `pc.system.toggle_mute(...)` | `pc.run("system.toggle_mute", ...)` |
| `pc.system.is_muted(...)` | `pc.run("system.is_muted", ...)` |
| `pc.system.get_brightness(...)` | `pc.run("system.get_brightness", ...)` |
| `pc.system.set_brightness(...)` | `pc.run("system.set_brightness", ...)` |
| `pc.system.lock_pc(...)` | `pc.run("system.lock_pc", ...)` |
| `pc.system.sleep_pc(...)` | `pc.run("system.sleep_pc", ...)` |
| `pc.system.shutdown_pc(...)` | `pc.run("system.shutdown_pc", ...)` |
| `pc.system.cancel_shutdown(...)` | `pc.run("system.cancel_shutdown", ...)` |
| `pc.system.restart_pc(...)` | `pc.run("system.restart_pc", ...)` |
| `pc.system.cancel_restart(...)` | `pc.run("system.cancel_restart", ...)` |
| `pc.system.wifi_state(...)` | `pc.run("system.wifi_state", ...)` |
| `pc.system.wifi_on(...)` | `pc.run("system.wifi_on", ...)` |
| `pc.system.wifi_off(...)` | `pc.run("system.wifi_off", ...)` |
| `pc.system.bluetooth_state(...)` | `pc.run("system.bluetooth_state", ...)` |
| `pc.system.bluetooth_on(...)` | `pc.run("system.bluetooth_on", ...)` |
| `pc.system.bluetooth_off(...)` | `pc.run("system.bluetooth_off", ...)` |
| `pc.system.battery_status(...)` | `pc.run("system.battery_status", ...)` |
| `pc.system.screenshot_save(...)` | `pc.run("system.screenshot_save", ...)` |

## What this folder is built on
- **Windows functions:** `GetSystemMetrics`, `LockWorkStation`, `SetProcessDpiAwareness`, `SetSuspendState`
- **Third-party libraries:** `PIL`, `psutil`, `pycaw`

## Tests
[[tests/test_system|test_system.py]] · registry checks in [[tests/test_pc_control]].
<!-- concepts-folder:start -->
## Concepts used in this folder
- [[06 - Concepts/subprocess|subprocess]]
- [[06 - Concepts/Windows PowerShell|Windows PowerShell]]
- [[06 - Concepts/WMI brightness|WMI (reading and setting screen brightness)]]
- [[06 - Concepts/Wi-Fi and Bluetooth radios|Radios: Wi-Fi and Bluetooth (Windows Runtime)]]
- [[06 - Concepts/Power commands|Power commands: lock, sleep, shutdown, restart]]
- [[06 - Concepts/Pillow|Pillow (images and screenshots)]]
- [[06 - Concepts/psutil|psutil (processes and battery)]]
- [[06 - Concepts/pycaw|pycaw (speaker volume and mute)]]
- [[06 - Concepts/tempfile|tempfile (temporary folders)]]
- [[06 - Concepts/Windows API|The Windows API (user32, kernel32, gdi32 ...)]]
- [[06 - Concepts/ctypes|ctypes (calling Windows from Python)]]
- [[06 - Concepts/Screen coordinates and DPI|Screen coordinates and display scaling (DPI)]]
- [[06 - Concepts/os module and paths|os and os.path (files and folders)]]
- [[06 - Concepts/try except finally|try / except / finally]]
- [[06 - Concepts/Input validation|Input validation]]
- [[06 - Concepts/Standalone file and demo guard|The standalone file and its demo guard]]

Each file's note explains how it uses them, with the real lines of code.
<!-- concepts-folder:end -->


Home: [[00 - MAIN INFO]] · How the files connect: [[04 - pc_control/pc_control]]
