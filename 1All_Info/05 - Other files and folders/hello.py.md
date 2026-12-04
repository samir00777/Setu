---
title: "hello.py"
type: "other-code"
concepts:
  - "[[06 - Concepts/subprocess]]"
  - "[[06 - Concepts/Batch files]]"
  - "[[06 - Concepts/os module and paths]]"
tags:
  - "voice-pc-assistant"
  - "other-files"
source: "C:\\Users\\samir\\OneDrive\\Desktop\\BBT\\Voice-Controlled PC Assistant\\hello.py"
---
# hello.py

> One of your earlier experiment scripts. Project path `hello.py` (17 lines). **Not used by the project.**

## What it does
Writes a small batch file `open_yt.bat` that contains `start https://www.youtube.com`, then runs it, so YouTube opens in the default browser. The simplest possible "open YouTube".

<!-- concepts:start -->
## Concepts explained

> [!info] What this section is
> It explains, in plain language, every tool, library and Windows idea this file relies on. For each one you get **what it is**, then **exactly how this file uses it**, with the real lines of code. Longer versions with examples and common mistakes are in the concept notes (folder `06 - Concepts`).

**In this file:** [[06 - Concepts/subprocess|subprocess]] · [[06 - Concepts/Batch files|Batch files (.bat)]] · [[06 - Concepts/os module and paths|os and os.path (files and folders)]]

### 1. subprocess

**What it is.** `subprocess` is the Python module for starting another program from your own program. Python launches the other program as a separate *process*, can wait for it to finish, and can collect what it printed (its *standard output*), what it complained about (its *standard error*) and a number saying how it ended (its *exit code*). It is how a Python file can use tools that Python itself does not have, such as Windows PowerShell or `shutdown.exe`.

**How this file uses it.** `subprocess.run([bat_path], shell=True)` runs the batch file `open_yt.bat` that the script just wrote. `shell=True` hands the text to the Windows command interpreter, which is required to run a `.bat` file; it is acceptable here because the file is fixed and trusted.

**The call on line 17, explained** (`subprocess.run`):

| Part of the command | Meaning |
|---|---|
| `shell=True` | run the text through the Windows command interpreter (not used by the project's own files). |

*Full explanation with example and common mistakes: [[06 - Concepts/subprocess|subprocess]].*

### 2. Batch files (.bat)

**What it is.** A batch file is a plain text file of Windows command-line commands. `open_yt.bat` has two lines: `@echo off` (do not print the commands themselves) and `start https://www.youtube.com` (`start` opens the address with the default program, here the default browser). Double-clicking the file, or running it from Python, executes those commands.

**How this file uses it.** Writes the two lines `@echo off` and `start https://www.youtube.com` to `open_yt.bat` with Windows line endings (`newline="\r\n"`), then runs the file. `start <address>` opens the address with the default program - the browser.

**In the code:**

```python
# line 4
bat_path = "open_yt.bat"

# line 6
bat_content = """@echo off
start https://www.youtube.com
"""

# line 10
# Create the .bat file
```

*Full explanation with example and common mistakes: [[06 - Concepts/Batch files|Batch files]].*

### 3. os and os.path (files and folders)

**What it is.** The `os` module talks to the operating system about files, folders and processes. `os.path` builds and checks file paths. The project uses it to create folders, walk through a folder tree, open a file with its default program, test whether a path exists, expand `~` to your user folder, and remove temporary files.

**How this file uses it.** Functions used in this file: `os.path.abspath`.

| Function | What it does |
|---|---|
| `os.path.abspath` | Turns a path into a full absolute path. |

**In the code:**

```python
# line 14
print("Created:", os.path.abspath(bat_path))
```

*Full explanation with example and common mistakes: [[06 - Concepts/os module and paths|os module and paths]].*

<!-- concepts:end -->

> [!example]- Full code of hello.py
> ```python
> import os
> import subprocess
>
> bat_path = "open_yt.bat"
>
> bat_content = """@echo off
> start https://www.youtube.com
> """
>
> # Create the .bat file
> with open(bat_path, "w", newline="\r\n") as f:
>     f.write(bat_content)
>
> print("Created:", os.path.abspath(bat_path))
>
> # Run it
> subprocess.run([bat_path], shell=True)
> ```

Home: [[00 - MAIN INFO]] · All items: [[02 - Overview/Project structure]]
