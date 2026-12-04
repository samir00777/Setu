---
title: "Batch files (.bat)"
aliases:
  - "Batch files (.bat)"
  - "Batch files"
type: "concept"
kind: "Windows"
used-in-files: 2
tags:
  - "voice-pc-assistant"
  - "concept"
---
# Batch files (.bat)

> A batch file is a plain text file of Windows command-line commands.

*Windows* · used by **2** files of this project · [[06 - Concepts/Concepts index|all concepts]] · Home: [[00 - MAIN INFO]]

## What it is
A batch file is a plain text file of Windows command-line commands. `open_yt.bat` has two lines: `@echo off` (do not print the commands themselves) and `start https://www.youtube.com` (`start` opens the address with the default program, here the default browser). Double-clicking the file, or running it from Python, executes those commands.

`hello.py` writes this file with Windows line endings (`\r\n`) and runs it with `subprocess.run([bat_path], shell=True)`. `shell=True` hands the text to the Windows command interpreter, which is needed to run a `.bat` file.

## A small example
```bat
@echo off
start https://www.youtube.com
```

## Common mistakes and limits
- `shell=True` is acceptable for a fixed, trusted file like this, but should never be used with text typed by a user.

## How this project uses it
| File | How it uses it |
|---|---|
| [[05 - Other files and folders/hello.py\|hello.py]] | Writes the two lines `@echo off` and `start https://www.youtube.com` to `open_yt.bat` with Windows line endings (`newline="\r\n"`), then runs the file. |
| [[05 - Other files and folders/open_yt.bat\|open_yt.bat]] | - |

## Related concepts
[[06 - Concepts/subprocess|subprocess]] · [[06 - Concepts/webbrowser|webbrowser]]

## Where to learn more
Microsoft Learn: `start` command; batch files. (Search for that name; the official documentation is the reference.)
