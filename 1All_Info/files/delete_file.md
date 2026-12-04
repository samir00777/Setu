---
title: "delete_file.py"
aliases:
  - "delete_file.py"
  - "delete_file"
type: "code-file"
project-folder: "files"
path: "files/delete_file.py"
source: "C:\\Users\\samir\\OneDrive\\Desktop\\BBT\\Voice-Controlled PC Assistant\\files\\delete_file.py"
lines: 23
functions:
  - "delete_file"
windows-api: []
libraries:
  - "send2trash"
tested-by:
  - "[[tests/test_files]]"
  - "[[tests/test_pc_control]]"
concepts:
  - "[[06 - Concepts/send2trash]]"
  - "[[06 - Concepts/os module and paths]]"
  - "[[06 - Concepts/Input validation]]"
  - "[[06 - Concepts/Standalone file and demo guard]]"
tags:
  - "voice-pc-assistant"
  - "code"
  - "folder/files"
---
# delete_file.py

> Deletes a file or folder by sending it to the Recycle Bin.

Part of [[03 - Folder overviews/Folder - files|the files folder]] · Project path `files/delete_file.py` · Python 3.11 · 23 lines · **standalone file**: it imports no other project file.

## What it does
Deletes a file or folder by sending it to the Recycle Bin.

## Functions
| Function | Signature | Meaning |
|---|---|---|
| `delete_file` | `delete_file(path)` | True. |

## How it works
Uses the send2trash library, so nothing is erased for good and the user can restore it. In pc.run() this is a dangerous action and asks for confirmation.

<!-- concepts:start -->
## Concepts explained

> [!info] What this section is
> It explains, in plain language, every tool, library and Windows idea this file relies on. For each one you get **what it is**, then **exactly how this file uses it**, with the real lines of code. Longer versions with examples and common mistakes are in the concept notes (folder `06 - Concepts`).

**In this file:** [[06 - Concepts/send2trash|send2trash (the Recycle Bin)]] · [[06 - Concepts/os module and paths|os and os.path (files and folders)]] · [[06 - Concepts/Input validation|Input validation]] · [[06 - Concepts/Standalone file and demo guard|The standalone file and its demo guard]]

### 1. send2trash (the Recycle Bin)

**What it is.** `send2trash(path)` moves a file or folder to the **Recycle Bin** instead of erasing it, so the user can restore it. This is how `delete_file` works: nothing is destroyed for good. In `pc.run()` the action is also classed as *dangerous* and asks for confirmation first.

**How this file uses it.** `send2trash(path)` moves the file or folder to the Recycle Bin. The function first checks that the path exists (`FileNotFoundError` otherwise). In `pc.run()` this is a **dangerous** action and asks for a clear *yes* first.

**In the code:**

```python
# line 9
from send2trash import send2trash

# line 18
    send2trash(path)
```

*Full explanation with example and common mistakes: [[06 - Concepts/send2trash|send2trash]].*

### 2. os and os.path (files and folders)

**What it is.** The `os` module talks to the operating system about files, folders and processes. `os.path` builds and checks file paths. The project uses it to create folders, walk through a folder tree, open a file with its default program, test whether a path exists, expand `~` to your user folder, and remove temporary files.

**How this file uses it.** Functions used in this file: `os.path.abspath`, `os.path.exists`.

| Function | What it does |
|---|---|
| `os.path.abspath` | Turns a path into a full absolute path. |
| `os.path.exists` | True if the path exists. |

**In the code:**

```python
# line 13
    if not isinstance(path, (str, os.PathLike)):

# line 15
    path = os.path.abspath(path)

# line 16
    if not os.path.exists(path):
```

*Full explanation with example and common mistakes: [[06 - Concepts/os module and paths|os module and paths]].*

### 3. Input validation

**What it is.** *Check first, act second.* Before a function presses a key, moves the cursor, deletes a file or starts a program, it checks that every argument makes sense. A wrong command then stops with a clear error message instead of doing something half-way or something unwanted. The checks use `isinstance(...)` and `raise TypeError(...)` / `raise ValueError(...)`.

**How this file uses it.** Before anything is done, the file checks its arguments and raises a clear error for a wrong one. The errors it can raise by itself are listed below.

- line 14: `TypeError` - path must be text, got ...
- line 17: `FileNotFoundError` - 

*Full explanation with example and common mistakes: [[06 - Concepts/Input validation|Input validation]].*

### 4. The standalone file and its demo guard

**What it is.** Every project file ends with `if __name__ == "__main__":` followed by a small demo. Python sets the special name `__name__` to `"__main__"` only when the file is **run directly** (`python click.py`). When another program loads the file, `__name__` is the module's name and the block is skipped. So one file can be both a **library** (other code calls its functions) and a **runnable demo**.

**How this file uses it.** The file ends with a demo that runs only when you start the file directly. Because the file imports no other project file, it works alone.

```python
# line 22
if __name__ == "__main__":
    print("example: delete_file('C:/Users/me/old.txt')")
```

*Full explanation with example and common mistakes: [[06 - Concepts/Standalone file and demo guard|Standalone file and demo guard]].*

<!-- concepts:end -->

## Windows API and libraries used
- **Third-party libraries:** `send2trash`
- No network call is made by the code in this file.

## Errors it handles
A missing path raises FileNotFoundError; non-text raises TypeError.

## How to call it
```python
pc.run('files.delete_file', 'C:/Users/me/old.txt')   # asks yes/no
```

Names in [[04 - pc_control/pc_control|pc_control.py]]:

| Direct call | Guarded call with logging | Function in this file |
|---|---|---|
| `pc.files.delete_file(...)` | `pc.run("files.delete_file", ...)` | `delete_file()` |

> [!warning] `delete_file` is a **dangerous** action: through `pc.run()` it asks for a clear *yes* before it runs, and with nobody to answer it is refused.

## Run this file alone
```powershell
cd files
python delete_file.py
```
Running this file only prints an example.

## Core code
```python
def delete_file(path):
    if not isinstance(path, (str, os.PathLike)):
        raise TypeError("path must be text, got %r" % type(path).__name__)
    path = os.path.abspath(path)
    if not os.path.exists(path):
        raise FileNotFoundError(path)
    send2trash(path)
    return True
```

> [!example]- Full code of delete_file.py (23 lines)
> ```python
> """delete_file.py - delete a file or folder by sending it to the Recycle Bin.
>
> Standalone file. Run it with:  python delete_file.py
> Needs send2trash (already installed: pip install send2trash).
> Nothing is erased for good: you can restore it from the Recycle Bin.
> """
> import os
>
> from send2trash import send2trash
>
>
> def delete_file(path):
>     if not isinstance(path, (str, os.PathLike)):
>         raise TypeError("path must be text, got %r" % type(path).__name__)
>     path = os.path.abspath(path)
>     if not os.path.exists(path):
>         raise FileNotFoundError(path)
>     send2trash(path)
>     return True
>
>
> if __name__ == "__main__":
>     print("example: delete_file('C:/Users/me/old.txt')")
> ```

## Tests
Checked by [[tests/test_files|test_files.py]], [[tests/test_pc_control|test_pc_control.py]]. See [[02 - Overview/Tests overview]].

## Related
- [[control/safe_mode]] - dangerous: asks first through run()
- Same folder: [[files/search_file]], [[files/create_file]], [[files/create_folder]], [[files/move_file]], [[files/copy_file]], [[files/rename_file]], [[files/read_file]], [[files/write_file]]
- Folder overview: [[03 - Folder overviews/Folder - files]] · Home: [[00 - MAIN INFO]]
