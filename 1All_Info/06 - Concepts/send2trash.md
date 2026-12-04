---
title: "send2trash (the Recycle Bin)"
aliases:
  - "send2trash (the Recycle Bin)"
  - "send2trash"
type: "concept"
kind: "Third-party library"
used-in-files: 1
tags:
  - "voice-pc-assistant"
  - "concept"
---
# send2trash (the Recycle Bin)

> `send2trash(path)` moves a file or folder to the **Recycle Bin** instead of erasing it, so the user can restore it.

*Third-party library* · used by **1** files of this project · [[06 - Concepts/Concepts index|all concepts]] · Home: [[00 - MAIN INFO]]

## What it is
`send2trash(path)` moves a file or folder to the **Recycle Bin** instead of erasing it, so the user can restore it. This is how `delete_file` works: nothing is destroyed for good. In `pc.run()` the action is also classed as *dangerous* and asks for confirmation first.

`os.remove` (permanent) is never used for user files; it is used only for the project's own temporary files.

## A small example
```python
from send2trash import send2trash

send2trash("old_report.txt")      # now in the Recycle Bin, restorable
```

## Common mistakes and limits
- Network drives and some removable drives have no Recycle Bin; there the OS may delete permanently.

## How this project uses it
| File | How it uses it |
|---|---|
| [[files/delete_file\|delete_file.py]] | `send2trash(path)` moves the file or folder to the Recycle Bin. |

## Related concepts
[[06 - Concepts/os module and paths|os and os.path (files and folders)]] · [[06 - Concepts/shutil|shutil]]

## Where to learn more
send2trash documentation. (Search for that name; the official documentation is the reference.)
