---
title: "WMI (reading and setting screen brightness)"
aliases:
  - "WMI (reading and setting screen brightness)"
  - "WMI brightness"
type: "concept"
kind: "Windows"
used-in-files: 1
tags:
  - "voice-pc-assistant"
  - "concept"
---
# WMI (reading and setting screen brightness)

> WMI (Windows Management Instrumentation, called through the PowerShell cmdlets `Get-CimInstance` / `Invoke-CimMethod`) is a Windows service that exposes hardware and system settings as named classes.

*Windows* · used by **1** files of this project · [[06 - Concepts/Concepts index|all concepts]] · Home: [[00 - MAIN INFO]]

## What it is
WMI (Windows Management Instrumentation, called through the PowerShell cmdlets `Get-CimInstance` / `Invoke-CimMethod`) is a Windows service that exposes hardware and system settings as named classes. For a laptop screen, the class `WmiMonitorBrightness` (namespace `root/WMI`) holds the current brightness, and the method `WmiSetBrightness` of `WmiMonitorBrightnessMethods` sets it.

`WmiSetBrightness(Timeout, Brightness)` takes a 32-bit `Timeout` (seconds over which to change) and an 8-bit `Brightness` (0-100). The types must be given explicitly (`[uint32]1`, `[byte]50`); an untyped value was rejected by WMI, which a test found.

Most external monitors do not offer this interface, so `get_brightness` then returns `None`.

## A small example
```powershell
powershell -NoProfile -Command "(Get-CimInstance -Namespace root/WMI -ClassName WmiMonitorBrightness).CurrentBrightness"
```

## Common mistakes and limits
- Works on laptop panels and some monitors only; other screens need their own buttons or DDC/CI tools.

## How this project uses it
| File | How it uses it |
|---|---|
| [[system/brightness_control\|brightness_control.py]] | `get_brightness()` reads `CurrentBrightness` (first line of the output must be digits, otherwise `None` - for example on an external monitor). |

## Related concepts
[[06 - Concepts/Windows PowerShell|Windows PowerShell]] · [[06 - Concepts/subprocess|subprocess]]

## Where to learn more
Microsoft Learn: WmiMonitorBrightness class. (Search for that name; the official documentation is the reference.)
