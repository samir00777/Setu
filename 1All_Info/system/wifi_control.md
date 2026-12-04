---
title: "wifi_control.py"
aliases:
  - "wifi_control.py"
  - "wifi_control"
type: "code-file"
project-folder: "system"
path: "system/wifi_control.py"
source: "C:\\Users\\samir\\OneDrive\\Desktop\\BBT\\Voice-Controlled PC Assistant\\system\\wifi_control.py"
lines: 69
functions:
  - "wifi_state"
  - "wifi_on"
  - "wifi_off"
windows-api: []
libraries: []
tested-by:
  - "[[tests/test_system]]"
  - "[[tests/test_pc_control]]"
concepts:
  - "[[06 - Concepts/subprocess]]"
  - "[[06 - Concepts/Windows PowerShell]]"
  - "[[06 - Concepts/Wi-Fi and Bluetooth radios]]"
  - "[[06 - Concepts/tempfile]]"
  - "[[06 - Concepts/os module and paths]]"
  - "[[06 - Concepts/try except finally]]"
  - "[[06 - Concepts/Standalone file and demo guard]]"
tags:
  - "voice-pc-assistant"
  - "code"
  - "folder/system"
---
# wifi_control.py

> Turns Wi-Fi on or off, or checks it.

Part of [[03 - Folder overviews/Folder - system|the system folder]] · Project path `system/wifi_control.py` · Python 3.11 · 69 lines · **standalone file**: it imports no other project file.

## What it does
Turns Wi-Fi on or off, or checks it.

## Functions
| Function | Signature | Meaning |
|---|---|---|
| `wifi_state` | `wifi_state()` | 'On', 'Off', or None if there is no Wi-Fi adapter. |
| `wifi_on` | `wifi_on()` | wifi_on() |
| `wifi_off` | `wifi_off()` | careful: this also cuts your internet. |

## How it works
Uses the Windows Runtime class Windows.Devices.Radios.Radio through a temporary PowerShell script: it requests access, finds the radio of kind WiFi, reads its state or calls SetStateAsync, and prints the resulting state.

<!-- concepts:start -->
## Concepts explained

> [!info] What this section is
> It explains, in plain language, every tool, library and Windows idea this file relies on. For each one you get **what it is**, then **exactly how this file uses it**, with the real lines of code. Longer versions with examples and common mistakes are in the concept notes (folder `06 - Concepts`).

**In this file:** [[06 - Concepts/subprocess|subprocess]] · [[06 - Concepts/Windows PowerShell|Windows PowerShell]] · [[06 - Concepts/Wi-Fi and Bluetooth radios|Radios: Wi-Fi and Bluetooth (Windows Runtime)]] · [[06 - Concepts/tempfile|tempfile (temporary folders)]] · [[06 - Concepts/os module and paths|os and os.path (files and folders)]] · [[06 - Concepts/try except finally|try / except / finally]] · [[06 - Concepts/Standalone file and demo guard|The standalone file and its demo guard]]

### 1. subprocess

**What it is.** `subprocess` is the Python module for starting another program from your own program. Python launches the other program as a separate *process*, can wait for it to finish, and can collect what it printed (its *standard output*), what it complained about (its *standard error*) and a number saying how it ended (its *exit code*). It is how a Python file can use tools that Python itself does not have, such as Windows PowerShell or `shutdown.exe`.

**How this file uses it.** `_radio(kind, action)` runs a temporary PowerShell script with `subprocess.run(["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", ps1, kind, action], capture_output=True, text=True, timeout=60)`. `kind` is `WiFi`, `action` is `get`, `on` or `off`. The last line printed is the answer (`On`, `Off` or `NONE`). A PowerShell that takes longer than 60 s raises `subprocess.TimeoutExpired`.

**The call on line 45, explained** (`subprocess.run`):

| Part of the command | Meaning |
|---|---|
| `powershell` | the program to start: Windows PowerShell. |
| `-NoProfile` | do not load the user's PowerShell start-up script (faster, same on every PC). |
| `-ExecutionPolicy` | sets the script-execution policy for this one run... |
| `Bypass` | ...to `Bypass`, so the temporary script is allowed to run (no setting on the PC is changed). |
| `-File` | the next argument is a script file to run. |
| `capture_output=True` | collect what the program prints (stdout) and its errors (stderr) in memory so Python can read them. |
| `text=True` | decode the output to text automatically. |
| `timeout=60` | stop waiting after this many seconds and raise `subprocess.TimeoutExpired`. |

*Full explanation with example and common mistakes: [[06 - Concepts/subprocess|subprocess]].*

### 2. Windows PowerShell

**What it is.** Windows PowerShell is the command-line program (`powershell.exe`) that ships with Windows. Python cannot reach some Windows features directly - the list of Start menu apps, screen brightness, Wi-Fi and Bluetooth switches, the built-in text reader (OCR) - but PowerShell can, because it can call the Windows Management and Windows Runtime interfaces. So these files start PowerShell with `subprocess`, give it a small command or script, and read back the text it prints.

**How this file uses it.** `RADIO_SCRIPT` (written to a temporary `radio.ps1`) takes two arguments, `$Kind` and `$Action`. It requests access, reads all radios, picks the one whose `Kind` is `WiFi`, switches it with `SetStateAsync` for `on` / `off`, and prints the resulting `State` (or `NONE`).

**In the code:**

```python
# line 23
[void][Windows.Devices.Radios.Radio,Windows.System.Devices,ContentType=WindowsRuntime]

# line 24
$listType = [System.Collections.Generic.IReadOnlyList[Windows.Devices.Radios.Radio]]

# line 25
function Get-TheRadio { (Await ([Windows.Devices.Radios.Radio]::GetRadiosAsync()) $listType) | Where-Object { $_.Kind.ToString() -eq $Kind } | Select-Object -First 1 }
```

*Full explanation with example and common mistakes: [[06 - Concepts/Windows PowerShell|Windows PowerShell]].*

### 3. Radios: Wi-Fi and Bluetooth (Windows Runtime)

**What it is.** Windows treats Wi-Fi and Bluetooth as *radios*. The Windows Runtime class `Windows.Devices.Radios.Radio` can list them (`GetRadiosAsync`), tell their `Kind` (`WiFi`, `Bluetooth` ...) and `State` (`On`, `Off`), and switch them (`SetStateAsync`). PowerShell 5.1 can use that class, so the project runs a small PowerShell script and reads the state it prints.

**How this file uses it.** `wifi_state()`, `wifi_on()` and `wifi_off()` all call `_radio('WiFi', action)`. The answer `NONE` (no such adapter) becomes `None` for the state; turning Wi-Fi off also cuts your internet connection.

**In the code:**

```python
# line 23
[void][Windows.Devices.Radios.Radio,Windows.System.Devices,ContentType=WindowsRuntime]

# line 24
$listType = [System.Collections.Generic.IReadOnlyList[Windows.Devices.Radios.Radio]]

# line 25
function Get-TheRadio { (Await ([Windows.Devices.Radios.Radio]::GetRadiosAsync()) $listType) | Where-Object { $_.Kind.ToString() -eq $Kind } | Select-Object -First 1 }

# line 26
[void](Await ([Windows.Devices.Radios.Radio]::RequestAccessAsync()) ([Windows.Devices.Radios.RadioAccessStatus]))
```

*Full explanation with example and common mistakes: [[06 - Concepts/Wi-Fi and Bluetooth radios|Wi-Fi and Bluetooth radios]].*

### 4. tempfile (temporary folders)

**What it is.** `tempfile.mkdtemp()` creates a brand-new, uniquely named empty folder in Windows' temporary area and returns its path. The project uses it when a helper needs a place for short-lived files - the screenshot that OCR reads, or the PowerShell script file - and then deletes those files and the folder again in a `finally` block.

**How this file uses it.** `mkdtemp()` makes a folder for the temporary `radio.ps1` script; `finally` removes the file and the folder again.

**In the code:**

```python
# line 40
    folder = tempfile.mkdtemp()

# line 50
        os.rmdir(folder)
```

*Full explanation with example and common mistakes: [[06 - Concepts/tempfile|tempfile]].*

### 5. os and os.path (files and folders)

**What it is.** The `os` module talks to the operating system about files, folders and processes. `os.path` builds and checks file paths. The project uses it to create folders, walk through a folder tree, open a file with its default program, test whether a path exists, expand `~` to your user folder, and remove temporary files.

**How this file uses it.** Functions used in this file: `os.path.join`, `os.remove`, `os.rmdir`.

| Function | What it does |
|---|---|
| `os.path.join` | Joins path parts with the correct separator. |
| `os.remove` | Deletes a file permanently (used only for the project's own temporary files). |
| `os.rmdir` | Deletes an empty folder. |

**In the code:**

```python
# line 41
    ps1 = os.path.join(folder, "radio.ps1")

# line 49
        os.remove(ps1)

# line 50
        os.rmdir(folder)
```

*Full explanation with example and common mistakes: [[06 - Concepts/os module and paths|os module and paths]].*

### 6. try / except / finally

**What it is.** `try` runs code that might fail. `except` catches a failure, and `finally` is a block that runs **no matter what** - whether the code succeeded, failed or returned early. This project relies on `finally` for one important promise: *whatever you pressed, you let go*. A key, a mouse button, a clipboard, a temporary file or a browser connection is always released, even if an error happens in the middle.

**How this file uses it.** The `try ... finally` blocks below make sure something is always put back or cleaned up - a pressed key or button, a clipboard, a temporary file, a debugging session - even when an error happens in the middle.

```python
# line 44
    try:
        run = subprocess.run(
            ["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", ps1, kind, action],
            capture_output=True, text=True, timeout=60)
    finally:
        os.remove(ps1)
        os.rmdir(folder)
```

*Full explanation with example and common mistakes: [[06 - Concepts/try except finally|try except finally]].*

### 7. The standalone file and its demo guard

**What it is.** Every project file ends with `if __name__ == "__main__":` followed by a small demo. Python sets the special name `__name__` to `"__main__"` only when the file is **run directly** (`python click.py`). When another program loads the file, `__name__` is the module's name and the block is skipped. So one file can be both a **library** (other code calls its functions) and a **runnable demo**.

**How this file uses it.** The file ends with a demo that runs only when you start the file directly. Because the file imports no other project file, it works alone.

```python
# line 68
if __name__ == "__main__":
    print("Wi-Fi:", wifi_state())
```

*Full explanation with example and common mistakes: [[06 - Concepts/Standalone file and demo guard|Standalone file and demo guard]].*

<!-- concepts:end -->

## Windows API and libraries used
- **Programs it runs:** Windows PowerShell
- No network call is made by the code in this file.

## Errors it handles
A PowerShell that gives no answer returns None; a timeout raises the subprocess error.

## How to call it
```python
print(pc.system.wifi_state())   # 'On'
```

Names in [[04 - pc_control/pc_control|pc_control.py]]:

| Direct call | Guarded call with logging | Function in this file |
|---|---|---|
| `pc.system.wifi_state(...)` | `pc.run("system.wifi_state", ...)` | `wifi_state()` |
| `pc.system.wifi_on(...)` | `pc.run("system.wifi_on", ...)` | `wifi_on()` |
| `pc.system.wifi_off(...)` | `pc.run("system.wifi_off", ...)` | `wifi_off()` |

## Run this file alone
```powershell
cd system
python wifi_control.py
```
Running this file only prints the Wi-Fi state; it does not switch anything.

## Core code
```python
def wifi_state():
    state = _radio("WiFi", "get")
    return None if state == "NONE" else state

def wifi_on():
    return _radio("WiFi", "on")

def wifi_off():
    return _radio("WiFi", "off")
```

> [!example]- Full code of wifi_control.py (69 lines)
> ```python
> """wifi_control.py - turn Wi-Fi on or off, or check it.
>
> Standalone file. Run it with:  python wifi_control.py   (it only prints the state)
> Needs only Windows PowerShell. Returns 'On', 'Off', or None if there is no Wi-Fi adapter.
> wifi_state()   wifi_on()   wifi_off()
> CAREFUL: turning Wi-Fi off also cuts your internet.
> """
> import os
> import subprocess
> import tempfile
>
> RADIO_SCRIPT = r"""
> param([string]$Kind, [string]$Action)
> Add-Type -AssemblyName System.Runtime.WindowsRuntime
> $asTask = ([System.WindowsRuntimeSystemExtensions].GetMethods() | Where-Object {
>     $_.Name -eq 'AsTask' -and $_.GetParameters().Count -eq 1 -and
>     $_.GetParameters()[0].ParameterType.Name -eq 'IAsyncOperation`1' })[0]
> function Await($op, $type) {
>     $task = $asTask.MakeGenericMethod($type).Invoke($null, @($op))
>     $task.Wait(-1) | Out-Null
>     $task.Result
> }
> [void][Windows.Devices.Radios.Radio,Windows.System.Devices,ContentType=WindowsRuntime]
> $listType = [System.Collections.Generic.IReadOnlyList[Windows.Devices.Radios.Radio]]
> function Get-TheRadio { (Await ([Windows.Devices.Radios.Radio]::GetRadiosAsync()) $listType) | Where-Object { $_.Kind.ToString() -eq $Kind } | Select-Object -First 1 }
> [void](Await ([Windows.Devices.Radios.Radio]::RequestAccessAsync()) ([Windows.Devices.Radios.RadioAccessStatus]))
> $radio = Get-TheRadio
> if (-not $radio) { Write-Output 'NONE'; exit 0 }
> if ($Action -eq 'on' -or $Action -eq 'off') {
>     $state = if ($Action -eq 'on') { [Windows.Devices.Radios.RadioState]::On } else { [Windows.Devices.Radios.RadioState]::Off }
>     [void](Await ($radio.SetStateAsync($state)) ([Windows.Devices.Radios.RadioAccessStatus]))
>     Start-Sleep -Milliseconds 500
>     $radio = Get-TheRadio
> }
> Write-Output $radio.State.ToString()
> """
>
>
> def _radio(kind, action):
>     folder = tempfile.mkdtemp()
>     ps1 = os.path.join(folder, "radio.ps1")
>     with open(ps1, "w", encoding="utf-8-sig") as f:
>         f.write(RADIO_SCRIPT)
>     try:
>         run = subprocess.run(
>             ["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", ps1, kind, action],
>             capture_output=True, text=True, timeout=60)
>     finally:
>         os.remove(ps1)
>         os.rmdir(folder)
>     out = run.stdout.strip().splitlines()
>     return out[-1] if out else None
>
>
> def wifi_state():
>     state = _radio("WiFi", "get")
>     return None if state == "NONE" else state
>
>
> def wifi_on():
>     return _radio("WiFi", "on")
>
>
> def wifi_off():
>     return _radio("WiFi", "off")
>
>
> if __name__ == "__main__":
>     print("Wi-Fi:", wifi_state())
> ```

## Tests
Checked by [[tests/test_system|test_system.py]], [[tests/test_pc_control|test_pc_control.py]]. See [[02 - Overview/Tests overview]].

## Related
- Same folder: [[system/get_volume]], [[system/set_volume]], [[system/mute_volume]], [[system/brightness_control]], [[system/lock_pc]], [[system/sleep_pc]], [[system/shutdown_pc]], [[system/restart_pc]], [[system/bluetooth_control]], [[system/battery_status]], [[system/screenshot_save]]
- Folder overview: [[03 - Folder overviews/Folder - system]] · Home: [[00 - MAIN INFO]]
