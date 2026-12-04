---
title: "Concepts index"
type: "overview"
tags:
  - "voice-pc-assistant"
  - "concept"
  - "index"
---
# Concepts index

> A plain-language note for every tool, library and Windows idea that the code relies on. Every code, test and experiment note also has a **Concepts explained** section that says exactly how that file uses them.

Total: **45 concepts** · Home: [[00 - MAIN INFO]]

## Python built-in tools

| Concept | What it is | Files |
|---|---|---|
| [[06 - Concepts/ctypes\|ctypes (calling Windows from Python)]] | `ctypes` lets Python call functions that live in Windows' own system libraries (DLL files such as `user32.dll`) without installing anything. | 43 |
| [[06 - Concepts/Decorators\|decorators (functools.wraps)]] | A \*decorator\* is a function that takes another function and returns a new one that does extra work around it. | 1 |
| [[06 - Concepts/difflib\|difflib (similar-text matching)]] | `difflib` measures how similar two pieces of text are. | 3 |
| [[06 - Concepts/fnmatch\|fnmatch (wildcards)]] | `fnmatch` matches a file name against a wildcard pattern like the ones used in the command line: `*` means any characters, `?` means one character, `[abc]` means one of those characters. | 1 |
| [[06 - Concepts/importlib and ast\|importlib and ast (loading and reading Python files)]] | `importlib` can load a Python file \*by its path\* under a name you choose, and `ast` can read a Python file's structure \*without running it\*. `pc_control.py` uses `importlib` to load each of the 90 ... | 3 |
| [[06 - Concepts/json\|json]] | JSON is a simple text format for data: `{"name": "x", "list": [1, 2]}`. | 4 |
| [[06 - Concepts/os module and paths\|os and os.path (files and folders)]] | The `os` module talks to the operating system about files, folders and processes. | 41 |
| [[06 - Concepts/Regular expressions (re)\|re (regular expressions)]] | A regular expression is a compact pattern that describes text. | 2 |
| [[06 - Concepts/shutil\|shutil]] | `shutil` copies and moves files and whole folders. | 2 |
| [[06 - Concepts/subprocess\|subprocess]] | `subprocess` is the Python module for starting another program from your own program. | 20 |
| [[06 - Concepts/tempfile\|tempfile (temporary folders)]] | `tempfile.mkdtemp()` creates a brand-new, uniquely named empty folder in Windows' temporary area and returns its path. | 5 |
| [[06 - Concepts/threading\|threading]] | A \*thread\* is a second line of execution inside the same program. | 6 |
| [[06 - Concepts/time - pausing and polling\|time: pausing and polling]] | `time.sleep(seconds)` pauses the program, and `time.time()` reads the clock. | 41 |
| [[06 - Concepts/tkinter\|tkinter (the test windows)]] | `tkinter` is Python's built-in toolkit for simple windows. | 2 |
| [[06 - Concepts/try except finally\|try / except / finally]] | `try` runs code that might fail. `except` catches a failure, and `finally` is a block that runs no matter what - whether the code succeeded, failed or returned early. | 41 |
| [[06 - Concepts/urllib\|urllib (talking to a local web address)]] | `urllib.request.urlopen(address)` fetches a web address and `urllib.parse.quote_plus(text)` makes text safe to put inside an address. | 4 |
| [[06 - Concepts/webbrowser\|webbrowser]] | `webbrowser.open(url)` asks Windows to open an address in your default browser, in a new tab or window, and returns `True` if it could. | 6 |

## Windows

| Concept | What it is | Files |
|---|---|---|
| [[06 - Concepts/Batch files\|Batch files (.bat)]] | A batch file is a plain text file of Windows command-line commands. | 2 |
| [[06 - Concepts/Hotkeys and message loop\|Global hotkeys and the message loop]] | Windows delivers events to a program as messages in a queue. | 2 |
| [[06 - Concepts/Keyboard events\|Keyboard events (keybd_event and virtual-key codes)]] | `keybd_event(vk, scan, flags, extra)` tells Windows that a keyboard key went down or up. | 13 |
| [[06 - Concepts/Mouse events\|Mouse events (mouse_event)]] | `mouse_event` tells Windows that something happened with the mouse: a button went down, a button went up, or the wheel turned. | 8 |
| [[06 - Concepts/OCR (Windows built-in)\|OCR with the Windows built-in engine]] | OCR (optical character recognition) means reading text from a picture. | 3 |
| [[06 - Concepts/Power commands\|Power commands: lock, sleep, shutdown, restart]] | Four different Windows mechanisms are used. | 6 |
| [[06 - Concepts/Screen coordinates and DPI\|Screen coordinates and display scaling (DPI)]] | Positions on the screen are counted in pixels from the top-left corner: x grows to the right, y grows down. | 26 |
| [[06 - Concepts/Start menu apps (Get-StartApps)\|The Start menu app list (Get-StartApps and AppID)]] | Windows keeps a list of the apps in the Start menu. | 3 |
| [[06 - Concepts/Wi-Fi and Bluetooth radios\|Radios: Wi-Fi and Bluetooth (Windows Runtime)]] | Windows treats Wi-Fi and Bluetooth as \*radios\*. The Windows Runtime class `Windows.Devices.Radios.Radio` can list them (`GetRadiosAsync`), tell their `Kind` (`WiFi`, `Bluetooth` ...) and `State` ... | 2 |
| [[06 - Concepts/Windows and handles\|Windows, handles and window states]] | Every window on the PC has a number called a handle (`hwnd`). | 12 |
| [[06 - Concepts/Windows API\|The Windows API (user32, kernel32, gdi32 ...)]] | The \*Windows API\* (also called Win32) is the set of thousands of functions Windows offers to programs: open windows, read keys, draw pixels, query processes, change power state. | 43 |
| [[06 - Concepts/Windows clipboard\|The Windows clipboard]] | The clipboard is a place Windows keeps for copy and paste. | 6 |
| [[06 - Concepts/Windows PowerShell\|Windows PowerShell]] | Windows PowerShell is the command-line program (`powershell.exe`) that ships with Windows. | 13 |
| [[06 - Concepts/WMI brightness\|WMI (reading and setting screen brightness)]] | WMI (Windows Management Instrumentation, called through the PowerShell cmdlets `Get-CimInstance` / `Invoke-CimMethod`) is a Windows service that exposes hardware and system settings as named classes. | 1 |

## Third-party libraries

| Concept | What it is | Files |
|---|---|---|
| [[06 - Concepts/OpenCV and NumPy\|OpenCV and NumPy (finding a picture on the screen)]] | `find_image` searches the screen for a small picture (an icon or a button) using OpenCV's \*template matching\*. The screen and the template are turned into arrays of numbers by NumPy; ... | 2 |
| [[06 - Concepts/Pillow\|Pillow (images and screenshots)]] | Pillow is the Python imaging library (imported as `PIL`). | 9 |
| [[06 - Concepts/Playwright and CDP\|Playwright and the browser debugging port]] | Playwright controls a web browser like a person: open an address, click something by its text, type into a box, wait for an element, read the page text, switch tabs. | 10 |
| [[06 - Concepts/psutil\|psutil (processes and battery)]] | `psutil` reads information about running processes and the hardware. | 5 |
| [[06 - Concepts/pycaw\|pycaw (speaker volume and mute)]] | `pycaw` is a Python wrapper for the Windows Core Audio interface, which is built on COM (Component Object Model, Windows' way for programs to expose objects). | 3 |
| [[06 - Concepts/pytest\|pytest (the test framework)]] | pytest finds every function whose name starts with `test_` and runs it; a test passes if it finishes without a failed `assert` or an unexpected error. | 14 |
| [[06 - Concepts/pywin32\|pywin32 (win32gui)]] | `pywin32` is a Python wrapper around many Windows functions. | 1 |
| [[06 - Concepts/pywinauto and UI Automation\|pywinauto and UI Automation (pressing buttons by name)]] | Clicking at fixed pixel positions breaks as soon as a window moves. | 10 |
| [[06 - Concepts/send2trash\|send2trash (the Recycle Bin)]] | `send2trash(path)` moves a file or folder to the Recycle Bin instead of erasing it, so the user can restore it. | 1 |

## Programming and testing ideas

| Concept | What it is | Files |
|---|---|---|
| [[06 - Concepts/Fakes spies monkeypatch\|Fakes, spies and monkeypatching]] | Some actions are too dangerous or disturbing to run for real in a test (lock the PC, shut down, switch Wi-Fi off, press keys in someone else's window). | 11 |
| [[06 - Concepts/Input validation\|Input validation]] | \*Check first, act second.\* Before a function presses a key, moves the cursor, deletes a file or starts a program, it checks that every argument makes sense. | 71 |
| [[06 - Concepts/Smoothstep movement\|Smooth movement (the smoothstep curve)]] | A human hand does not move at constant speed: it starts slowly, is fastest in the middle and slows down at the end. | 2 |
| [[06 - Concepts/Standalone file and demo guard\|The standalone file and its demo guard]] | Every project file ends with `if __name__ == "__main__":` followed by a small demo. | 91 |
| [[06 - Concepts/Unicode and UTF-16\|Unicode and UTF-16]] | Python text is \*Unicode\*: every letter of every language has a number. | 5 |
