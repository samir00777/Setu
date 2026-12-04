---
title: "launch.py"
aliases:
  - "launch.py"
  - "launch"
type: "code-file"
project-folder: "apps"
path: "apps/launch.py"
source: "C:\\Users\\samir\\OneDrive\\Desktop\\BBT\\Voice-Controlled PC Assistant\\apps\\launch.py"
lines: 80
functions:
  - "scan_apps"
  - "normalize"
  - "find_app"
  - "launch"
windows-api: []
libraries: []
tested-by:
  - "[[tests/test_apps]]"
  - "[[tests/test_open_app]]"
  - "[[tests/test_pc_control]]"
concepts:
  - "[[06 - Concepts/subprocess]]"
  - "[[06 - Concepts/Windows PowerShell]]"
  - "[[06 - Concepts/Start menu apps (Get-StartApps)]]"
  - "[[06 - Concepts/difflib]]"
  - "[[06 - Concepts/os module and paths]]"
  - "[[06 - Concepts/Input validation]]"
  - "[[06 - Concepts/Standalone file and demo guard]]"
tags:
  - "voice-pc-assistant"
  - "code"
  - "folder/apps"
---
# launch.py

> Starts an app by name, or opens a program path.

Part of [[03 - Folder overviews/Folder - apps|the apps folder]] · Project path `apps/launch.py` · Python 3.11 · 80 lines · **standalone file**: it imports no other project file.

## What it does
Starts an app by name, or opens a program path.

## Functions
| Function | Signature | Meaning |
|---|---|---|
| `launch` | `launch(name)` | the app found, or None if it is not installed. |

## How it works
If `name` is an existing file path it is started with os.startfile. Otherwise find_app resolves the name and Windows starts it with `explorer.exe shell:AppsFolder\<AppID>`, which works for classic programs and Store apps alike. It does not look at running windows; pc.open_app adds that.

<!-- concepts:start -->
## Concepts explained

> [!info] What this section is
> It explains, in plain language, every tool, library and Windows idea this file relies on. For each one you get **what it is**, then **exactly how this file uses it**, with the real lines of code. Longer versions with examples and common mistakes are in the concept notes (folder `06 - Concepts`).

**In this file:** [[06 - Concepts/subprocess|subprocess]] · [[06 - Concepts/Windows PowerShell|Windows PowerShell]] · [[06 - Concepts/Start menu apps (Get-StartApps)|The Start menu app list (Get-StartApps and AppID)]] · [[06 - Concepts/difflib|difflib (similar-text matching)]] · [[06 - Concepts/os module and paths|os and os.path (files and folders)]] · [[06 - Concepts/Input validation|Input validation]] · [[06 - Concepts/Standalone file and demo guard|The standalone file and its demo guard]]

### 1. subprocess

**What it is.** `subprocess` is the Python module for starting another program from your own program. Python launches the other program as a separate *process*, can wait for it to finish, and can collect what it printed (its *standard output*), what it complained about (its *standard error*) and a number saying how it ended (its *exit code*). It is how a Python file can use tools that Python itself does not have, such as Windows PowerShell or `shutdown.exe`.

**How this file uses it.** Uses `subprocess` twice. First, a copy of `scan_apps()` runs PowerShell (`subprocess.run`, `capture_output=True`, `timeout=60`) to read the installed apps. Then, to start the app, `subprocess.Popen(["explorer.exe", "shell:AppsFolder\\" + app_id])` asks Windows Explorer to open it. `Popen` is used here because the app must keep running on its own - the function must **not wait** for it to close.

**The call on line 24, explained** (`subprocess.run`):

| Part of the command | Meaning |
|---|---|
| `powershell` | the program to start: Windows PowerShell. |
| `-NoProfile` | do not load the user's PowerShell start-up script (faster, same on every PC). |
| `-Command` | the next argument is a PowerShell command to run. |
| `capture_output=True` | collect what the program prints (stdout) and its errors (stderr) in memory so Python can read them. |
| `timeout=60` | stop waiting after this many seconds and raise `subprocess.TimeoutExpired`. |

**The call on line 75, explained** (`subprocess.Popen`):

| Part of the command | Meaning |
|---|---|
| `explorer.exe` | Windows Explorer, which can start an app from its AppID. |
| `subprocess.Popen` | starts the program and does **not** wait for it |

*Full explanation with example and common mistakes: [[06 - Concepts/subprocess|subprocess]].*

### 2. Windows PowerShell

**What it is.** Windows PowerShell is the command-line program (`powershell.exe`) that ships with Windows. Python cannot reach some Windows features directly - the list of Start menu apps, screen brightness, Wi-Fi and Bluetooth switches, the built-in text reader (OCR) - but PowerShell can, because it can call the Windows Management and Windows Runtime interfaces. So these files start PowerShell with `subprocess`, give it a small command or script, and read back the text it prints.

**How this file uses it.** Same `Get-StartApps` command as `scan_apps` to read the installed apps; the app itself is started by `explorer.exe`, not by PowerShell.

**In the code:**

```python
# line 14
START_APPS_COMMAND = (
    "[Console]::OutputEncoding=[Text.Encoding]::UTF8; "
    "Get-StartApps | ForEach-Object { $_.Name + [char]9 + $_.AppID }"
)

# line 24
        run = subprocess.run(["powershell", "-NoProfile", "-Command", START_APPS_COMMAND],
                             capture_output=True, timeout=60)
```

*Full explanation with example and common mistakes: [[06 - Concepts/Windows PowerShell|Windows PowerShell]].*

### 3. The Start menu app list (Get-StartApps and AppID)

**What it is.** Windows keeps a list of the apps in the Start menu. The PowerShell command `Get-StartApps` prints it: each entry has a **Name** (what you see) and an **AppID** (how Windows identifies it). For a classic program the AppID looks like a path or a GUID; for a Microsoft Store app it looks like `Microsoft.WindowsCalculator_8wekyb3d8bbwe!App`. Any entry can be started with `explorer.exe shell:AppsFolder\<AppID>`, which works for both kinds. This list is the assistant's "app index".

**How this file uses it.** The AppID of the app that `find_app` chose is the key to start it: `explorer.exe shell:AppsFolder\<AppID>` works for classic programs and Microsoft Store apps alike.

**In the code:**

```python
# line 14
START_APPS_COMMAND = (
    "[Console]::OutputEncoding=[Text.Encoding]::UTF8; "
    "Get-StartApps | ForEach-Object { $_.Name + [char]9 + $_.AppID }"
)

# line 75
    subprocess.Popen(["explorer.exe", "shell:AppsFolder\\" + app["app_id"]])
```

*Full explanation with example and common mistakes: [[06 - Concepts/Start menu apps (Get-StartApps)|Start menu apps (Get-StartApps)]].*

### 4. difflib (similar-text matching)

**What it is.** `difflib` measures how similar two pieces of text are. `SequenceMatcher(None, a, b).ratio()` returns a number from 0 (nothing in common) to 1 (identical). `find_app` uses it to match `calculater` with `Calculator`, and `pc.run()` uses `get_close_matches` to say *did you mean ...?* when an action name is misspelled.

**How this file uses it.** Contains the same `find_app`, so it uses the same `SequenceMatcher` ratio to resolve a misspelled name such as `calculater`.

**In the code:**

```python
# line 58
            score = difflib.SequenceMatcher(None, wanted, n).ratio()
```

*Full explanation with example and common mistakes: [[06 - Concepts/difflib|difflib]].*

### 5. os and os.path (files and folders)

**What it is.** The `os` module talks to the operating system about files, folders and processes. `os.path` builds and checks file paths. The project uses it to create folders, walk through a folder tree, open a file with its default program, test whether a path exists, expand `~` to your user folder, and remove temporary files.

**How this file uses it.** Functions used in this file: `os.path.abspath`, `os.path.exists`, `os.startfile`.

| Function | What it does |
|---|---|
| `os.path.abspath` | Turns a path into a full absolute path. |
| `os.path.exists` | True if the path exists. |
| `os.startfile` | Opens a file, folder or address with its default program (Windows). |

**In the code:**

```python
# line 69
    if os.path.exists(name):

# line 70
        os.startfile(os.path.abspath(name))

# line 71
        return {"name": name, "app_id": os.path.abspath(name), "score": 1.0}
```

*Full explanation with example and common mistakes: [[06 - Concepts/os module and paths|os module and paths]].*

### 6. Input validation

**What it is.** *Check first, act second.* Before a function presses a key, moves the cursor, deletes a file or starts a program, it checks that every argument makes sense. A wrong command then stops with a clear error message instead of doing something half-way or something unwanted. The checks use `isinstance(...)` and `raise TypeError(...)` / `raise ValueError(...)`.

**How this file uses it.** Before anything is done, the file checks its arguments and raises a clear error for a wrong one. The errors it can raise by itself are listed below.

- line 27: `RuntimeError` - could not read the list of installed apps: ...
- line 44: `TypeError` - app name must be text, got ...
- line 68: `TypeError` - app name must be text, got ...

*Full explanation with example and common mistakes: [[06 - Concepts/Input validation|Input validation]].*

### 7. The standalone file and its demo guard

**What it is.** Every project file ends with `if __name__ == "__main__":` followed by a small demo. Python sets the special name `__name__` to `"__main__"` only when the file is **run directly** (`python click.py`). When another program loads the file, `__name__` is the module's name and the block is skipped. So one file can be both a **library** (other code calls its functions) and a **runnable demo**.

**How this file uses it.** The file ends with a demo that runs only when you start the file directly. Because the file imports no other project file, it works alone.

```python
# line 79
if __name__ == "__main__":
    print(launch("calculator"))
```

*Full explanation with example and common mistakes: [[06 - Concepts/Standalone file and demo guard|Standalone file and demo guard]].*

<!-- concepts:end -->

## Windows API and libraries used
- **Programs it runs:** Windows PowerShell, explorer.exe
- No network call is made by the code in this file.

## Errors it handles
Non-text raises TypeError; an app that is not installed returns None so the caller can use the browser instead.

## How to call it
```python
pc.apps.launch('notepad')
```

Names in [[04 - pc_control/pc_control|pc_control.py]]:

| Direct call | Guarded call with logging | Function in this file |
|---|---|---|
| `pc.apps.launch(...)` | `pc.run("apps.launch", ...)` | `launch()` |

## Run this file alone
```powershell
cd apps
python launch.py
```
Most demos wait 3 seconds first, so you can click into a text box; the demo then uses the real mouse, keyboard or screen.

## Core code
```python
def launch(name):
    if not isinstance(name, str):
        raise TypeError("app name must be text, got %r" % (name,))
    if os.path.exists(name):
        os.startfile(os.path.abspath(name))
        return {"name": name, "app_id": os.path.abspath(name), "score": 1.0}
    app = find_app(name)
    if app is None:
        return None
    subprocess.Popen(["explorer.exe", "shell:AppsFolder\\" + app["app_id"]])
    return app
```

> [!example]- Full code of launch.py (80 lines)
> ```python
> """launch.py - start an app by name (or open a program path).
>
> Standalone file. Run it with:  python launch.py
> launch("notepad")      -> starts it, returns the app that was found
> launch("zzzz")         -> None (not installed - the caller can open the browser instead)
> launch("C:/Tools/x.exe")  -> starts that file
> Works for normal programs and Microsoft Store apps.
> """
> import difflib
> import os
> import subprocess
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
> def normalize(text):
>     return "".join(c for c in text.lower() if c.isalnum())
>
>
> def find_app(name, cutoff=0.7, apps=None):
>     """Find the installed app that best matches `name` (spelling does not have to be exact:
>     'whats app' finds 'WhatsApp'). Returns {'name', 'app_id', 'score'} or None."""
>     if not isinstance(name, str):
>         raise TypeError("app name must be text, got %r" % (name,))
>     if not normalize(name):
>         return None
>     wanted = normalize(name)
>     best, best_score = None, 0.0
>     for app in (apps if apps is not None else scan_apps()):
>         n = normalize(app["name"])
>         if n == wanted:
>             score = 1.0
>         elif len(wanted) >= 3 and len(n) >= 3 and (n.startswith(wanted) or wanted.startswith(n)):
>             score = 0.9
>         elif len(wanted) >= 3 and wanted in n:
>             score = 0.8
>         else:
>             score = difflib.SequenceMatcher(None, wanted, n).ratio()
>         if score > best_score:
>             best, best_score = app, score
>     if best is None or best_score < cutoff:
>         return None
>     return dict(best, score=round(best_score, 2))
>
>
> def launch(name):
>     if not isinstance(name, str):
>         raise TypeError("app name must be text, got %r" % (name,))
>     if os.path.exists(name):
>         os.startfile(os.path.abspath(name))
>         return {"name": name, "app_id": os.path.abspath(name), "score": 1.0}
>     app = find_app(name)
>     if app is None:
>         return None
>     subprocess.Popen(["explorer.exe", "shell:AppsFolder\\" + app["app_id"]])
>     return app
>
>
> if __name__ == "__main__":
>     print(launch("calculator"))
> ```

## Tests
Checked by [[tests/test_apps|test_apps.py]], [[tests/test_open_app|test_open_app.py]], [[tests/test_pc_control|test_pc_control.py]]. See [[02 - Overview/Tests overview]].

## Related
- [[apps/find_app]] - resolves the name
- [[apps/is_running]] - check before launching
- [[window/wait_for_window]] - wait for its window
- Same folder: [[apps/scan_apps]], [[apps/find_app]], [[apps/is_running]], [[apps/kill]], [[apps/open_file]], [[apps/open_folder]], [[apps/open_url]]
- Folder overview: [[03 - Folder overviews/Folder - apps]] · Home: [[00 - MAIN INFO]]
