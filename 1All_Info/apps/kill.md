---
title: "kill.py"
aliases:
  - "kill.py"
  - "kill"
type: "code-file"
project-folder: "apps"
path: "apps/kill.py"
source: "C:\\Users\\samir\\OneDrive\\Desktop\\BBT\\Voice-Controlled PC Assistant\\apps\\kill.py"
lines: 43
functions:
  - "kill"
windows-api: []
libraries:
  - "psutil"
tested-by:
  - "[[tests/test_apps]]"
  - "[[tests/test_pc_control]]"
concepts:
  - "[[06 - Concepts/psutil]]"
  - "[[06 - Concepts/os module and paths]]"
  - "[[06 - Concepts/Input validation]]"
  - "[[06 - Concepts/Standalone file and demo guard]]"
tags:
  - "voice-pc-assistant"
  - "code"
  - "folder/apps"
---
# kill.py

> Force-closes a program by its process name.

Part of [[03 - Folder overviews/Folder - apps|the apps folder]] · Project path `apps/kill.py` · Python 3.11 · 43 lines · **standalone file**: it imports no other project file.

## What it does
Force-closes a program by its process name.

## Functions
| Function | Signature | Meaning |
|---|---|---|
| `kill` | `kill(name, wait=3)` | the number of processes really ended. |

## How it works
The name must match a program name exactly ('notepad' becomes 'notepad.exe'; a part of a name matches nothing). Matching processes get terminate(); after `wait` seconds any survivor gets kill(). The result counts only processes that are really gone. A protected list of Windows core processes (System, smss, csrss, wininit, winlogon, services, lsass, svchost, explorer, dwm, fontdrvhost) is refused, and the assistant never kills its own process. Unsaved work in the target is lost; for a polite close use window/close_window.py.

<!-- concepts:start -->
## Concepts explained

> [!info] What this section is
> It explains, in plain language, every tool, library and Windows idea this file relies on. For each one you get **what it is**, then **exactly how this file uses it**, with the real lines of code. Longer versions with examples and common mistakes are in the concept notes (folder `06 - Concepts`).

**In this file:** [[06 - Concepts/psutil|psutil (processes and battery)]] · [[06 - Concepts/os module and paths|os and os.path (files and folders)]] · [[06 - Concepts/Input validation|Input validation]] · [[06 - Concepts/Standalone file and demo guard|The standalone file and its demo guard]]

### 1. psutil (processes and battery)

**What it is.** `psutil` reads information about running processes and the hardware. This project uses it to list processes by name (`process_iter`), end them (`terminate`, `kill`, `wait_procs`) and read the battery (`sensors_battery`). It gives the same answers on every system, so the code does not need Windows-specific calls for these jobs.

**How this file uses it.** `psutil.process_iter(["name"])` finds the processes with the exact name; `terminate()` asks them to stop, `psutil.wait_procs(..., timeout=wait)` waits, `kill()` ends the survivors, and the result counts only processes that are really gone. A list of protected Windows processes is refused, and the assistant never ends its own process (`os.getpid()`).

**In the code:**

```python
# line 25
    victims = [p for p in psutil.process_iter(["name"])
               if (p.info["name"] or "").lower() == wanted and p.pid != os.getpid()]

# line 30
        except psutil.Error:

# line 32
    gone, alive = psutil.wait_procs(victims, timeout=wait)

# line 36
        except psutil.Error:
```

*Full explanation with example and common mistakes: [[06 - Concepts/psutil|psutil]].*

### 2. os and os.path (files and folders)

**What it is.** The `os` module talks to the operating system about files, folders and processes. `os.path` builds and checks file paths. The project uses it to create folders, walk through a folder tree, open a file with its default program, test whether a path exists, expand `~` to your user folder, and remove temporary files.

**How this file uses it.** Functions used in this file: `os.getpid`.

| Function | What it does |
|---|---|
| `os.getpid` | The id of the current process. |

**In the code:**

```python
# line 25
    victims = [p for p in psutil.process_iter(["name"])
               if (p.info["name"] or "").lower() == wanted and p.pid != os.getpid()]
```

*Full explanation with example and common mistakes: [[06 - Concepts/os module and paths|os module and paths]].*

### 3. Input validation

**What it is.** *Check first, act second.* Before a function presses a key, moves the cursor, deletes a file or starts a program, it checks that every argument makes sense. A wrong command then stops with a clear error message instead of doing something half-way or something unwanted. The checks use `isinstance(...)` and `raise TypeError(...)` / `raise ValueError(...)`.

**How this file uses it.** Before anything is done, the file checks its arguments and raises a clear error for a wrong one. The errors it can raise by itself are listed below.

- line 19: `ValueError` - process name is empty
- line 24: `PermissionError` - ... is a protected Windows process

*Full explanation with example and common mistakes: [[06 - Concepts/Input validation|Input validation]].*

### 4. The standalone file and its demo guard

**What it is.** Every project file ends with `if __name__ == "__main__":` followed by a small demo. Python sets the special name `__name__` to `"__main__"` only when the file is **run directly** (`python click.py`). When another program loads the file, `__name__` is the module's name and the block is skipped. So one file can be both a **library** (other code calls its functions) and a **runnable demo**.

**How this file uses it.** The file ends with a demo that runs only when you start the file directly. Because the file imports no other project file, it works alone.

```python
# line 42
if __name__ == "__main__":
    print("example: kill('notepad')")
```

*Full explanation with example and common mistakes: [[06 - Concepts/Standalone file and demo guard|Standalone file and demo guard]].*

<!-- concepts:end -->

## Windows API and libraries used
- **Third-party libraries:** `psutil`
- **Programs it runs:** explorer.exe
- No network call is made by the code in this file.

## Errors it handles
Empty or non-text name raises ValueError; a protected process raises PermissionError; access denied is reported as 0 ended. In pc.run() it asks for confirmation.

## How to call it
```python
pc.run('apps.kill', 'notepad')   # asks 'yes/no' first
```

Names in [[04 - pc_control/pc_control|pc_control.py]]:

| Direct call | Guarded call with logging | Function in this file |
|---|---|---|
| `pc.apps.kill(...)` | `pc.run("apps.kill", ...)` | `kill()` |

> [!warning] `kill` is a **dangerous** action: through `pc.run()` it asks for a clear *yes* before it runs, and with nobody to answer it is refused.

## Run this file alone
```powershell
cd apps
python kill.py
```
Running this file only prints an example.

## Core code
```python
def kill(name, wait=3):
    if not isinstance(name, str) or not name.strip():
        raise ValueError("process name is empty")
    wanted = name.strip().lower()
    if not wanted.endswith(".exe"):
        wanted += ".exe"
    if wanted in PROTECTED or wanted[:-4] in PROTECTED:
        raise PermissionError("%s is a protected Windows process" % wanted)
    victims = [p for p in psutil.process_iter(["name"])
               if (p.info["name"] or "").lower() == wanted and p.pid != os.getpid()]
    for p in victims:
        try:
            p.terminate()
        except psutil.Error:
            pass
    gone, alive = psutil.wait_procs(victims, timeout=wait)
    for p in alive:
        try:
            p.kill()
        except psutil.Error:
            pass
    gone_later, still_alive = psutil.wait_procs(alive, timeout=wait)
    return len(gone) + len(gone_later)
```

> [!example]- Full code of kill.py (43 lines)
> ```python
> """kill.py - force-close a program by its process name.
>
> Standalone file. Run it with:  python kill.py
> Needs psutil (already installed: pip install psutil).
> kill("notepad")  or  kill("notepad.exe")  -> number of processes ended
> The name must match the program name exactly (not just part of it). UNSAVED WORK IS LOST.
> For a polite close that lets the app ask "Save changes?", use window/close_window.py.
> """
> import os
>
> import psutil
>
> PROTECTED = {"system", "smss.exe", "csrss.exe", "wininit.exe", "winlogon.exe", "services.exe",
>              "lsass.exe", "svchost.exe", "explorer.exe", "dwm.exe", "fontdrvhost.exe"}
>
>
> def kill(name, wait=3):
>     if not isinstance(name, str) or not name.strip():
>         raise ValueError("process name is empty")
>     wanted = name.strip().lower()
>     if not wanted.endswith(".exe"):
>         wanted += ".exe"
>     if wanted in PROTECTED or wanted[:-4] in PROTECTED:
>         raise PermissionError("%s is a protected Windows process" % wanted)
>     victims = [p for p in psutil.process_iter(["name"])
>                if (p.info["name"] or "").lower() == wanted and p.pid != os.getpid()]
>     for p in victims:
>         try:
>             p.terminate()
>         except psutil.Error:
>             pass
>     gone, alive = psutil.wait_procs(victims, timeout=wait)
>     for p in alive:
>         try:
>             p.kill()
>         except psutil.Error:
>             pass
>     gone_later, still_alive = psutil.wait_procs(alive, timeout=wait)
>     return len(gone) + len(gone_later)
>
>
> if __name__ == "__main__":
>     print("example: kill('notepad')")
> ```

## Tests
Checked by [[tests/test_apps|test_apps.py]], [[tests/test_pc_control|test_pc_control.py]]. See [[02 - Overview/Tests overview]].

## Related
- [[window/close_window]] - polite close
- [[control/safe_mode]] - asks before this runs through run()
- Same folder: [[apps/scan_apps]], [[apps/find_app]], [[apps/launch]], [[apps/is_running]], [[apps/open_file]], [[apps/open_folder]], [[apps/open_url]]
- Folder overview: [[03 - Folder overviews/Folder - apps]] · Home: [[00 - MAIN INFO]]
