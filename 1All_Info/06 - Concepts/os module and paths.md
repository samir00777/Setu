---
title: "os and os.path (files and folders)"
aliases:
  - "os and os.path (files and folders)"
  - "os module and paths"
type: "concept"
kind: "Python standard library"
used-in-files: 41
tags:
  - "voice-pc-assistant"
  - "concept"
---
# os and os.path (files and folders)

> The `os` module talks to the operating system about files, folders and processes.

*Python standard library* · used by **41** files of this project · [[06 - Concepts/Concepts index|all concepts]] · Home: [[00 - MAIN INFO]]

## What it is
The `os` module talks to the operating system about files, folders and processes. `os.path` builds and checks file paths. The project uses it to create folders, walk through a folder tree, open a file with its default program, test whether a path exists, expand `~` to your user folder, and remove temporary files.

**Absolute and relative paths.** `C:\Users\me\a.txt` is absolute; `a.txt` is relative to the folder the program was started in. `os.path.abspath` turns a relative path into an absolute one, so the functions can return an unambiguous result.

**`os.path.join`** glues path parts with the right separator for the system, instead of writing `\` by hand.

**`os.startfile(path)`** is Windows-only: it opens a file, folder or address with the program Windows associates with it, exactly like double-clicking.

**`os.walk(folder)`** visits a folder and all folders inside it, giving `(folder, subfolders, files)` each time; `search_file` uses it.

**`os._exit(code)`** ends the whole program at once without cleanup; only the kill switch uses it.

## A small example
```python
import os

folder = os.path.join(os.path.expanduser("~"), "Documents")   # C:\Users\me\Documents
print(os.path.isdir(folder))                                   # True / False
for path, dirs, files in os.walk(folder):
    print(path, len(files))                                    # every folder and its file count
```

## Key things to know
| Function | Meaning |
|---|---|
| `os.path.abspath(p)` | Full path of `p`. |
| `os.path.join(a, b)` | Join path parts. |
| `os.path.exists / isfile / isdir` | Does it exist / is it a file / is it a folder. |
| `os.makedirs(p, exist_ok=True)` | Create a folder and any missing parents. |
| `os.walk(p)` | Visit a folder tree. |
| `os.remove / rmdir` | Delete a file / an empty folder. |
| `os.startfile(p)` | Open with the default program (Windows). |

## Common mistakes and limits
- Paths with spaces are fine when passed as one Python string; trouble starts only when they are glued into a command line.
- Deleting with `os.remove` is permanent; the project's `delete_file` uses the Recycle Bin instead.

## How this project uses it
This idea is used all over the project, so the files are listed by folder. Each file's own note explains exactly how it uses it, with the real lines of code.

- **screen:** [[screen/find_text|find_text.py]], [[screen/read_text|read_text.py]], [[screen/wait_for_text|wait_for_text.py]]
- **apps:** [[apps/kill|kill.py]], [[apps/launch|launch.py]], [[apps/open_file|open_file.py]], [[apps/open_folder|open_folder.py]]
- **browser:** [[browser/click_element|click_element.py]], [[browser/close_tab|close_tab.py]], [[browser/goto_url|goto_url.py]], [[browser/new_tab|new_tab.py]], [[browser/read_page_text|read_page_text.py]], [[browser/start_browser|start_browser.py]], [[browser/stop_browser|stop_browser.py]], [[browser/switch_tab|switch_tab.py]], [[browser/type_in_element|type_in_element.py]], [[browser/wait_for_element|wait_for_element.py]]
- **system:** [[system/bluetooth_control|bluetooth_control.py]], [[system/screenshot_save|screenshot_save.py]], [[system/wifi_control|wifi_control.py]]
- **files:** [[files/copy_file|copy_file.py]], [[files/create_file|create_file.py]], [[files/create_folder|create_folder.py]], [[files/delete_file|delete_file.py]], [[files/move_file|move_file.py]], [[files/read_file|read_file.py]], [[files/rename_file|rename_file.py]], [[files/search_file|search_file.py]], [[files/write_file|write_file.py]]
- **control:** [[control/action_log|action_log.py]], [[control/kill_switch|kill_switch.py]], [[control/wait_until|wait_until.py]]
- **tests:** [[tests/conftest|conftest.py]], [[tests/test_apps|test_apps.py]], [[tests/test_control|test_control.py]], [[tests/test_files|test_files.py]], [[tests/test_pc_control|test_pc_control.py]], [[tests/test_system|test_system.py]], [[tests/test_ui_control|test_ui_control.py]]
- **other:** [[05 - Other files and folders/hello.py|hello.py]], [[04 - pc_control/pc_control|pc_control.py]]

## Related concepts
[[06 - Concepts/shutil|shutil]] · [[06 - Concepts/tempfile|tempfile (temporary folders)]] · [[06 - Concepts/send2trash|send2trash (the Recycle Bin)]]

## Where to learn more
Python documentation: `os` and `os.path`. (Search for that name; the official documentation is the reference.)
