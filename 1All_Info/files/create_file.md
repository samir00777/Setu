---
title: "create_file.py"
aliases:
  - "create_file.py"
  - "create_file"
type: "code-file"
project-folder: "files"
path: "files/create_file.py"
source: "C:\\Users\\samir\\OneDrive\\Desktop\\BBT\\Voice-Controlled PC Assistant\\files\\create_file.py"
lines: 23
functions:
  - "create_file"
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
# create_file.py

> Creates a new file, optionally with text in it.

Part of [[03 - Folder overviews/Folder - files|the files folder]] · Project path `files/create_file.py` · Python 3.11 · 23 lines · **standalone file**: it imports no other project file.

## What it does
Creates a new file, optionally with text in it.

## Functions
| Function | Signature | Meaning |
|---|---|---|
| `create_file` | `create_file(path, content='', overwrite=False, encoding='utf-8')` | the path. |

## How it works
Creates missing folders, refuses to replace an existing file unless overwrite=True, and writes the text.

<!-- concepts:start -->
## Concepts explained

> [!info] What this section is
> It explains, in plain language, every tool, library and Windows idea this file relies on. For each one you get **what it is**, then **exactly how this file uses it**, with the real lines of code. Longer versions with examples and common mistakes are in the concept notes (folder `06 - Concepts`).

**In this file:** [[06 - Concepts/os module and paths|os and os.path (files and folders)]] · [[06 - Concepts/Input validation|Input validation]] · [[06 - Concepts/Standalone file and demo guard|The standalone file and its demo guard]]

### 1. os and os.path (files and folders)

**What it is.** The `os` module talks to the operating system about files, folders and processes. `os.path` builds and checks file paths. The project uses it to create folders, walk through a folder tree, open a file with its default program, test whether a path exists, expand `~` to your user folder, and remove temporary files.

**How this file uses it.** Functions used in this file: `os.makedirs`, `os.path.abspath`, `os.path.dirname`, `os.path.exists`.

| Function | What it does |
|---|---|
| `os.makedirs` | Creates a folder and any missing parent folders. |
| `os.path.abspath` | Turns a path into a full absolute path. |
| `os.path.dirname` | The folder part of a path. |
| `os.path.exists` | True if the path exists. |

**In the code:**

```python
# line 11
    if not isinstance(path, (str, os.PathLike)):

# line 13
    path = os.path.abspath(path)

# line 14
    if os.path.exists(path) and not overwrite:

# line 16
    os.makedirs(os.path.dirname(path), exist_ok=True)
```

*Full explanation with example and common mistakes: [[06 - Concepts/os module and paths|os module and paths]].*

### 2. Input validation

**What it is.** *Check first, act second.* Before a function presses a key, moves the cursor, deletes a file or starts a program, it checks that every argument makes sense. A wrong command then stops with a clear error message instead of doing something half-way or something unwanted. The checks use `isinstance(...)` and `raise TypeError(...)` / `raise ValueError(...)`.

**How this file uses it.** Before anything is done, the file checks its arguments and raises a clear error for a wrong one. The errors it can raise by itself are listed below.

- line 12: `TypeError` - path must be text, got ...
- line 15: `FileExistsError` - 

*Full explanation with example and common mistakes: [[06 - Concepts/Input validation|Input validation]].*

### 3. The standalone file and its demo guard

**What it is.** Every project file ends with `if __name__ == "__main__":` followed by a small demo. Python sets the special name `__name__` to `"__main__"` only when the file is **run directly** (`python click.py`). When another program loads the file, `__name__` is the module's name and the block is skipped. So one file can be both a **library** (other code calls its functions) and a **runnable demo**.

**How this file uses it.** The file ends with a demo that runs only when you start the file directly. Because the file imports no other project file, it works alone.

```python
# line 22
if __name__ == "__main__":
    print(create_file("demo_created.txt", "hello", overwrite=True))
```

*Full explanation with example and common mistakes: [[06 - Concepts/Standalone file and demo guard|Standalone file and demo guard]].*

<!-- concepts:end -->

## Windows API and libraries used
- Only the Python 3.11 standard library; no Windows API call and no third-party library.
- No network call is made by the code in this file.

## Errors it handles
An existing file raises FileExistsError; a folder with that name raises an OS error; illegal Windows characters raise OSError; non-text path raises TypeError.

## How to call it
```python
pc.files.create_file('C:/Users/me/notes.txt', 'hello')
```

Names in [[04 - pc_control/pc_control|pc_control.py]]:

| Direct call | Guarded call with logging | Function in this file |
|---|---|---|
| `pc.files.create_file(...)` | `pc.run("files.create_file", ...)` | `create_file()` |

## Run this file alone
```powershell
cd files
python create_file.py
```
Most demos wait 3 seconds first, so you can click into a text box; the demo then uses the real mouse, keyboard or screen.

## Core code
```python
def create_file(path, content="", overwrite=False, encoding="utf-8"):
    if not isinstance(path, (str, os.PathLike)):
        raise TypeError("path must be text, got %r" % type(path).__name__)
    path = os.path.abspath(path)
    if os.path.exists(path) and not overwrite:
        raise FileExistsError(path)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding=encoding) as f:
        f.write(content)
    return path
```

> [!example]- Full code of create_file.py (23 lines)
> ```python
> """create_file.py - create a new file (optionally with text in it).
>
> Standalone file. Run it with:  python create_file.py
> create_file("C:/Users/me/notes.txt", "hello")  -> the path. Missing folders are created.
> Raises FileExistsError if the file is already there (pass overwrite=True to replace it).
> """
> import os
>
>
> def create_file(path, content="", overwrite=False, encoding="utf-8"):
>     if not isinstance(path, (str, os.PathLike)):
>         raise TypeError("path must be text, got %r" % type(path).__name__)
>     path = os.path.abspath(path)
>     if os.path.exists(path) and not overwrite:
>         raise FileExistsError(path)
>     os.makedirs(os.path.dirname(path), exist_ok=True)
>     with open(path, "w", encoding=encoding) as f:
>         f.write(content)
>     return path
>
>
> if __name__ == "__main__":
>     print(create_file("demo_created.txt", "hello", overwrite=True))
> ```

## Tests
Checked by [[tests/test_files|test_files.py]], [[tests/test_pc_control|test_pc_control.py]]. See [[02 - Overview/Tests overview]].

## Related
- Same folder: [[files/search_file]], [[files/create_folder]], [[files/move_file]], [[files/copy_file]], [[files/rename_file]], [[files/delete_file]], [[files/read_file]], [[files/write_file]]
- Folder overview: [[03 - Folder overviews/Folder - files]] · Home: [[00 - MAIN INFO]]
