---
title: "find_app.py"
aliases:
  - "find_app.py"
  - "find_app"
type: "code-file"
project-folder: "apps"
path: "apps/find_app.py"
source: "C:\\Users\\samir\\OneDrive\\Desktop\\BBT\\Voice-Controlled PC Assistant\\apps\\find_app.py"
lines: 65
functions:
  - "scan_apps"
  - "normalize"
  - "find_app"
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
  - "[[06 - Concepts/Input validation]]"
  - "[[06 - Concepts/Standalone file and demo guard]]"
tags:
  - "voice-pc-assistant"
  - "code"
  - "folder/apps"
---
# find_app.py

> Finds an installed app by name, even if the name is spelled a little differently.

Part of [[03 - Folder overviews/Folder - apps|the apps folder]] · Project path `apps/find_app.py` · Python 3.11 · 65 lines · **standalone file**: it imports no other project file.

## What it does
Finds an installed app by name, even if the name is spelled a little differently.

## Functions
| Function | Signature | Meaning |
|---|---|---|
| `find_app` | `find_app(name, cutoff=0.7, apps=None)` | {'name', 'app_id', 'score'} or None. |
| `normalize` | `normalize(text)` | lower case, letters and digits only. |

## How it works
Names are normalised ('Whats App' and 'WhatsApp' both become 'whatsapp'). Each installed app gets a score: 1.0 for an exact match, 0.9 when one name starts with the other, 0.8 when one contains the other, otherwise the similarity ratio from difflib. The best score at or above the cutoff (0.7) wins. Names shorter than 3 characters never match by 'starts with' or 'contains', so 'a' no longer finds every app with an 'a'. Abbreviations such as 'vs code' are deliberately NOT guessed; an alias table is the planned answer.

<!-- concepts:start -->
## Concepts explained

> [!info] What this section is
> It explains, in plain language, every tool, library and Windows idea this file relies on. For each one you get **what it is**, then **exactly how this file uses it**, with the real lines of code. Longer versions with examples and common mistakes are in the concept notes (folder `06 - Concepts`).

**In this file:** [[06 - Concepts/subprocess|subprocess]] · [[06 - Concepts/Windows PowerShell|Windows PowerShell]] · [[06 - Concepts/Start menu apps (Get-StartApps)|The Start menu app list (Get-StartApps and AppID)]] · [[06 - Concepts/difflib|difflib (similar-text matching)]] · [[06 - Concepts/Input validation|Input validation]] · [[06 - Concepts/Standalone file and demo guard|The standalone file and its demo guard]]

### 1. subprocess

**What it is.** `subprocess` is the Python module for starting another program from your own program. Python launches the other program as a separate *process*, can wait for it to finish, and can collect what it printed (its *standard output*), what it complained about (its *standard error*) and a number saying how it ended (its *exit code*). It is how a Python file can use tools that Python itself does not have, such as Windows PowerShell or `shutdown.exe`.

**How this file uses it.** Contains its own copy of `scan_apps()`, so it can work alone. It runs exactly the same `subprocess.run(["powershell", "-NoProfile", "-Command", START_APPS_COMMAND], capture_output=True, timeout=60)` to read the Start menu list, decodes the UTF-8 bytes, and then compares the spoken name with every app name. If PowerShell cannot be started, the error becomes `RuntimeError('could not read the list of installed apps: ...')`.

**The call on line 21, explained** (`subprocess.run`):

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

**How this file uses it.** Same PowerShell command as `scan_apps`: `Get-StartApps` printed as `Name<TAB>AppID` lines in UTF-8, started with `-NoProfile -Command`.

**In the code:**

```python
# line 11
START_APPS_COMMAND = (
    "[Console]::OutputEncoding=[Text.Encoding]::UTF8; "
    "Get-StartApps | ForEach-Object { $_.Name + [char]9 + $_.AppID }"
)

# line 21
        run = subprocess.run(["powershell", "-NoProfile", "-Command", START_APPS_COMMAND],
                             capture_output=True, timeout=60)
```

*Full explanation with example and common mistakes: [[06 - Concepts/Windows PowerShell|Windows PowerShell]].*

### 3. The Start menu app list (Get-StartApps and AppID)

**What it is.** Windows keeps a list of the apps in the Start menu. The PowerShell command `Get-StartApps` prints it: each entry has a **Name** (what you see) and an **AppID** (how Windows identifies it). For a classic program the AppID looks like a path or a GUID; for a Microsoft Store app it looks like `Microsoft.WindowsCalculator_8wekyb3d8bbwe!App`. Any entry can be started with `explorer.exe shell:AppsFolder\<AppID>`, which works for both kinds. This list is the assistant's "app index".

**How this file uses it.** Searches the names returned by `Get-StartApps`. An abbreviation such as `vs code` is not in the list (the app is called *Visual Studio Code*), so it does not match; an alias file is the planned answer.

**In the code:**

```python
# line 11
START_APPS_COMMAND = (
    "[Console]::OutputEncoding=[Text.Encoding]::UTF8; "
    "Get-StartApps | ForEach-Object { $_.Name + [char]9 + $_.AppID }"
)
```

*Full explanation with example and common mistakes: [[06 - Concepts/Start menu apps (Get-StartApps)|Start menu apps (Get-StartApps)]].*

### 4. difflib (similar-text matching)

**What it is.** `difflib` measures how similar two pieces of text are. `SequenceMatcher(None, a, b).ratio()` returns a number from 0 (nothing in common) to 1 (identical). `find_app` uses it to match `calculater` with `Calculator`, and `pc.run()` uses `get_close_matches` to say *did you mean ...?* when an action name is misspelled.

**How this file uses it.** `difflib.SequenceMatcher(None, wanted, name).ratio()` scores every installed app name from 0 to 1 when the name is neither equal, a prefix nor contained. The best score at or above `cutoff` (0.7) wins; below it, `find_app` returns `None` instead of guessing.

**In the code:**

```python
# line 55
            score = difflib.SequenceMatcher(None, wanted, n).ratio()
```

*Full explanation with example and common mistakes: [[06 - Concepts/difflib|difflib]].*

### 5. Input validation

**What it is.** *Check first, act second.* Before a function presses a key, moves the cursor, deletes a file or starts a program, it checks that every argument makes sense. A wrong command then stops with a clear error message instead of doing something half-way or something unwanted. The checks use `isinstance(...)` and `raise TypeError(...)` / `raise ValueError(...)`.

**How this file uses it.** Before anything is done, the file checks its arguments and raises a clear error for a wrong one. The errors it can raise by itself are listed below.

- line 24: `RuntimeError` - could not read the list of installed apps: ...
- line 41: `TypeError` - app name must be text, got ...

*Full explanation with example and common mistakes: [[06 - Concepts/Input validation|Input validation]].*

### 6. The standalone file and its demo guard

**What it is.** Every project file ends with `if __name__ == "__main__":` followed by a small demo. Python sets the special name `__name__` to `"__main__"` only when the file is **run directly** (`python click.py`). When another program loads the file, `__name__` is the module's name and the block is skipped. So one file can be both a **library** (other code calls its functions) and a **runnable demo**.

**How this file uses it.** The file ends with a demo that runs only when you start the file directly. Because the file imports no other project file, it works alone.

```python
# line 63
if __name__ == "__main__":
    for query in ("notepad", "calculater", "whats app", "zzzzzz", "ge mi ni"):
        print(query, "->", find_app(query))
```

*Full explanation with example and common mistakes: [[06 - Concepts/Standalone file and demo guard|Standalone file and demo guard]].*

<!-- concepts:end -->

## Windows API and libraries used
- **Programs it runs:** Windows PowerShell
- No network call is made by the code in this file.

## Errors it handles
Non-text raises TypeError; an empty or symbol-only name returns None; nothing similar returns None.

## How to call it
```python
print(pc.apps.find_app('calculater'))   # {'name': 'Calculator', 'app_id': '...', 'score': 0.9}
```

Names in [[04 - pc_control/pc_control|pc_control.py]]:

| Direct call | Guarded call with logging | Function in this file |
|---|---|---|
| `pc.apps.find_app(...)` | `pc.run("apps.find_app", ...)` | `find_app()` |

## Run this file alone
```powershell
cd apps
python find_app.py
```
Most demos wait 3 seconds first, so you can click into a text box; the demo then uses the real mouse, keyboard or screen.

## Core code
```python
def normalize(text):
    return "".join(c for c in text.lower() if c.isalnum())

def find_app(name, cutoff=0.7, apps=None):
    if not isinstance(name, str):
        raise TypeError("app name must be text, got %r" % (name,))
    if not normalize(name):
        return None
    wanted = normalize(name)
    best, best_score = None, 0.0
    for app in (apps if apps is not None else scan_apps()):
        n = normalize(app["name"])
        if n == wanted:
            score = 1.0
        elif len(wanted) >= 3 and len(n) >= 3 and (n.startswith(wanted) or wanted.startswith(n)):
            score = 0.9
        elif len(wanted) >= 3 and wanted in n:
            score = 0.8
        else:
            score = difflib.SequenceMatcher(None, wanted, n).ratio()
        if score > best_score:
            best, best_score = app, score
    if best is None or best_score < cutoff:
        return None
    return dict(best, score=round(best_score, 2))
```

> [!example]- Full code of find_app.py (65 lines)
> ```python
> """find_app.py - find an installed app by name, even if you spell it a little differently.
>
> Standalone file. Run it with:  python find_app.py
> find_app("whats app")  -> {'name': 'WhatsApp', 'app_id': '...', 'score': 1.0}
> find_app("zzzz")       -> None (not installed)
> Needs nothing except Python and Windows PowerShell.
> """
> import difflib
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
> if __name__ == "__main__":
>     for query in ("notepad", "calculater", "whats app", "zzzzzz", "ge mi ni"):
>         print(query, "->", find_app(query))
> ```

## Tests
Checked by [[tests/test_apps|test_apps.py]], [[tests/test_open_app|test_open_app.py]], [[tests/test_pc_control|test_pc_control.py]]. See [[02 - Overview/Tests overview]].

## Related
- [[apps/scan_apps]] - the index it searches
- [[apps/launch]] - starts the app found
- Same folder: [[apps/scan_apps]], [[apps/launch]], [[apps/is_running]], [[apps/kill]], [[apps/open_file]], [[apps/open_folder]], [[apps/open_url]]
- Folder overview: [[03 - Folder overviews/Folder - apps]] · Home: [[00 - MAIN INFO]]
