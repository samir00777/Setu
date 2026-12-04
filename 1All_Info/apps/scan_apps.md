---
title: "scan_apps.py"
aliases:
  - "scan_apps.py"
  - "scan_apps"
type: "code-file"
project-folder: "apps"
path: "apps/scan_apps.py"
source: "C:\\Users\\samir\\OneDrive\\Desktop\\BBT\\Voice-Controlled PC Assistant\\apps\\scan_apps.py"
lines: 36
functions:
  - "scan_apps"
windows-api: []
libraries: []
tested-by:
  - "[[tests/test_apps]]"
  - "[[tests/test_pc_control]]"
concepts:
  - "[[06 - Concepts/subprocess]]"
  - "[[06 - Concepts/Windows PowerShell]]"
  - "[[06 - Concepts/Start menu apps (Get-StartApps)]]"
  - "[[06 - Concepts/Standalone file and demo guard]]"
tags:
  - "voice-pc-assistant"
  - "code"
  - "folder/apps"
---
# scan_apps.py

> Builds the list of installed apps (the 'app index').

Part of [[03 - Folder overviews/Folder - apps|the apps folder]] · Project path `apps/scan_apps.py` · Python 3.11 · 36 lines · **standalone file**: it imports no other project file.

## What it does
Builds the list of installed apps (the 'app index').

## Functions
| Function | Signature | Meaning |
|---|---|---|
| `scan_apps` | `scan_apps()` | [{'name': 'Notepad', 'app_id': '...'}, ...] sorted by name. |

## How it works
Runs `Get-StartApps` in PowerShell, reads the name and AppID of every line and removes duplicates by AppID. On this PC about 180 apps are found.

<!-- concepts:start -->
## Concepts explained

> [!info] What this section is
> It explains, in plain language, every tool, library and Windows idea this file relies on. For each one you get **what it is**, then **exactly how this file uses it**, with the real lines of code. Longer versions with examples and common mistakes are in the concept notes (folder `06 - Concepts`).

**In this file:** [[06 - Concepts/subprocess|subprocess]] · [[06 - Concepts/Windows PowerShell|Windows PowerShell]] · [[06 - Concepts/Start menu apps (Get-StartApps)|The Start menu app list (Get-StartApps and AppID)]] · [[06 - Concepts/Standalone file and demo guard|The standalone file and its demo guard]]

### 1. subprocess

**What it is.** `subprocess` is the Python module for starting another program from your own program. Python launches the other program as a separate *process*, can wait for it to finish, and can collect what it printed (its *standard output*), what it complained about (its *standard error*) and a number saying how it ended (its *exit code*). It is how a Python file can use tools that Python itself does not have, such as Windows PowerShell or `shutdown.exe`.

**How this file uses it.** This is the heart of the file. Python cannot read the list of Start menu apps by itself, but Windows PowerShell can (`Get-StartApps`). So `scan_apps()` starts PowerShell as a **separate process** with `subprocess.run`, waits for it, and collects what it prints.

**Step by step**

1. `subprocess.run(["powershell", "-NoProfile", "-Command", START_APPS_COMMAND], capture_output=True, timeout=60)` starts `powershell.exe`. The command is a *list*: program, two flags, and the text to run. `START_APPS_COMMAND` is `[Console]::OutputEncoding=[Text.Encoding]::UTF8; Get-StartApps | ForEach-Object { $_.Name + [char]9 + $_.AppID }` - it makes PowerShell print UTF-8, lists the Start menu apps, and for each one prints `Name`, a TAB character (`[char]9`), then the `AppID`.
2. `capture_output=True` keeps everything PowerShell prints in memory (`run.stdout`) instead of showing it on the console. `timeout=60` means: if PowerShell is not finished after 60 seconds, stop waiting.
3. There is no `text=True`, so `run.stdout` is **bytes**. The code decodes it itself: `run.stdout.decode("utf-8", "replace")` (a damaged byte becomes a placeholder instead of an error) and walks through `.splitlines()`.
4. For each line that contains a TAB, `row.split("\t", 1)` cuts it into the name and the AppID. A dictionary keyed by AppID (`apps.setdefault(...)`) removes duplicates, and the result is sorted by name, ignoring capital letters.
5. If PowerShell cannot be started or takes too long, the `except (OSError, subprocess.SubprocessError)` block raises `RuntimeError('could not read the list of installed apps: ...')`, so the caller gets one clear error.

**Why subprocess and not something else?** The list is only available through PowerShell, and `subprocess` is the standard, safe way to run a program and read its output. The command is a list, never one long string, and `shell=True` is not used.

**The call on line 20, explained** (`subprocess.run`):

| Part of the command | Meaning |
|---|---|
| `powershell` | the program to start: Windows PowerShell. |
| `-NoProfile` | do not load the user's PowerShell start-up script (faster, same on every PC). |
| `-Command` | the next argument is a PowerShell command to run. |
| `capture_output=True` | collect what the program prints (stdout) and its errors (stderr) in memory so Python can read them. |
| `timeout=60` | stop waiting after this many seconds and raise `subprocess.TimeoutExpired`. |

*Full explanation with example and common mistakes: [[06 - Concepts/subprocess|subprocess]].*

### 2. Windows PowerShell

**What it is.** Windows PowerShell is the command-line program (`powershell.exe`) that ships with Windows. Python cannot reach some Windows features directly - the list of Start menu apps, screen brightness, Wi-Fi and Bluetooth switches, the built-in text reader (OCR) - but PowerShell can, because it can call the Windows Management and Windows Runtime interfaces. So these files start PowerShell with `subprocess`, give it a small command or script, and read back the text it prints.

**How this file uses it.** The command text given to PowerShell is `[Console]::OutputEncoding=[Text.Encoding]::UTF8; Get-StartApps | ForEach-Object { $_.Name + [char]9 + $_.AppID }`. Reading it left to right: set the output encoding to UTF-8; run `Get-StartApps` (the list of Start menu apps); pipe (`|`) each app into `ForEach-Object`, which builds one line: the app's `Name`, a TAB (`[char]9`) and its `AppID`. `-NoProfile` skips the user's start-up script and `-Command` says the next argument is the command.

**In the code:**

```python
# line 10
START_APPS_COMMAND = (
    "[Console]::OutputEncoding=[Text.Encoding]::UTF8; "
    "Get-StartApps | ForEach-Object { $_.Name + [char]9 + $_.AppID }"
)

# line 20
        run = subprocess.run(["powershell", "-NoProfile", "-Command", START_APPS_COMMAND],
                             capture_output=True, timeout=60)
```

*Full explanation with example and common mistakes: [[06 - Concepts/Windows PowerShell|Windows PowerShell]].*

### 3. The Start menu app list (Get-StartApps and AppID)

**What it is.** Windows keeps a list of the apps in the Start menu. The PowerShell command `Get-StartApps` prints it: each entry has a **Name** (what you see) and an **AppID** (how Windows identifies it). For a classic program the AppID looks like a path or a GUID; for a Microsoft Store app it looks like `Microsoft.WindowsCalculator_8wekyb3d8bbwe!App`. Any entry can be started with `explorer.exe shell:AppsFolder\<AppID>`, which works for both kinds. This list is the assistant's "app index".

**How this file uses it.** `Get-StartApps` is the whole source of the data. On this PC it returns about 180 entries. The code keeps each entry as `{'name': ..., 'app_id': ...}`; the AppID is what `launch` later hands to `explorer.exe shell:AppsFolder\<AppID>`.

**In the code:**

```python
# line 10
START_APPS_COMMAND = (
    "[Console]::OutputEncoding=[Text.Encoding]::UTF8; "
    "Get-StartApps | ForEach-Object { $_.Name + [char]9 + $_.AppID }"
)
```

*Full explanation with example and common mistakes: [[06 - Concepts/Start menu apps (Get-StartApps)|Start menu apps (Get-StartApps)]].*

### 4. The standalone file and its demo guard

**What it is.** Every project file ends with `if __name__ == "__main__":` followed by a small demo. Python sets the special name `__name__` to `"__main__"` only when the file is **run directly** (`python click.py`). When another program loads the file, `__name__` is the module's name and the block is skipped. So one file can be both a **library** (other code calls its functions) and a **runnable demo**.

**How this file uses it.** The file ends with a demo that runs only when you start the file directly. Because the file imports no other project file, it works alone.

```python
# line 32
if __name__ == "__main__":
    found = scan_apps()
    print(len(found), "apps found. First 15:")
    for a in found[0:]:
        print(" ", a)
```

*Full explanation with example and common mistakes: [[06 - Concepts/Standalone file and demo guard|Standalone file and demo guard]].*

<!-- concepts:end -->

## Windows API and libraries used
- **Programs it runs:** Windows PowerShell
- No network call is made by the code in this file.

## Errors it handles
PowerShell missing or timing out raises RuntimeError('could not read the list of installed apps').

## How to call it
```python
print(len(pc.apps.scan_apps()), 'apps')
```

Names in [[04 - pc_control/pc_control|pc_control.py]]:

| Direct call | Guarded call with logging | Function in this file |
|---|---|---|
| `pc.apps.scan_apps(...)` | `pc.run("apps.scan_apps", ...)` | `scan_apps()` |

## Run this file alone
```powershell
cd apps
python scan_apps.py
```
Most demos wait 3 seconds first, so you can click into a text box; the demo then uses the real mouse, keyboard or screen.

## Core code
```python
def scan_apps():
    try:
        run = subprocess.run(["powershell", "-NoProfile", "-Command", START_APPS_COMMAND],
                             capture_output=True, timeout=60)
    except (OSError, subprocess.SubprocessError) as error:
        raise RuntimeError("could not read the list of installed apps: %s" % error) from None
    apps = {}
    for row in run.stdout.decode("utf-8", "replace").splitlines():
        if "\t" in row:
            name, app_id = row.split("\t", 1)
            apps.setdefault(app_id.strip(), {"name": name.strip(), "app_id": app_id.strip()})
    return sorted(apps.values(), key=lambda a: a["name"].lower())
```

> [!example]- Full code of scan_apps.py (36 lines)
> ```python
> """scan_apps.py - build the list of installed apps (the "app index").
>
> Standalone file. Run it with:  python scan_apps.py
> Reads the Windows Start menu list, so it includes normal programs AND Microsoft Store apps.
> Needs nothing except Python and Windows PowerShell.
> Each app: {'name': 'Notepad', 'app_id': '...'}
> """
> import subprocess
>
> START_APPS_COMMAND = (
>     "[Console]::OutputEncoding=[Text.Encoding]::UTF8; "
>     "Get-StartApps | ForEach-Object { $_.Name + [char]9 + $_.AppID }"
> )
>
>
> def scan_apps():
>     """List every app in the Start menu (classic programs and Microsoft Store apps).
>     Returns [{'name': 'Notepad', 'app_id': '...'}, ...] sorted by name."""
>     try:
>         run = subprocess.run(["powershell", "-NoProfile", "-Command", START_APPS_COMMAND],
>                              capture_output=True, timeout=60)
>     except (OSError, subprocess.SubprocessError) as error:
>         raise RuntimeError("could not read the list of installed apps: %s" % error) from None
>     apps = {}
>     for row in run.stdout.decode("utf-8", "replace").splitlines():
>         if "\t" in row:
>             name, app_id = row.split("\t", 1)
>             apps.setdefault(app_id.strip(), {"name": name.strip(), "app_id": app_id.strip()})
>     return sorted(apps.values(), key=lambda a: a["name"].lower())
>
>
> if __name__ == "__main__":
>     found = scan_apps()
>     print(len(found), "apps found. First 15:")
>     for a in found[0:]:
>         print(" ", a)
> ```

## Tests
Checked by [[tests/test_apps|test_apps.py]], [[tests/test_pc_control|test_pc_control.py]]. See [[02 - Overview/Tests overview]].

## Related
- [[apps/find_app]] - searches this list
- Same folder: [[apps/find_app]], [[apps/launch]], [[apps/is_running]], [[apps/kill]], [[apps/open_file]], [[apps/open_folder]], [[apps/open_url]]
- Folder overview: [[03 - Folder overviews/Folder - apps]] · Home: [[00 - MAIN INFO]]
