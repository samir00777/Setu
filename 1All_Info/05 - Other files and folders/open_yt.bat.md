---
title: "open_yt.bat"
type: "other-code"
concepts:
  - "[[06 - Concepts/Batch files]]"
tags:
  - "voice-pc-assistant"
  - "other-files"
---
# open_yt.bat

> A batch file that opens YouTube. Project path `open_yt.bat`. Created by [[05 - Other files and folders/hello.py]]; not used by the project.

```bat
@echo off
start https://www.youtube.com
```
<!-- concepts:start -->
## Concepts explained

### 1. Batch files (.bat)

**What it is.** A batch file is a plain text file of Windows command-line commands. `open_yt.bat` has two lines: `@echo off` (do not print the commands themselves) and `start https://www.youtube.com` (`start` opens the address with the default program, here the default browser). Double-clicking the file, or running it from Python, executes those commands.

**How this file uses it.** `@echo off` stops the commands from being printed, and `start https://www.youtube.com` opens the address with the default program - the default browser. `hello.py` creates and runs this file.

*Full explanation: [[06 - Concepts/Batch files|Batch files]].*
<!-- concepts:end -->


Home: [[00 - MAIN INFO]] · All items: [[02 - Overview/Project structure]]
