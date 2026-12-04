---
title: "open_file.py"
aliases:
  - "open_file.py"
  - "open_file"
type: "code-file"
project-folder: "apps"
path: "apps/open_file.py"
source: "C:\\Users\\samir\\OneDrive\\Desktop\\BBT\\Voice-Controlled PC Assistant\\apps\\open_file.py"
lines: 18
functions:
  - "open_file"
windows-api: []
libraries: []
tested-by:
  - "[[tests/test_apps]]"
  - "[[tests/test_pc_control]]"
concepts:
  - "[[06 - Concepts/os module and paths]]"
  - "[[06 - Concepts/Standalone file and demo guard]]"
tags:
  - "voice-pc-assistant"
  - "code"
  - "folder/apps"
---
# open_file.py

> Opens a file with the program Windows uses for that file type.

Part of [[03 - Folder overviews/Folder - apps|the apps folder]] · Project path `apps/open_file.py` · Python 3.11 · 18 lines · **standalone file**: it imports no other project file.

## What it does
Opens a file with the program Windows uses for that file type.

## Functions
| Function | Signature | Meaning |
|---|---|---|
| `open_file` | `open_file(path)` | the absolute path. |

## How it works
os.startfile on an existing file, the same as double-clicking it.

<!-- concepts:start -->
## Concepts explained

> [!info] What this section is
> It explains, in plain language, every tool, library and Windows idea this file relies on. For each one you get **what it is**, then **exactly how this file uses it**, with the real lines of code. Longer versions with examples and common mistakes are in the concept notes (folder `06 - Concepts`).

**In this file:** [[06 - Concepts/os module and paths|os and os.path (files and folders)]] · [[06 - Concepts/Standalone file and demo guard|The standalone file and its demo guard]]

### 1. os and os.path (files and folders)

**What it is.** The `os` module talks to the operating system about files, folders and processes. `os.path` builds and checks file paths. The project uses it to create folders, walk through a folder tree, open a file with its default program, test whether a path exists, expand `~` to your user folder, and remove temporary files.

**How this file uses it.** Functions used in this file: `os.path.abspath`, `os.path.isfile`, `os.startfile`.

| Function | What it does |
|---|---|
| `os.path.abspath` | Turns a path into a full absolute path. |
| `os.path.isfile` | True if the path is an existing file. |
| `os.startfile` | Opens a file, folder or address with its default program (Windows). |

**In the code:**

```python
# line 10
    path = os.path.abspath(path)

# line 11
    if not os.path.isfile(path):

# line 13
    os.startfile(path)
```

*Full explanation with example and common mistakes: [[06 - Concepts/os module and paths|os module and paths]].*

### 2. The standalone file and its demo guard

**What it is.** Every project file ends with `if __name__ == "__main__":` followed by a small demo. Python sets the special name `__name__` to `"__main__"` only when the file is **run directly** (`python click.py`). When another program loads the file, `__name__` is the module's name and the block is skipped. So one file can be both a **library** (other code calls its functions) and a **runnable demo**.

**How this file uses it.** The file ends with a demo that runs only when you start the file directly. Because the file imports no other project file, it works alone.

```python
# line 17
if __name__ == "__main__":
    print("example: open_file('C:/Users/me/report.pdf')")
```

*Full explanation with example and common mistakes: [[06 - Concepts/Standalone file and demo guard|Standalone file and demo guard]].*

<!-- concepts:end -->

## Windows API and libraries used
- Only the Python 3.11 standard library; no Windows API call and no third-party library.
- No network call is made by the code in this file.

## Errors it handles
A missing path or a folder raises FileNotFoundError; non-text raises TypeError.

## How to call it
```python
pc.apps.open_file('C:/Users/me/report.pdf')
```

Names in [[04 - pc_control/pc_control|pc_control.py]]:

| Direct call | Guarded call with logging | Function in this file |
|---|---|---|
| `pc.apps.open_file(...)` | `pc.run("apps.open_file", ...)` | `open_file()` |

## Run this file alone
```powershell
cd apps
python open_file.py
```
Most demos wait 3 seconds first, so you can click into a text box; the demo then uses the real mouse, keyboard or screen.

## Core code
```python
def open_file(path):
    path = os.path.abspath(path)
    if not os.path.isfile(path):
        raise FileNotFoundError(path)
    os.startfile(path)
    return path
```

> [!example]- Full code of open_file.py (18 lines)
> ```python
> """open_file.py - open a file with the program Windows uses for it.
>
> Standalone file. Run it with:  python open_file.py
> open_file("C:/Users/me/report.pdf")  -> opens it in the default PDF viewer
> """
> import os
>
>
> def open_file(path):
>     path = os.path.abspath(path)
>     if not os.path.isfile(path):
>         raise FileNotFoundError(path)
>     os.startfile(path)
>     return path
>
>
> if __name__ == "__main__":
>     print("example: open_file('C:/Users/me/report.pdf')")
> ```

## Tests
Checked by [[tests/test_apps|test_apps.py]], [[tests/test_pc_control|test_pc_control.py]]. See [[02 - Overview/Tests overview]].

## Related
- Same folder: [[apps/scan_apps]], [[apps/find_app]], [[apps/launch]], [[apps/is_running]], [[apps/kill]], [[apps/open_folder]], [[apps/open_url]]
- Folder overview: [[03 - Folder overviews/Folder - apps]] · Home: [[00 - MAIN INFO]]
