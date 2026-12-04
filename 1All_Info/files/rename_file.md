---
title: "rename_file.py"
aliases:
  - "rename_file.py"
  - "rename_file"
type: "code-file"
project-folder: "files"
path: "files/rename_file.py"
source: "C:\\Users\\samir\\OneDrive\\Desktop\\BBT\\Voice-Controlled PC Assistant\\files\\rename_file.py"
lines: 26
functions:
  - "rename_file"
windows-api: []
libraries: []
tested-by:
  - "[[tests/test_files]]"
  - "[[tests/test_pc_control]]"
concepts:
  - "[[06 - Concepts/os module and paths]]"
  - "[[06 - Concepts/Input validation]]"
  - "[[06 - Concepts/Standalone file and demo guard]]"
tags:
  - "voice-pc-assistant"
  - "code"
  - "folder/files"
---
# rename_file.py

> Renames a file or folder; it stays in the same place.

Part of [[03 - Folder overviews/Folder - files|the files folder]] · Project path `files/rename_file.py` · Python 3.11 · 26 lines · **standalone file**: it imports no other project file.

## What it does
Renames a file or folder; it stays in the same place.

## Functions
| Function | Signature | Meaning |
|---|---|---|
| `rename_file` | `rename_file(path, new_name)` | the new path. |

## How it works
new_name must be a plain name. Anything with a slash, '..' or a drive letter is refused, so a rename can never move an item to another folder.

<!-- concepts:start -->
## Concepts explained

> [!info] What this section is
> It explains, in plain language, every tool, library and Windows idea this file relies on. For each one you get **what it is**, then **exactly how this file uses it**, with the real lines of code. Longer versions with examples and common mistakes are in the concept notes (folder `06 - Concepts`).

**In this file:** [[06 - Concepts/os module and paths|os and os.path (files and folders)]] · [[06 - Concepts/Input validation|Input validation]] · [[06 - Concepts/Standalone file and demo guard|The standalone file and its demo guard]]

### 1. os and os.path (files and folders)

**What it is.** The `os` module talks to the operating system about files, folders and processes. `os.path` builds and checks file paths. The project uses it to create folders, walk through a folder tree, open a file with its default program, test whether a path exists, expand `~` to your user folder, and remove temporary files.

**How this file uses it.** Functions used in this file: `os.path.abspath`, `os.path.basename`, `os.path.dirname`, `os.path.exists`, `os.path.join`, `os.rename`.

| Function | What it does |
|---|---|
| `os.path.abspath` | Turns a path into a full absolute path. |
| `os.path.basename` | The last part of a path (the file or folder name). |
| `os.path.dirname` | The folder part of a path. |
| `os.path.exists` | True if the path exists. |
| `os.path.join` | Joins path parts with the correct separator. |
| `os.rename` | Renames (or moves) a file or folder on the same drive. |

**In the code:**

```python
# line 11
    if not isinstance(path, (str, os.PathLike)):

# line 15
    if os.path.basename(new_name) != new_name or new_name in (".", ".."):

# line 17
    path = os.path.abspath(path)

# line 18
    target = os.path.join(os.path.dirname(path), new_name)
```

*Full explanation with example and common mistakes: [[06 - Concepts/os module and paths|os module and paths]].*

### 2. Input validation

**What it is.** *Check first, act second.* Before a function presses a key, moves the cursor, deletes a file or starts a program, it checks that every argument makes sense. A wrong command then stops with a clear error message instead of doing something half-way or something unwanted. The checks use `isinstance(...)` and `raise TypeError(...)` / `raise ValueError(...)`.

**How this file uses it.** Before anything is done, the file checks its arguments and raises a clear error for a wrong one. The errors it can raise by itself are listed below.

- line 12: `TypeError` - path must be text, got ...
- line 14: `ValueError` - new name is empty
- line 16: `ValueError` - new_name must be a plain name without folders, got ...
- line 20: `FileExistsError` - 

*Full explanation with example and common mistakes: [[06 - Concepts/Input validation|Input validation]].*

### 3. The standalone file and its demo guard

**What it is.** Every project file ends with `if __name__ == "__main__":` followed by a small demo. Python sets the special name `__name__` to `"__main__"` only when the file is **run directly** (`python click.py`). When another program loads the file, `__name__` is the module's name and the block is skipped. So one file can be both a **library** (other code calls its functions) and a **runnable demo**.

**How this file uses it.** The file ends with a demo that runs only when you start the file directly. Because the file imports no other project file, it works alone.

```python
# line 25
if __name__ == "__main__":
    print("example: rename_file('C:/Users/me/a.txt', 'b.txt')")
```

*Full explanation with example and common mistakes: [[06 - Concepts/Standalone file and demo guard|Standalone file and demo guard]].*

<!-- concepts:end -->

## Windows API and libraries used
- Only the Python 3.11 standard library; no Windows API call and no third-party library.
- No network call is made by the code in this file.

## Errors it handles
Empty name or a name with folders raises ValueError; an existing target raises FileExistsError.

## How to call it
```python
pc.files.rename_file('C:/Users/me/old.txt', 'new name.txt')
```

Names in [[04 - pc_control/pc_control|pc_control.py]]:

| Direct call | Guarded call with logging | Function in this file |
|---|---|---|
| `pc.files.rename_file(...)` | `pc.run("files.rename_file", ...)` | `rename_file()` |

> [!note] `rename_file` is a **medium** action: it asks for confirmation only when safe mode is `strict`.

## Run this file alone
```powershell
cd files
python rename_file.py
```
Most demos wait 3 seconds first, so you can click into a text box; the demo then uses the real mouse, keyboard or screen.

## Core code
```python
def rename_file(path, new_name):
    if not isinstance(path, (str, os.PathLike)):
        raise TypeError("path must be text, got %r" % type(path).__name__)
    if not isinstance(new_name, str) or not new_name.strip():
        raise ValueError("new name is empty")
    if os.path.basename(new_name) != new_name or new_name in (".", ".."):
        raise ValueError("new_name must be a plain name without folders, got %r" % (new_name,))
    path = os.path.abspath(path)
    target = os.path.join(os.path.dirname(path), new_name)
    if os.path.exists(target):
        raise FileExistsError(target)
    os.rename(path, target)
    return target
```

> [!example]- Full code of rename_file.py (26 lines)
> ```python
> """rename_file.py - rename a file or folder (it stays in the same place).
>
> Standalone file. Run it with:  python rename_file.py
> rename_file("C:/Users/me/a.txt", "b.txt")  -> 'C:/Users/me/b.txt'
> Raises FileExistsError instead of overwriting something.
> """
> import os
>
>
> def rename_file(path, new_name):
>     if not isinstance(path, (str, os.PathLike)):
>         raise TypeError("path must be text, got %r" % type(path).__name__)
>     if not isinstance(new_name, str) or not new_name.strip():
>         raise ValueError("new name is empty")
>     if os.path.basename(new_name) != new_name or new_name in (".", ".."):
>         raise ValueError("new_name must be a plain name without folders, got %r" % (new_name,))
>     path = os.path.abspath(path)
>     target = os.path.join(os.path.dirname(path), new_name)
>     if os.path.exists(target):
>         raise FileExistsError(target)
>     os.rename(path, target)
>     return target
>
>
> if __name__ == "__main__":
>     print("example: rename_file('C:/Users/me/a.txt', 'b.txt')")
> ```

## Tests
Checked by [[tests/test_files|test_files.py]], [[tests/test_pc_control|test_pc_control.py]]. See [[02 - Overview/Tests overview]].

## Related
- Same folder: [[files/search_file]], [[files/create_file]], [[files/create_folder]], [[files/move_file]], [[files/copy_file]], [[files/delete_file]], [[files/read_file]], [[files/write_file]]
- Folder overview: [[03 - Folder overviews/Folder - files]] · Home: [[00 - MAIN INFO]]
