---
title: "The Start menu app list (Get-StartApps and AppID)"
aliases:
  - "The Start menu app list (Get-StartApps and AppID)"
  - "Start menu apps (Get-StartApps)"
type: "concept"
kind: "Windows"
used-in-files: 3
tags:
  - "voice-pc-assistant"
  - "concept"
---
# The Start menu app list (Get-StartApps and AppID)

> Windows keeps a list of the apps in the Start menu.

*Windows* · used by **3** files of this project · [[06 - Concepts/Concepts index|all concepts]] · Home: [[00 - MAIN INFO]]

## What it is
Windows keeps a list of the apps in the Start menu. The PowerShell command `Get-StartApps` prints it: each entry has a **Name** (what you see) and an **AppID** (how Windows identifies it). For a classic program the AppID looks like a path or a GUID; for a Microsoft Store app it looks like `Microsoft.WindowsCalculator_8wekyb3d8bbwe!App`. Any entry can be started with `explorer.exe shell:AppsFolder\<AppID>`, which works for both kinds. This list is the assistant's "app index".

The index contains only apps that have a Start menu entry. A portable program that was never installed is not in it (but `launch` also accepts a direct path to an `.exe`).

`find_app` then compares the spoken name with these names using fuzzy matching.

On this PC the list has about 180 entries.

## A small example
```python
import subprocess

run = subprocess.run(["powershell", "-NoProfile", "-Command", "Get-StartApps | Select-Object -First 3"], capture_output=True)
print(run.stdout.decode("utf-8", "replace"))
```

## Common mistakes and limits
- The names are what the app calls itself; `vs code` is not in the list, `Visual Studio Code` is.

## How this project uses it
| File | How it uses it |
|---|---|
| [[apps/find_app\|find_app.py]] | Searches the names returned by `Get-StartApps`. |
| [[apps/launch\|launch.py]] | The AppID of the app that `find_app` chose is the key to start it: `explorer.exe shell:AppsFolder\<AppID>` works for classic programs and Microsoft Store apps alike. |
| [[apps/scan_apps\|scan_apps.py]] | `Get-StartApps` is the whole source of the data. |

## Related concepts
[[06 - Concepts/Windows PowerShell|Windows PowerShell]] · [[06 - Concepts/subprocess|subprocess]] · [[06 - Concepts/difflib|difflib (similar-text matching)]]

## Where to learn more
Microsoft Learn: `Get-StartApps`. (Search for that name; the official documentation is the reference.)
