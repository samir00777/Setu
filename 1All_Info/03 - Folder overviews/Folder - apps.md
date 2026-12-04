---
title: "Folder - apps"
aliases:
  - "apps folder"
type: "folder-overview"
project-folder: "apps"
files: 8
lines: 356
tags:
  - "voice-pc-assistant"
  - "folder-overview"
  - "folder/apps"
---
# Folder: apps

> apps - find, start, check and stop programs

Project path `apps/` · 8 standalone files · 356 lines of code in total.

## The idea
Opening an app by name needs an index of what is installed. Windows keeps one in the Start menu, and the PowerShell command Get-StartApps lists it, including Microsoft Store apps. Every entry has a name and an AppID, and Windows can start any of them with `explorer.exe shell:AppsFolder\<AppID>`. The files below build on this: scan, fuzzy-find, launch, check whether it is already running, and stop it.

## Files in this folder
| File                                 | Functions                         | What it does                                                                      |
| ------------------------------------ | --------------------------------- | --------------------------------------------------------------------------------- |
| [[apps/scan_apps\|scan_apps.py]]     | `scan_apps`                       | Builds the list of installed apps (the 'app index').                              |
| [[apps/find_app\|find_app.py]]       | `find_app`, `normalize`           | Finds an installed app by name, even if the name is spelled a little differently. |
| [[apps/launch\|launch.py]]           | `launch`                          | Starts an app by name, or opens a program path.                                   |
| [[apps/is_running\|is_running.py]]   | `is_running`, `running_processes` | Checks whether an app is already running.                                         |
| [[apps/kill\|kill.py]]               | `kill`                            | Force-closes a program by its process name.                                       |
| [[apps/open_file\|open_file.py]]     | `open_file`                       | Opens a file with the program Windows uses for that file type.                    |
| [[apps/open_folder\|open_folder.py]] | `open_folder`                     | Opens a folder in File Explorer.                                                  |
| [[apps/open_url\|open_url.py]]       | `open_url`                        | Opens a web address in the default browser.                                       |

## Names in pc_control.py
| Direct call | Guarded call |
|---|---|
| `pc.apps.scan_apps(...)` | `pc.run("apps.scan_apps", ...)` |
| `pc.apps.find_app(...)` | `pc.run("apps.find_app", ...)` |
| `pc.apps.launch(...)` | `pc.run("apps.launch", ...)` |
| `pc.apps.is_running(...)` | `pc.run("apps.is_running", ...)` |
| `pc.apps.running_processes(...)` | `pc.run("apps.running_processes", ...)` |
| `pc.apps.kill(...)` | `pc.run("apps.kill", ...)` |
| `pc.apps.open_file(...)` | `pc.run("apps.open_file", ...)` |
| `pc.apps.open_folder(...)` | `pc.run("apps.open_folder", ...)` |
| `pc.apps.open_url(...)` | `pc.run("apps.open_url", ...)` |

## What this folder is built on
- **Windows functions:** `EnumWindows`, `GetWindowTextW`, `IsWindowVisible`
- **Third-party libraries:** `psutil`

## Tests
[[tests/test_apps|test_apps.py]] · registry checks in [[tests/test_pc_control]].
<!-- concepts-folder:start -->
## Concepts used in this folder
- [[06 - Concepts/subprocess|subprocess]]
- [[06 - Concepts/Windows PowerShell|Windows PowerShell]]
- [[06 - Concepts/Start menu apps (Get-StartApps)|The Start menu app list (Get-StartApps and AppID)]]
- [[06 - Concepts/psutil|psutil (processes and battery)]]
- [[06 - Concepts/Windows and handles|Windows, handles and window states]]
- [[06 - Concepts/webbrowser|webbrowser]]
- [[06 - Concepts/difflib|difflib (similar-text matching)]]
- [[06 - Concepts/Windows API|The Windows API (user32, kernel32, gdi32 ...)]]
- [[06 - Concepts/ctypes|ctypes (calling Windows from Python)]]
- [[06 - Concepts/os module and paths|os and os.path (files and folders)]]
- [[06 - Concepts/Input validation|Input validation]]
- [[06 - Concepts/Standalone file and demo guard|The standalone file and its demo guard]]

Each file's note explains how it uses them, with the real lines of code.
<!-- concepts-folder:end -->


Home: [[00 - MAIN INFO]] · How the files connect: [[04 - pc_control/pc_control]]
