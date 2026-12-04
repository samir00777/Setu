---
title: "tempfile (temporary folders)"
aliases:
  - "tempfile (temporary folders)"
  - "tempfile"
type: "concept"
kind: "Python standard library"
used-in-files: 5
tags:
  - "voice-pc-assistant"
  - "concept"
---
# tempfile (temporary folders)

> `tempfile.mkdtemp()` creates a brand-new, uniquely named empty folder in Windows' temporary area and returns its path.

*Python standard library* · used by **5** files of this project · [[06 - Concepts/Concepts index|all concepts]] · Home: [[00 - MAIN INFO]]

## What it is
`tempfile.mkdtemp()` creates a brand-new, uniquely named empty folder in Windows' temporary area and returns its path. The project uses it when a helper needs a place for short-lived files - the screenshot that OCR reads, or the PowerShell script file - and then deletes those files and the folder again in a `finally` block.

The folder name is random, so two runs at the same moment never collide.

`mkdtemp` does **not** delete the folder for you; the caller must clean up, which is why the cleanup code sits in `finally`.

## A small example
```python
import os, tempfile

folder = tempfile.mkdtemp()                 # e.g. C:\Users\me\AppData\Local\Temp\tmpab12cd
file = os.path.join(folder, "shot.png")
try:
    ...                                      # create and use the file
finally:
    os.remove(file); os.rmdir(folder)        # always clean up
```

## Common mistakes and limits
- Forgetting the cleanup leaves files behind in the temp area.

## How this project uses it
| File | How it uses it |
|---|---|
| [[screen/find_text\|find_text.py]] | Same as `read_text`: a temporary folder holds the screenshot and the OCR script, and `finally` removes them. |
| [[screen/read_text\|read_text.py]] | `folder = tempfile.mkdtemp()` creates a unique empty folder. |
| [[screen/wait_for_text\|wait_for_text.py]] | Same as `read_text`: a temporary folder for every check; `finally` removes the files and the folder each time. |
| [[system/bluetooth_control\|bluetooth_control.py]] | `mkdtemp()` makes a folder for the temporary `radio.ps1` script; `finally` removes the file and the folder again. |
| [[system/wifi_control\|wifi_control.py]] | `mkdtemp()` makes a folder for the temporary `radio.ps1` script; `finally` removes the file and the folder again. |

## Related concepts
[[06 - Concepts/os module and paths|os and os.path (files and folders)]] · [[06 - Concepts/try except finally|try / except / finally]] · [[06 - Concepts/Windows PowerShell|Windows PowerShell]]

## Where to learn more
Python documentation: `tempfile`. (Search for that name; the official documentation is the reference.)
