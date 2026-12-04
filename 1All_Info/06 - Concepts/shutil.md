---
title: "shutil"
aliases:
  - "shutil"
type: "concept"
kind: "Python standard library"
used-in-files: 2
tags:
  - "voice-pc-assistant"
  - "concept"
---
# shutil

> `shutil` copies and moves files and whole folders.

*Python standard library* · used by **2** files of this project · [[06 - Concepts/Concepts index|all concepts]] · Home: [[00 - MAIN INFO]]

## What it is
`shutil` copies and moves files and whole folders. `shutil.copy2` copies one file *and* its dates, `shutil.copytree` copies a folder with everything inside, and `shutil.move` moves an item (a quick rename when it stays on the same drive, a copy-then-delete when it goes to another drive).

The project wraps these calls with two extra rules: it refuses to overwrite an existing target (`FileExistsError`) and it creates missing destination folders first.

If the destination is an existing folder, the item goes *inside* it with its own name; otherwise the destination is the new full name.

## A small example
```python
import shutil

shutil.copy2("report.docx", "backup/report.docx")   # copy one file (keeps its dates)
shutil.copytree("project", "project_copy")        # copy a whole folder
shutil.move("a.txt", "archive/a.txt")             # move
```

## Common mistakes and limits
- `copytree` fails if the target folder already exists (the project checks this first).
- Moving across drives is slower because it really copies.

## How this project uses it
| File | How it uses it |
|---|---|
| [[files/copy_file\|copy_file.py]] | A folder is copied with `shutil.copytree(source, target)`, a file with `shutil.copy2(source, target)` (which also keeps its dates). |
| [[files/move_file\|move_file.py]] | `shutil.move(source, target)` moves a file or folder (a rename on the same drive, copy-then-delete across drives). |

## Related concepts
[[06 - Concepts/os module and paths|os and os.path (files and folders)]] · [[06 - Concepts/send2trash|send2trash (the Recycle Bin)]]

## Where to learn more
Python documentation: `shutil`. (Search for that name; the official documentation is the reference.)
