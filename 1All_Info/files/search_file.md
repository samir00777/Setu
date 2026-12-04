---
title: "search_file.py"
aliases:
  - "search_file.py"
  - "search_file"
type: "code-file"
project-folder: "files"
path: "files/search_file.py"
source: "C:\\Users\\samir\\OneDrive\\Desktop\\BBT\\Voice-Controlled PC Assistant\\files\\search_file.py"
lines: 46
functions:
  - "search_file"
windows-api: []
libraries: []
tested-by:
  - "[[tests/test_files]]"
  - "[[tests/test_pc_control]]"
concepts:
  - "[[06 - Concepts/fnmatch]]"
  - "[[06 - Concepts/os module and paths]]"
  - "[[06 - Concepts/time - pausing and polling]]"
  - "[[06 - Concepts/Input validation]]"
  - "[[06 - Concepts/Standalone file and demo guard]]"
tags:
  - "voice-pc-assistant"
  - "code"
  - "folder/files"
---
# search_file.py

> Finds files or folders by name.

Part of [[03 - Folder overviews/Folder - files|the files folder]] · Project path `files/search_file.py` · Python 3.11 · 46 lines · **standalone file**: it imports no other project file.

## What it does
Finds files or folders by name.

## Functions
| Function | Signature | Meaning |
|---|---|---|
| `search_file` | `search_file(name, root=None, kind='any', max_results=50, timeout=30)` | a list of full paths. |

## How it works
Walks the folder tree (default: your user folder) and compares each name with a pattern: a name with * ? or [ ] is a wildcard pattern, otherwise it means 'contains', ignoring case. kind can be 'any', 'file' or 'folder'. Junk folders (node_modules, $RECYCLE.BIN, .git, AppData) are skipped, and the search stops at max_results or after `timeout` seconds.

<!-- concepts:start -->
## Concepts explained

> [!info] What this section is
> It explains, in plain language, every tool, library and Windows idea this file relies on. For each one you get **what it is**, then **exactly how this file uses it**, with the real lines of code. Longer versions with examples and common mistakes are in the concept notes (folder `06 - Concepts`).

**In this file:** [[06 - Concepts/fnmatch|fnmatch (wildcards)]] · [[06 - Concepts/os module and paths|os and os.path (files and folders)]] · [[06 - Concepts/time - pausing and polling|time: pausing and polling]] · [[06 - Concepts/Input validation|Input validation]] · [[06 - Concepts/Standalone file and demo guard|The standalone file and its demo guard]]

### 1. fnmatch (wildcards)

**What it is.** `fnmatch` matches a file name against a wildcard pattern like the ones used in the command line: `*` means any characters, `?` means one character, `[abc]` means one of those characters. `search_file` uses it so you can search `*.pdf` or `report?.pdf`.

**How this file uses it.** A name without `*`, `?` or `[` is turned into `*name*` (contains); otherwise it is used as a wildcard pattern. Each file and folder name found by `os.walk` is lower-cased and tested with `fnmatch.fnmatch(name.lower(), pattern)`. The search skips `node_modules`, `$RECYCLE.BIN`, `.git` and `AppData`, and stops at `max_results` or after `timeout` seconds.

**In the code:**

```python
# line 27
    for folder, dirs, filenames in os.walk(root):

# line 37
            if fnmatch.fnmatch(n.lower(), pattern):
```

*Full explanation with example and common mistakes: [[06 - Concepts/fnmatch|fnmatch]].*

### 2. os and os.path (files and folders)

**What it is.** The `os` module talks to the operating system about files, folders and processes. `os.path` builds and checks file paths. The project uses it to create folders, walk through a folder tree, open a file with its default program, test whether a path exists, expand `~` to your user folder, and remove temporary files.

**How this file uses it.** Functions used in this file: `os.path.expanduser`, `os.path.join`, `os.walk`.

| Function | What it does |
|---|---|
| `os.path.expanduser` | Replaces `~` with your user folder. |
| `os.path.join` | Joins path parts with the correct separator. |
| `os.walk` | Visits a folder and every folder inside it. |

**In the code:**

```python
# line 17
    if root is not None and not isinstance(root, (str, os.PathLike)):

# line 23
    root = root or os.path.expanduser("~")

# line 27
    for folder, dirs, filenames in os.walk(root):

# line 38
                found.append(os.path.join(folder, n))
```

*Full explanation with example and common mistakes: [[06 - Concepts/os module and paths|os module and paths]].*

### 3. time: pausing and polling

**What it is.** `time.sleep(seconds)` pauses the program, and `time.time()` reads the clock. Together they make two patterns used all over this project: a **short pause** so another program has time to react (for example 0.05 s after moving the cursor), and **polling** - checking something again and again until it is true or a deadline passes (for example waiting for a window to open).

**How this file uses it.** `end = time.time() + timeout` sets the deadline of the search (30 s by default). Each folder is checked against it (`if time.time() > end: break`), so a search of a huge disk cannot run forever.

**In the code:**

```python
# line 25
    end = time.time() + timeout

# line 28
        if time.time() > end:
```

*Full explanation with example and common mistakes: [[06 - Concepts/time - pausing and polling|time - pausing and polling]].*

### 4. Input validation

**What it is.** *Check first, act second.* Before a function presses a key, moves the cursor, deletes a file or starts a program, it checks that every argument makes sense. A wrong command then stops with a clear error message instead of doing something half-way or something unwanted. The checks use `isinstance(...)` and `raise TypeError(...)` / `raise ValueError(...)`.

**How this file uses it.** Before anything is done, the file checks its arguments and raises a clear error for a wrong one. The errors it can raise by itself are listed below.

- line 18: `TypeError` - root must be text, got ...
- line 20: `ValueError` - name to search for is empty

*Full explanation with example and common mistakes: [[06 - Concepts/Input validation|Input validation]].*

### 5. The standalone file and its demo guard

**What it is.** Every project file ends with `if __name__ == "__main__":` followed by a small demo. Python sets the special name `__name__` to `"__main__"` only when the file is **run directly** (`python click.py`). When another program loads the file, `__name__` is the module's name and the block is skipped. So one file can be both a **library** (other code calls its functions) and a **runnable demo**.

**How this file uses it.** The file ends with a demo that runs only when you start the file directly. Because the file imports no other project file, it works alone.

```python
# line 44
if __name__ == "__main__":
    for p in search_file("PROJECT_DOC", root=os.path.expanduser("~/OneDrive/Desktop")):
        print(p)
```

*Full explanation with example and common mistakes: [[06 - Concepts/Standalone file and demo guard|Standalone file and demo guard]].*

<!-- concepts:end -->

## Windows API and libraries used
- Only the Python 3.11 standard library; no Windows API call and no third-party library.
- No network call is made by the code in this file.

## Errors it handles
Empty name raises ValueError; a root that is not text raises TypeError; a missing root returns [].

## How to call it
```python
print(pc.files.search_file('resume', kind='file'))
print(pc.files.search_file('*.pdf', root='D:/Work'))
```

Names in [[04 - pc_control/pc_control|pc_control.py]]:

| Direct call | Guarded call with logging | Function in this file |
|---|---|---|
| `pc.files.search_file(...)` | `pc.run("files.search_file", ...)` | `search_file()` |

## Run this file alone
```powershell
cd files
python search_file.py
```
Most demos wait 3 seconds first, so you can click into a text box; the demo then uses the real mouse, keyboard or screen.

## Core code
```python
def search_file(name, root=None, kind="any", max_results=50, timeout=30):
    if root is not None and not isinstance(root, (str, os.PathLike)):
        raise TypeError("root must be text, got %r" % type(root).__name__)
    if not isinstance(name, str) or not name.strip():
        raise ValueError("name to search for is empty")
    if max_results <= 0:
        return []
    root = root or os.path.expanduser("~")
    pattern = name.lower() if any(c in name for c in "*?[") else "*%s*" % name.lower()
    end = time.time() + timeout
    found = []
    for folder, dirs, filenames in os.walk(root):
        if time.time() > end:
            break
        dirs[:] = [d for d in dirs if d not in ("node_modules", "$RECYCLE.BIN", ".git", "AppData")]
        names = []
        if kind in ("any", "folder"):
            names += [(d, True) for d in dirs]
        if kind in ("any", "file"):
            names += [(f, False) for f in filenames]
        for n, _ in names:
            if fnmatch.fnmatch(n.lower(), pattern):
                found.append(os.path.join(folder, n))
                if len(found) >= max_results:
                    return found
    return found
```

> [!example]- Full code of search_file.py (46 lines)
> ```python
> """search_file.py - find files or folders by name.
>
> Standalone file. Run it with:  python search_file.py
> Needs nothing except Python.
>
> search_file("resume")                          -> paths whose name contains 'resume' (any case)
> search_file("*.pdf")                           -> wildcards work too
> search_file("report", root="D:/Work", kind="file")   kind = 'any', 'file' or 'folder'
> Options: max_results=50, timeout=30 (seconds). Default search place: your user folder.
> """
> import fnmatch
> import os
> import time
>
>
> def search_file(name, root=None, kind="any", max_results=50, timeout=30):
>     if root is not None and not isinstance(root, (str, os.PathLike)):
>         raise TypeError("root must be text, got %r" % type(root).__name__)
>     if not isinstance(name, str) or not name.strip():
>         raise ValueError("name to search for is empty")
>     if max_results <= 0:
>         return []
>     root = root or os.path.expanduser("~")
>     pattern = name.lower() if any(c in name for c in "*?[") else "*%s*" % name.lower()
>     end = time.time() + timeout
>     found = []
>     for folder, dirs, filenames in os.walk(root):
>         if time.time() > end:
>             break
>         dirs[:] = [d for d in dirs if d not in ("node_modules", "$RECYCLE.BIN", ".git", "AppData")]
>         names = []
>         if kind in ("any", "folder"):
>             names += [(d, True) for d in dirs]
>         if kind in ("any", "file"):
>             names += [(f, False) for f in filenames]
>         for n, _ in names:
>             if fnmatch.fnmatch(n.lower(), pattern):
>                 found.append(os.path.join(folder, n))
>                 if len(found) >= max_results:
>                     return found
>     return found
>
>
> if __name__ == "__main__":
>     for p in search_file("PROJECT_DOC", root=os.path.expanduser("~/OneDrive/Desktop")):
>         print(p)
> ```

## Tests
Checked by [[tests/test_files|test_files.py]], [[tests/test_pc_control|test_pc_control.py]]. See [[02 - Overview/Tests overview]].

## Related
- Same folder: [[files/create_file]], [[files/create_folder]], [[files/move_file]], [[files/copy_file]], [[files/rename_file]], [[files/delete_file]], [[files/read_file]], [[files/write_file]]
- Folder overview: [[03 - Folder overviews/Folder - files]] · Home: [[00 - MAIN INFO]]
