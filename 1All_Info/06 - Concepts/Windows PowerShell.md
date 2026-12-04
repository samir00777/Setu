---
title: "Windows PowerShell"
aliases:
  - "Windows PowerShell"
type: "concept"
kind: "Windows tool"
used-in-files: 13
tags:
  - "voice-pc-assistant"
  - "concept"
---
# Windows PowerShell

> Windows PowerShell is the command-line program (`powershell.exe`) that ships with Windows.

*Windows tool* · used by **13** files of this project · [[06 - Concepts/Concepts index|all concepts]] · Home: [[00 - MAIN INFO]]

## What it is
Windows PowerShell is the command-line program (`powershell.exe`) that ships with Windows. Python cannot reach some Windows features directly - the list of Start menu apps, screen brightness, Wi-Fi and Bluetooth switches, the built-in text reader (OCR) - but PowerShell can, because it can call the Windows Management and Windows Runtime interfaces. So these files start PowerShell with `subprocess`, give it a small command or script, and read back the text it prints.

**How it is started.** The project always calls `powershell` with a few flags: `-NoProfile` (do not load the user's start-up script, so it starts faster and behaves the same on every PC), `-Command` (the next argument is a command to run) or `-File` (the next argument is a script file to run), and sometimes `-ExecutionPolicy Bypass` (allow running that script file; this applies only to this one run and changes no setting on the PC).

**Why the output is plain text.** PowerShell normally works with objects, but anything it prints to the console reaches Python as text. The commands in this project therefore build simple lines: for example a name and an id separated by a TAB character (`[char]9`), which Python then splits.

**UTF-8 output.** The first part of such commands is `[Console]::OutputEncoding=[Text.Encoding]::UTF8`. It makes PowerShell print UTF-8, so non-English letters survive the trip to Python.

**Temporary script files.** Longer programs (the OCR reader and the Wi-Fi / Bluetooth switch) are written to a temporary `.ps1` file, run with `-File`, and the file is deleted afterwards. This avoids quoting problems of very long command lines.

## A small example
```python
import subprocess

run = subprocess.run(
    ["powershell", "-NoProfile", "-Command", "Get-Date -Format yyyy-MM-dd"],
    capture_output=True, timeout=30)
print(run.stdout.decode("utf-8", "replace").strip())   # e.g. 2026-12-02
```

## Key things to know
| Flag / part | Meaning |
|---|---|
| `-NoProfile` | Do not run the user's profile script: faster, predictable. |
| `-Command <text>` | Run the given text as a command. |
| `-File <path>` | Run a script file. |
| `-ExecutionPolicy Bypass` | For this run only, do not block the script because of the script-execution policy. |
| `[Console]::OutputEncoding` | The text encoding PowerShell uses when it prints. |
| `[char]9` | A TAB character, used to separate columns that Python splits again. |

## Common mistakes and limits
- Starting PowerShell takes a moment, so calls that need it are slower than direct Windows calls.
- Quoting inside long commands is easy to get wrong; that is why long programs go into a `.ps1` file.
- Windows PowerShell 5.1 (the one built into Windows) is used, because the Windows Runtime features need it.

## How this project uses it
| File | How it uses it |
|---|---|
| [[apps/find_app\|find_app.py]] | Same PowerShell command as `scan_apps`: `Get-StartApps` printed as `Name<TAB>AppID` lines in UTF-8, started with `-NoProfile -Command`. |
| [[apps/launch\|launch.py]] | Same `Get-StartApps` command as `scan_apps` to read the installed apps; the app itself is started by `explorer.exe`, not by PowerShell. |
| [[apps/scan_apps\|scan_apps.py]] | The command text given to PowerShell is `[Console]::OutputEncoding=[Text.Encoding]::UTF8; Get-StartApps \| ForEach-Object { $_.Name + [char]9 + $_.AppID }`. |
| [[screen/find_text\|find_text.py]] | Uses the same temporary OCR script as `read_text` (see the OCR concept): PowerShell turns the screenshot into word positions, one TAB-separated line per word. |
| [[screen/read_text\|read_text.py]] | The `OCR_SCRIPT` text is written to a temporary `ps1` file (with a UTF-8 byte-order mark, so PowerShell reads it as UTF-8) and run with `-File`. |
| [[screen/wait_for_text\|wait_for_text.py]] | Uses the same temporary OCR script as `read_text`, once per check in the waiting loop. |
| [[system/bluetooth_control\|bluetooth_control.py]] | `RADIO_SCRIPT` (written to a temporary `radio.ps1`) takes two arguments, `$Kind` and `$Action`. |
| [[system/brightness_control\|brightness_control.py]] | Reading: `(Get-CimInstance -Namespace root/WMI -ClassName WmiMonitorBrightness).CurrentBrightness`. |
| [[system/wifi_control\|wifi_control.py]] | `RADIO_SCRIPT` (written to a temporary `radio.ps1`) takes two arguments, `$Kind` and `$Action`. |
| [[tests/test_apps\|test_apps.py]] | Fake PowerShell output (`Name<TAB>AppID` lines as bytes) is fed to `scan_apps` to test the parsing, including broken UTF-8 and duplicate AppIDs. |
| [[tests/test_clipboard\|test_clipboard.py]] | A short PowerShell command creates a bitmap and puts it on the clipboard (`[Windows.Forms.Clipboard]::SetImage(...)`), to test the case \*the clipboard holds a picture, not text\*. |
| [[tests/test_system\|test_system.py]] | Tests check that the brightness commands contain `Brightness=[byte]N` and `Timeout=[uint32]1`, and that the Wi-Fi and Bluetooth functions call `_radio` with the right `kind` and `action` (the real PowerShell script is not run in those ... |
| [[tests/test_ui_control\|test_ui_control.py]] | The test window is built by a PowerShell script using Windows Forms (`System.Windows.Forms`): a `TextBox`, `CheckBox`, `ComboBox`, `Label` and three `Button` controls (one disabled), plus an optional button that appears after 3.5 seconds. |

## Related concepts
[[06 - Concepts/subprocess|subprocess]] · [[06 - Concepts/Start menu apps (Get-StartApps)|The Start menu app list (Get-StartApps and AppID)]] · [[06 - Concepts/WMI brightness|WMI (reading and setting screen brightness)]] · [[06 - Concepts/Wi-Fi and Bluetooth radios|Radios: Wi-Fi and Bluetooth (Windows Runtime)]] · [[06 - Concepts/OCR (Windows built-in)|OCR with the Windows built-in engine]] · [[06 - Concepts/tempfile|tempfile (temporary folders)]]

## Where to learn more
Microsoft Learn: Windows PowerShell, `Get-StartApps`, `Get-CimInstance`. (Search for that name; the official documentation is the reference.)
