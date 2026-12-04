---
title: "Radios: Wi-Fi and Bluetooth (Windows Runtime)"
aliases:
  - "Radios: Wi-Fi and Bluetooth (Windows Runtime)"
  - "Wi-Fi and Bluetooth radios"
type: "concept"
kind: "Windows"
used-in-files: 2
tags:
  - "voice-pc-assistant"
  - "concept"
---
# Radios: Wi-Fi and Bluetooth (Windows Runtime)

> Windows treats Wi-Fi and Bluetooth as *radios*.

*Windows* · used by **2** files of this project · [[06 - Concepts/Concepts index|all concepts]] · Home: [[00 - MAIN INFO]]

## What it is
Windows treats Wi-Fi and Bluetooth as *radios*. The Windows Runtime class `Windows.Devices.Radios.Radio` can list them (`GetRadiosAsync`), tell their `Kind` (`WiFi`, `Bluetooth` ...) and `State` (`On`, `Off`), and switch them (`SetStateAsync`). PowerShell 5.1 can use that class, so the project runs a small PowerShell script and reads the state it prints.

Many Windows Runtime calls are *asynchronous* (they return before they finish). The script converts each one to a .NET task with `AsTask`, waits for it, and reads the result.

The script first asks for permission with `Radio.RequestAccessAsync()`.

Output is one word: `On`, `Off`, or `NONE` when there is no such adapter (Python turns that into `None`).

## A small example
```python
# state of the Wi-Fi radio, from Python through the project
import pc_control as pc
print(pc.system.wifi_state())      # "On"
```

## Common mistakes and limits
- Switching Wi-Fi off also cuts your internet connection.
- A PC without the adapter gives `None`, not an error.

## How this project uses it
| File | How it uses it |
|---|---|
| [[system/bluetooth_control\|bluetooth_control.py]] | `bluetooth_state()`, `bluetooth_on()` and `bluetooth_off()` all call `_radio('Bluetooth', action)`. |
| [[system/wifi_control\|wifi_control.py]] | `wifi_state()`, `wifi_on()` and `wifi_off()` all call `_radio('WiFi', action)`. |

## Related concepts
[[06 - Concepts/Windows PowerShell|Windows PowerShell]] · [[06 - Concepts/subprocess|subprocess]] · [[06 - Concepts/tempfile|tempfile (temporary folders)]]

## Where to learn more
Microsoft Learn: Windows.Devices.Radios.Radio. (Search for that name; the official documentation is the reference.)
