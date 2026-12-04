---
title: "open_folder.py"
aliases:
  - "open_folder.py"
  - "open_folder"
type: "code-file"
project-folder: "apps"
path: "apps/open_folder.py"
source: "C:\\Users\\samir\\OneDrive\\Desktop\\BBT\\Voice-Controlled PC Assistant\\apps\\open_folder.py"
lines: 19
functions:
  - "open_folder"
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
# open_folder.py

> Opens a folder in File Explorer.

Part of [[03 - Folder overviews/Folder - apps|the apps folder]] · Project path `apps/open_folder.py` · Python 3.11 · 19 lines · **standalone file**: it imports no other project file.

## What it does
Opens a folder in File Explorer.

## Functions
| Function | Signature | Meaning |
|---|---|---|
| `open_folder` | `open_folder(path)` | the absolute path. '~' means your user folder. |

## How it works
expanduser turns '~' into your user folder, the folder must exist, then os.startfile opens it in Explorer.

<!-- concepts:start -->
## Concepts explained

> [!info] What this section is
> It explains, in plain language, every tool, library and Windows idea this file relies on. For each one you get **what it is**, then **exactly how this file uses it**, with the real lines of code. Longer versions with examples and common mistakes are in the concept notes (folder `06 - Concepts`).

**In this file:** [[06 - Concepts/os module and paths|os and os.path (files and folders)]] · [[06 - Concepts/Standalone file and demo guard|The standalone file and its demo guard]]

### 1. os and os.path (files and folders)

**What it is.** The `os` module talks to the operating system about files, folders and processes. `os.path` builds and checks file paths. The project uses it to create folders, walk through a folder tree, open a file with its default program, test whether a path exists, expand `~` to your user folder, and remove temporary files.

**How this file uses it.** Functions used in this file: `os.path.abspath`, `os.path.expanduser`, `os.path.isdir`, `os.startfile`.

| Function | What it does |
|---|---|
| `os.path.abspath` | Turns a path into a full absolute path. |
| `os.path.expanduser` | Replaces `~` with your user folder. |
| `os.path.isdir` | True if the path is an existing folder. |
| `os.startfile` | Opens a file, folder or address with its default program (Windows). |

**In the code:**

```python
# line 11
    path = os.path.abspath(os.path.expanduser(path))

# line 12
    if not os.path.isdir(path):

# line 14
    os.startfile(path)
```

*Full explanation with example and common mistakes: [[06 - Concepts/os module and paths|os module and paths]].*

### 2. The standalone file and its demo guard

**What it is.** Every project file ends with `if __name__ == "__main__":` followed by a small demo. Python sets the special name `__name__` to `"__main__"` only when the file is **run directly** (`python click.py`). When another program loads the file, `__name__` is the module's name and the block is skipped. So one file can be both a **library** (other code calls its functions) and a **runnable demo**.

**How this file uses it.** The file ends with a demo that runs only when you start the file directly. Because the file imports no other project file, it works alone.

```python
# line 18
if __name__ == "__main__":
    print(open_folder("~/Downloads"))
```

*Full explanation with example and common mistakes: [[06 - Concepts/Standalone file and demo guard|Standalone file and demo guard]].*

<!-- concepts:end -->

## Windows API and libraries used
- Only the Python 3.11 standard library; no Windows API call and no third-party library.
- No network call is made by the code in this file.

## Errors it handles
A missing path or a file raises FileNotFoundError.

## How to call it
```python
pc.apps.open_folder('~/Downloads')
```

Names in [[04 - pc_control/pc_control|pc_control.py]]:

| Direct call | Guarded call with logging | Function in this file |
|---|---|---|
| `pc.apps.open_folder(...)` | `pc.run("apps.open_folder", ...)` | `open_folder()` |

## Run this file alone
```powershell
cd apps
python open_folder.py
```
Most demos wait 3 seconds first, so you can click into a text box; the demo then uses the real mouse, keyboard or screen.

## Core code
```python
def open_folder(path):
    path = os.path.abspath(os.path.expanduser(path))
    if not os.path.isdir(path):
        raise FileNotFoundError(path)
    os.startfile(path)
    return path
```

> [!example]- Full code of open_folder.py (19 lines)
> ```python
> """open_folder.py - open a folder in File Explorer.
>
> Standalone file. Run it with:  python open_folder.py
> open_folder("C:/Users/me/Downloads")
> open_folder("~/Documents")    -> '~' means your user folder
> """
> import os
>
>
> def open_folder(path):
>     path = os.path.abspath(os.path.expanduser(path))
>     if not os.path.isdir(path):
>         raise FileNotFoundError(path)
>     os.startfile(path)
>     return path
>
>
> if __name__ == "__main__":
>     print(open_folder("~/Downloads"))
> ```

## Tests
Checked by [[tests/test_apps|test_apps.py]], [[tests/test_pc_control|test_pc_control.py]]. See [[02 - Overview/Tests overview]].

## Related
- Same folder: [[apps/scan_apps]], [[apps/find_app]], [[apps/launch]], [[apps/is_running]], [[apps/kill]], [[apps/open_file]], [[apps/open_url]]
- Folder overview: [[03 - Folder overviews/Folder - apps]] · Home: [[00 - MAIN INFO]]
