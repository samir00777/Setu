---
title: "Folder - files"
aliases:
  - "files folder"
type: "folder-overview"
project-folder: "files"
files: 9
lines: 235
tags:
  - "voice-pc-assistant"
  - "folder-overview"
  - "folder/files"
---
# Folder: files

> files - search, create, copy, move, rename, delete, read, write

Project path `files/` · 9 standalone files · 235 lines of code in total.

## The idea
Plain file operations with safety built in. Rules shared by the files here: every path must be text or a path object (TypeError otherwise); a result path is always absolute; missing folders are created when writing; and nothing is ever overwritten silently - create, copy, move and rename raise FileExistsError instead. Delete never erases for good: it uses the Recycle Bin.

## Files in this folder
| File | Functions | What it does |
|---|---|---|
| [[files/search_file\|search_file.py]] | `search_file` | Finds files or folders by name. |
| [[files/create_file\|create_file.py]] | `create_file` | Creates a new file, optionally with text in it. |
| [[files/create_folder\|create_folder.py]] | `create_folder` | Creates a folder and any missing parent folders. |
| [[files/move_file\|move_file.py]] | `move_file` | Moves a file or folder to another place. |
| [[files/copy_file\|copy_file.py]] | `copy_file` | Copies a file or a whole folder. |
| [[files/rename_file\|rename_file.py]] | `rename_file` | Renames a file or folder; it stays in the same place. |
| [[files/delete_file\|delete_file.py]] | `delete_file` | Deletes a file or folder by sending it to the Recycle Bin. |
| [[files/read_file\|read_file.py]] | `read_file` | Reads a text file. |
| [[files/write_file\|write_file.py]] | `write_file` | Writes text to a file: replace it, or add to the end. |

## Names in pc_control.py
| Direct call | Guarded call |
|---|---|
| `pc.files.search_file(...)` | `pc.run("files.search_file", ...)` |
| `pc.files.create_file(...)` | `pc.run("files.create_file", ...)` |
| `pc.files.create_folder(...)` | `pc.run("files.create_folder", ...)` |
| `pc.files.move_file(...)` | `pc.run("files.move_file", ...)` |
| `pc.files.copy_file(...)` | `pc.run("files.copy_file", ...)` |
| `pc.files.rename_file(...)` | `pc.run("files.rename_file", ...)` |
| `pc.files.delete_file(...)` | `pc.run("files.delete_file", ...)` |
| `pc.files.read_file(...)` | `pc.run("files.read_file", ...)` |
| `pc.files.write_file(...)` | `pc.run("files.write_file", ...)` |

## What this folder is built on
- **Windows functions:** none
- **Third-party libraries:** `send2trash`

## Tests
[[tests/test_files|test_files.py]] · registry checks in [[tests/test_pc_control]].
<!-- concepts-folder:start -->
## Concepts used in this folder
- [[06 - Concepts/send2trash|send2trash (the Recycle Bin)]]
- [[06 - Concepts/shutil|shutil]]
- [[06 - Concepts/fnmatch|fnmatch (wildcards)]]
- [[06 - Concepts/os module and paths|os and os.path (files and folders)]]
- [[06 - Concepts/time - pausing and polling|time: pausing and polling]]
- [[06 - Concepts/Input validation|Input validation]]
- [[06 - Concepts/Standalone file and demo guard|The standalone file and its demo guard]]

Each file's note explains how it uses them, with the real lines of code.
<!-- concepts-folder:end -->


Home: [[00 - MAIN INFO]] · How the files connect: [[04 - pc_control/pc_control]]
