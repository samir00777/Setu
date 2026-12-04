---
title: "copy_file.py"
aliases:
  - "copy_file.py"
  - "copy_file"
type: "code-file"
project-folder: "files"
path: "files/copy_file.py"
source: "C:\\Users\\samir\\OneDrive\\Desktop\\BBT\\Voice-Controlled PC Assistant\\files\\copy_file.py"
lines: 31
functions:
  - "copy_file"
windows-api: []
libraries: []
tested-by:
  - "[[tests/test_files]]"
  - "[[tests/test_pc_control]]"
concepts:
  - "[[06 - Concepts/shutil]]"
  - "[[06 - Concepts/os module and paths]]"
  - "[[06 - Concepts/Input validation]]"
  - "[[06 - Concepts/Standalone file and demo guard]]"
tags:
  - "voice-pc-assistant"
  - "code"
  - "folder/files"
---
# copy_file.py

> Copies a file or a whole folder.

Part of [[03 - Folder overviews/Folder - files|the files folder]] · Project path `files/copy_file.py` · Python 3.11 · 31 lines · **standalone file**: it imports no other project file.

## What it does
Copies a file or a whole folder.

## Functions
| Function | Signature | Meaning |
|---|---|---|
| `copy_file` | `copy_file(source, destination)` | the new path. |

## How it works
shutil.copy2 for files (keeps the date) and shutil.copytree for folders, with the same destination rules as move_file.

<!-- concepts:start -->
## Concepts explained

> [!info] What this section is
> It explains, in plain language, every tool, library and Windows idea this file relies on. For each one you get **what it is**, then **exactly how this file uses it**, with the real lines of code. Longer versions with examples and common mistakes are in the concept notes (folder `06 - Concepts`).

**In this file:** [[06 - Concepts/shutil|shutil]] · [[06 - Concepts/os module and paths|os and os.path (files and folders)]] · [[06 - Concepts/Input validation|Input validation]] · [[06 - Concepts/Standalone file and demo guard|The standalone file and its demo guard]]

### 1. shutil

**What it is.** `shutil` copies and moves files and whole folders. `shutil.copy2` copies one file *and* its dates, `shutil.copytree` copies a folder with everything inside, and `shutil.move` moves an item (a quick rename when it stays on the same drive, a copy-then-delete when it goes to another drive).

**How this file uses it.** A folder is copied with `shutil.copytree(source, target)`, a file with `shutil.copy2(source, target)` (which also keeps its dates). If the destination is an existing folder, the item goes inside it with its own name. An existing target raises `FileExistsError` first - nothing is overwritten.

**In the code:**

```python
# line 24
        shutil.copytree(source, target)

# line 26
        shutil.copy2(source, target)
```

*Full explanation with example and common mistakes: [[06 - Concepts/shutil|shutil]].*

### 2. os and os.path (files and folders)

**What it is.** The `os` module talks to the operating system about files, folders and processes. `os.path` builds and checks file paths. The project uses it to create folders, walk through a folder tree, open a file with its default program, test whether a path exists, expand `~` to your user folder, and remove temporary files.

**How this file uses it.** Functions used in this file: `os.makedirs`, `os.path.abspath`, `os.path.basename`, `os.path.dirname`, `os.path.exists`, `os.path.isdir`, `os.path.join`.

| Function | What it does |
|---|---|
| `os.makedirs` | Creates a folder and any missing parent folders. |
| `os.path.abspath` | Turns a path into a full absolute path. |
| `os.path.basename` | The last part of a path (the file or folder name). |
| `os.path.dirname` | The folder part of a path. |
| `os.path.exists` | True if the path exists. |
| `os.path.isdir` | True if the path is an existing folder. |
| `os.path.join` | Joins path parts with the correct separator. |

**In the code:**

```python
# line 13
    if not isinstance(source, (str, os.PathLike)):

# line 15
    if not isinstance(destination, (str, os.PathLike)):

# line 17
    source = os.path.abspath(source)

# line 18
    destination = os.path.abspath(destination)
```

*Full explanation with example and common mistakes: [[06 - Concepts/os module and paths|os module and paths]].*

### 3. Input validation

**What it is.** *Check first, act second.* Before a function presses a key, moves the cursor, deletes a file or starts a program, it checks that every argument makes sense. A wrong command then stops with a clear error message instead of doing something half-way or something unwanted. The checks use `isinstance(...)` and `raise TypeError(...)` / `raise ValueError(...)`.

**How this file uses it.** Before anything is done, the file checks its arguments and raises a clear error for a wrong one. The errors it can raise by itself are listed below.

- line 14: `TypeError` - source must be text, got ...
- line 16: `TypeError` - destination must be text, got ...
- line 21: `FileExistsError` - 

*Full explanation with example and common mistakes: [[06 - Concepts/Input validation|Input validation]].*

### 4. The standalone file and its demo guard

**What it is.** Every project file ends with `if __name__ == "__main__":` followed by a small demo. Python sets the special name `__name__` to `"__main__"` only when the file is **run directly** (`python click.py`). When another program loads the file, `__name__` is the module's name and the block is skipped. So one file can be both a **library** (other code calls its functions) and a **runnable demo**.

**How this file uses it.** The file ends with a demo that runs only when you start the file directly. Because the file imports no other project file, it works alone.

```python
# line 30
if __name__ == "__main__":
    print("example: copy_file('a.txt', 'C:/Users/me/Documents')")
```

*Full explanation with example and common mistakes: [[06 - Concepts/Standalone file and demo guard|Standalone file and demo guard]].*

<!-- concepts:end -->

## Windows API and libraries used
- Only the Python 3.11 standard library; no Windows API call and no third-party library.
- No network call is made by the code in this file.

## Errors it handles
Existing target raises FileExistsError; missing source raises FileNotFoundError.

## How to call it
```python
pc.files.copy_file('a.txt', 'b.txt')
```

Names in [[04 - pc_control/pc_control|pc_control.py]]:

| Direct call | Guarded call with logging | Function in this file |
|---|---|---|
| `pc.files.copy_file(...)` | `pc.run("files.copy_file", ...)` | `copy_file()` |

## Run this file alone
```powershell
cd files
python copy_file.py
```
Most demos wait 3 seconds first, so you can click into a text box; the demo then uses the real mouse, keyboard or screen.

## Core code
```python
def copy_file(source, destination):
    if not isinstance(source, (str, os.PathLike)):
        raise TypeError("source must be text, got %r" % type(source).__name__)
    if not isinstance(destination, (str, os.PathLike)):
        raise TypeError("destination must be text, got %r" % type(destination).__name__)
    source = os.path.abspath(source)
    destination = os.path.abspath(destination)
    target = os.path.join(destination, os.path.basename(source)) if os.path.isdir(destination) else destination
    if os.path.exists(target):
        raise FileExistsError(target)
    os.makedirs(os.path.dirname(target), exist_ok=True)
    if os.path.isdir(source):
        shutil.copytree(source, target)
    else:
        shutil.copy2(source, target)
    return target
```

> [!example]- Full code of copy_file.py (31 lines)
> ```python
> """copy_file.py - copy a file or a whole folder.
>
> Standalone file. Run it with:  python copy_file.py
> copy_file("a.txt", "C:/Users/me/Documents")        -> copied into that folder
> copy_file("a.txt", "C:/Users/me/Documents/b.txt")  -> copied under a new name
> Returns the new path. Raises FileExistsError instead of overwriting something.
> """
> import os
> import shutil
>
>
> def copy_file(source, destination):
>     if not isinstance(source, (str, os.PathLike)):
>         raise TypeError("source must be text, got %r" % type(source).__name__)
>     if not isinstance(destination, (str, os.PathLike)):
>         raise TypeError("destination must be text, got %r" % type(destination).__name__)
>     source = os.path.abspath(source)
>     destination = os.path.abspath(destination)
>     target = os.path.join(destination, os.path.basename(source)) if os.path.isdir(destination) else destination
>     if os.path.exists(target):
>         raise FileExistsError(target)
>     os.makedirs(os.path.dirname(target), exist_ok=True)
>     if os.path.isdir(source):
>         shutil.copytree(source, target)
>     else:
>         shutil.copy2(source, target)
>     return target
>
>
> if __name__ == "__main__":
>     print("example: copy_file('a.txt', 'C:/Users/me/Documents')")
> ```

## Tests
Checked by [[tests/test_files|test_files.py]], [[tests/test_pc_control|test_pc_control.py]]. See [[02 - Overview/Tests overview]].

## Related
- Same folder: [[files/search_file]], [[files/create_file]], [[files/create_folder]], [[files/move_file]], [[files/rename_file]], [[files/delete_file]], [[files/read_file]], [[files/write_file]]
- Folder overview: [[03 - Folder overviews/Folder - files]] · Home: [[00 - MAIN INFO]]
