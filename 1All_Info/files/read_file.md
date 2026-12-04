---
title: "read_file.py"
aliases:
  - "read_file.py"
  - "read_file"
type: "code-file"
project-folder: "files"
path: "files/read_file.py"
source: "C:\\Users\\samir\\OneDrive\\Desktop\\BBT\\Voice-Controlled PC Assistant\\files\\read_file.py"
lines: 18
functions:
  - "read_file"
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
# read_file.py

> Reads a text file.

Part of [[03 - Folder overviews/Folder - files|the files folder]] · Project path `files/read_file.py` · Python 3.11 · 18 lines · **standalone file**: it imports no other project file.

## What it does
Reads a text file.

## Functions
| Function | Signature | Meaning |
|---|---|---|
| `read_file` | `read_file(path, encoding='utf-8', max_chars=None)` | the text. |

## How it works
Opens the file with the chosen encoding; bytes that cannot be decoded are replaced instead of crashing, so a binary file still returns text. max_chars reads only the first part.

<!-- concepts:start -->
## Concepts explained

> [!info] What this section is
> It explains, in plain language, every tool, library and Windows idea this file relies on. For each one you get **what it is**, then **exactly how this file uses it**, with the real lines of code. Longer versions with examples and common mistakes are in the concept notes (folder `06 - Concepts`).

**In this file:** [[06 - Concepts/os module and paths|os and os.path (files and folders)]] · [[06 - Concepts/Input validation|Input validation]] · [[06 - Concepts/Standalone file and demo guard|The standalone file and its demo guard]]

### 1. os and os.path (files and folders)

**What it is.** The `os` module talks to the operating system about files, folders and processes. `os.path` builds and checks file paths. The project uses it to create folders, walk through a folder tree, open a file with its default program, test whether a path exists, expand `~` to your user folder, and remove temporary files.

**How this file uses it.** Functions used in this file: `os.path.abspath`.

| Function | What it does |
|---|---|
| `os.path.abspath` | Turns a path into a full absolute path. |

**In the code:**

```python
# line 11
    if not isinstance(path, (str, os.PathLike)):

# line 13
    with open(os.path.abspath(path), "r", encoding=encoding, errors="replace") as f:
```

*Full explanation with example and common mistakes: [[06 - Concepts/os module and paths|os module and paths]].*

### 2. Input validation

**What it is.** *Check first, act second.* Before a function presses a key, moves the cursor, deletes a file or starts a program, it checks that every argument makes sense. A wrong command then stops with a clear error message instead of doing something half-way or something unwanted. The checks use `isinstance(...)` and `raise TypeError(...)` / `raise ValueError(...)`.

**How this file uses it.** Before anything is done, the file checks its arguments and raises a clear error for a wrong one. The errors it can raise by itself are listed below.

- line 12: `TypeError` - path must be text, got ...

*Full explanation with example and common mistakes: [[06 - Concepts/Input validation|Input validation]].*

### 3. The standalone file and its demo guard

**What it is.** Every project file ends with `if __name__ == "__main__":` followed by a small demo. Python sets the special name `__name__` to `"__main__"` only when the file is **run directly** (`python click.py`). When another program loads the file, `__name__` is the module's name and the block is skipped. So one file can be both a **library** (other code calls its functions) and a **runnable demo**.

**How this file uses it.** The file ends with a demo that runs only when you start the file directly. Because the file imports no other project file, it works alone.

```python
# line 17
if __name__ == "__main__":
    print(read_file(__file__, max_chars=200))
```

*Full explanation with example and common mistakes: [[06 - Concepts/Standalone file and demo guard|Standalone file and demo guard]].*

<!-- concepts:end -->

## Windows API and libraries used
- Only the Python 3.11 standard library; no Windows API call and no third-party library.
- No network call is made by the code in this file.

## Errors it handles
Missing file or a folder raises FileNotFoundError/OSError; an unknown encoding raises LookupError.

## How to call it
```python
print(pc.files.read_file('notes.txt', max_chars=500))
```

Names in [[04 - pc_control/pc_control|pc_control.py]]:

| Direct call | Guarded call with logging | Function in this file |
|---|---|---|
| `pc.files.read_file(...)` | `pc.run("files.read_file", ...)` | `read_file()` |

## Run this file alone
```powershell
cd files
python read_file.py
```
Most demos wait 3 seconds first, so you can click into a text box; the demo then uses the real mouse, keyboard or screen.

## Core code
```python
def read_file(path, encoding="utf-8", max_chars=None):
    if not isinstance(path, (str, os.PathLike)):
        raise TypeError("path must be text, got %r" % type(path).__name__)
    with open(os.path.abspath(path), "r", encoding=encoding, errors="replace") as f:
        return f.read() if max_chars is None else f.read(max_chars)
```

> [!example]- Full code of read_file.py (18 lines)
> ```python
> """read_file.py - read a text file and return its content.
>
> Standalone file. Run it with:  python read_file.py
> read_file("notes.txt")                 -> the whole text
> read_file("notes.txt", max_chars=500)  -> only the first 500 characters
> """
> import os
>
>
> def read_file(path, encoding="utf-8", max_chars=None):
>     if not isinstance(path, (str, os.PathLike)):
>         raise TypeError("path must be text, got %r" % type(path).__name__)
>     with open(os.path.abspath(path), "r", encoding=encoding, errors="replace") as f:
>         return f.read() if max_chars is None else f.read(max_chars)
>
>
> if __name__ == "__main__":
>     print(read_file(__file__, max_chars=200))
> ```

## Tests
Checked by [[tests/test_files|test_files.py]], [[tests/test_pc_control|test_pc_control.py]]. See [[02 - Overview/Tests overview]].

## Related
- Same folder: [[files/search_file]], [[files/create_file]], [[files/create_folder]], [[files/move_file]], [[files/copy_file]], [[files/rename_file]], [[files/delete_file]], [[files/write_file]]
- Folder overview: [[03 - Folder overviews/Folder - files]] · Home: [[00 - MAIN INFO]]
