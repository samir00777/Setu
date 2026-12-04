---
title: "MAIN INFO"
aliases:
  - "Home"
  - "Main"
  - "Index"
type: "home"
updated: "2026-12-02"
tags:
  - "voice-pc-assistant"
  - "home"
---
# Voice-Controlled PC Assistant - MAIN INFO

> An offline, voice-controlled assistant for a Windows PC, like *Siri for Windows*: you say or type "open YouTube" and the PC does it - whether YouTube is an app, a website or not open yet. This vault is the complete, file-by-file record of the project.

Project folder: `C:\Users\samir\OneDrive\Desktop\BBT\Voice-Controlled PC Assistant` · Last updated: 2026-12-02

> [!important] The offline rule
> Every calculation, prediction and decision happens on this PC. No API, cloud AI or network tool is used to think or to build the steps. The internet is used only by the website or app being operated.

## Quick facts

| Item | Value |
|---|---|
| Built so far | the execution layer (the "hands and eyes"): 90 standalone files in 11 folders + [[04 - pc_control/pc_control]] |
| Actions available | 130 |
| Tests | 1,156 in 14 files |
| Language / platform | Python 3.11 on Windows 11 |
| Not built yet | voice input, spoken replies, the local language-model planner, the typed-command overlay, the installer (the proposal's Phases 1-4) |

## Start here

1. [[02 - Overview/How to use this vault]] - how to open and read this vault
2. [[01 - Proposal/1 - Executive summary]] - what the project is for
3. [[02 - Overview/Execution layer - what has been built]] - what exists now
4. [[02 - Overview/Project structure]] - every folder and file
5. [[04 - pc_control/open_app]] - the "open YouTube" feature
6. The folder notes below - how each group of files works

## 01 - Proposal
- [[01 - Proposal/1 - Executive summary|Executive summary]]
- [[01 - Proposal/2 - Core use case - Open YouTube|Core use case - Open YouTube]]
- [[01 - Proposal/3 - Real-world problems and solutions|Real-world problems and solutions]]
- [[01 - Proposal/4 - Making it work for all apps and websites|Making it work for all apps and websites]]
- [[01 - Proposal/5 - Architecture and tech stack|Architecture and tech stack]]
- [[01 - Proposal/6 - Security, privacy and safety|Security, privacy and safety]]
- [[01 - Proposal/7 - Roadmap and success metrics|Roadmap and success metrics]]
- [[01 - Proposal/8 - Risks and the ask|Risks and the ask]]

## 02 - Overview
- [[02 - Overview/Execution layer - what has been built]]
- [[02 - Overview/Project structure]]
- [[02 - Overview/How to run]]
- [[02 - Overview/Known limits and next steps]]
- [[02 - Overview/Tests overview]]
- [[02 - Overview/Bugs found and fixed]]
- [[02 - Overview/Glossary]]
- [[02 - Overview/How to use this vault]]
- [[02 - Overview/Change log]]

## 03 - Folder overviews and every file

The project has 11 code folders. Each has an overview note and one note per file (the notes sit in a vault folder with the same name as the project folder).

### mouse

[[03 - Folder overviews/Folder - mouse|Folder overview]] · 5 files

| File | What it does |
|---|---|
| [[mouse/move\|move.py]] | Moves the cursor to a point, instantly or smoothly, and reports where the cursor is. |
| [[mouse/click\|click.py]] | Left, double, right and middle click at the current position or at a given point. |
| [[mouse/drag\|drag.py]] | Press at one point, drag to another and release - for moving windows, selecting text, sliders and drawing. |
| [[mouse/hold_release\|hold_release.py]] | Presses a mouse button and keeps it held (hold), or lets it go (release) - the two halves of a click. |
| [[mouse/scroll\|scroll.py]] | Scrolls up, down, left or right with the mouse wheel. |

### keyboard

[[03 - Folder overviews/Folder - keyboard|Folder overview]] · 7 files

| File | What it does |
|---|---|
| [[keyboard/type_text\|type_text.py]] | Types text into the focused window key by key, like a person. |
| [[keyboard/paste_text\|paste_text.py]] | Puts text on the clipboard and pastes it with Ctrl+V - instant, and works for any language or emoji. |
| [[keyboard/press_key\|press_key.py]] | Presses and releases one key: Enter, Esc, Tab, F1-F12, arrows, letters, digits, symbols. |
| [[keyboard/hotkey\|hotkey.py]] | Presses key combinations such as Ctrl+C, Alt+Tab, Win+D or Ctrl+Shift+Esc. |
| [[keyboard/hold_key\|hold_key.py]] | Presses a key and keeps it held down (for example Shift) until release_key.py lets go. |
| [[keyboard/release_key\|release_key.py]] | Releases a key that hold_key is holding down - also the cure if a key ever feels stuck. |
| [[keyboard/media_keys\|media_keys.py]] | Volume and media keys: volume up/down/mute, play/pause, next, previous, stop. |

### screen

[[03 - Folder overviews/Folder - screen|Folder overview]] · 8 files

| File | What it does |
|---|---|
| [[screen/get_screen_size\|get_screen_size.py]] | Screen resolution and the layout of all monitors. |
| [[screen/screenshot\|screenshot.py]] | Captures the whole desktop, one monitor or a region and returns a Pillow image (optionally saving it). |
| [[screen/get_pixel_color\|get_pixel_color.py]] | Reads the colour of one pixel on the screen. |
| [[screen/read_text\|read_text.py]] | OCR: reads the text on the screen and tells where every word is. |
| [[screen/find_text\|find_text.py]] | Finds a word or phrase on the screen and returns the spot to click. |
| [[screen/find_image\|find_image.py]] | Finds an icon or button picture on the screen. |
| [[screen/wait_for_text\|wait_for_text.py]] | Waits until a word or phrase appears on the screen. |
| [[screen/wait_for_image\|wait_for_image.py]] | Waits until a picture appears on the screen. |

### window

[[03 - Folder overviews/Folder - window|Folder overview]] · 11 files

| File | What it does |
|---|---|
| [[window/list_windows\|list_windows.py]] | Lists every open window that has a title, with program, position, size and state. |
| [[window/find_window\|find_window.py]] | Finds a window by part of its title (any case) or by handle number. |
| [[window/focus_window\|focus_window.py]] | Brings a window to the front and gives it the keyboard focus. |
| [[window/minimize_window\|minimize_window.py]] | Minimizes a window to the taskbar. |
| [[window/maximize_window\|maximize_window.py]] | Maximizes a window so it fills the screen. |
| [[window/restore_window\|restore_window.py]] | Brings a minimized window back, or shrinks a maximized window to normal size. |
| [[window/close_window\|close_window.py]] | Closes a window politely, like clicking its X button. |
| [[window/move_window\|move_window.py]] | Moves a window so its top-left corner is at (x, y). |
| [[window/resize_window\|resize_window.py]] | Sets the width and height of a window in pixels. |
| [[window/get_active_window\|get_active_window.py]] | Tells which window has the keyboard focus right now. |
| [[window/wait_for_window\|wait_for_window.py]] | Waits until a window with a given title opens. |

### ui_control

[[03 - Folder overviews/Folder - ui_control|Folder overview]] · 9 files

| File | What it does |
|---|---|
| [[ui_control/list_controls\|list_controls.py]] | Lists every button, text box, menu and tab in a window - the first thing to run for an app you have never automated. |
| [[ui_control/click_control\|click_control.py]] | Presses a named button, or clicks any control, inside a window. |
| [[ui_control/set_text\|set_text.py]] | Fills a text box, replacing what was in it. |
| [[ui_control/get_text\|get_text.py]] | Reads the text of a control: a label, a text box, a button. |
| [[ui_control/select_item\|select_item.py]] | Chooses an item in a dropdown, list or tab strip. |
| [[ui_control/check_control\|check_control.py]] | Ticks a checkbox or switches a toggle on, and reads its state. |
| [[ui_control/uncheck_control\|uncheck_control.py]] | Unticks a checkbox or switches a toggle off. |
| [[ui_control/expand_control\|expand_control.py]] | Opens (expands) or closes (collapses) a dropdown, menu or tree item. |
| [[ui_control/wait_for_control\|wait_for_control.py]] | Waits until a control exists in a window. |

### apps

[[03 - Folder overviews/Folder - apps|Folder overview]] · 8 files

| File | What it does |
|---|---|
| [[apps/scan_apps\|scan_apps.py]] | Builds the list of installed apps (the 'app index'). |
| [[apps/find_app\|find_app.py]] | Finds an installed app by name, even if the name is spelled a little differently. |
| [[apps/launch\|launch.py]] | Starts an app by name, or opens a program path. |
| [[apps/is_running\|is_running.py]] | Checks whether an app is already running. |
| [[apps/kill\|kill.py]] | Force-closes a program by its process name. |
| [[apps/open_file\|open_file.py]] | Opens a file with the program Windows uses for that file type. |
| [[apps/open_folder\|open_folder.py]] | Opens a folder in File Explorer. |
| [[apps/open_url\|open_url.py]] | Opens a web address in the default browser. |

### browser

[[03 - Folder overviews/Folder - browser|Folder overview]] · 11 files

| File | What it does |
|---|---|
| [[browser/start_browser\|start_browser.py]] | Starts the assistant's own browser that the other browser files control. |
| [[browser/stop_browser\|stop_browser.py]] | Closes the assistant's browser. Logins stay saved in the profile folder. |
| [[browser/open_default_browser\|open_default_browser.py]] | Opens a web address in your normal default browser - the fallback when an app is not installed. |
| [[browser/goto_url\|goto_url.py]] | Opens an address in the current tab of the assistant's browser and returns the page title. |
| [[browser/click_element\|click_element.py]] | Clicks something on the web page, by visible text or by CSS selector. |
| [[browser/type_in_element\|type_in_element.py]] | Types into a box on the web page. |
| [[browser/wait_for_element\|wait_for_element.py]] | Waits until something becomes visible on the web page. |
| [[browser/new_tab\|new_tab.py]] | Opens a new tab (optionally with an address) and makes it the active one. |
| [[browser/close_tab\|close_tab.py]] | Closes a tab. |
| [[browser/switch_tab\|switch_tab.py]] | Lists the open tabs and switches to another one. |
| [[browser/read_page_text\|read_page_text.py]] | Reads the visible text of the current page, or of one part of it. |

### clipboard

[[03 - Folder overviews/Folder - clipboard|Folder overview]] · 4 files

| File | What it does |
|---|---|
| [[clipboard/get_clipboard\|get_clipboard.py]] | Reads the text on the clipboard. |
| [[clipboard/set_clipboard\|set_clipboard.py]] | Puts text on the clipboard. |
| [[clipboard/copy_selection\|copy_selection.py]] | Copies whatever is selected in the front window and returns it as text. |
| [[clipboard/paste\|paste.py]] | Pastes the clipboard into the front window. |

### system

[[03 - Folder overviews/Folder - system|Folder overview]] · 12 files

| File | What it does |
|---|---|
| [[system/get_volume\|get_volume.py]] | Reads the speaker volume (0-100). |
| [[system/set_volume\|set_volume.py]] | Sets or changes the speaker volume. |
| [[system/mute_volume\|mute_volume.py]] | Mutes, unmutes, toggles or checks the speakers. |
| [[system/brightness_control\|brightness_control.py]] | Reads or sets the screen brightness (0-100) on laptop screens and monitors that support it. |
| [[system/lock_pc\|lock_pc.py]] | Locks the computer (like Win+L). |
| [[system/sleep_pc\|sleep_pc.py]] | Puts the computer to sleep. |
| [[system/shutdown_pc\|shutdown_pc.py]] | Shuts the computer down after a delay, and cancels it. |
| [[system/restart_pc\|restart_pc.py]] | Restarts the computer after a delay, and cancels it. |
| [[system/wifi_control\|wifi_control.py]] | Turns Wi-Fi on or off, or checks it. |
| [[system/bluetooth_control\|bluetooth_control.py]] | Turns Bluetooth on or off, or checks it. |
| [[system/battery_status\|battery_status.py]] | Battery level and charging state. |
| [[system/screenshot_save\|screenshot_save.py]] | Takes a screenshot and saves it as a PNG file. |

### files

[[03 - Folder overviews/Folder - files|Folder overview]] · 9 files

| File | What it does |
|---|---|
| [[files/search_file\|search_file.py]] | Finds files or folders by name. |
| [[files/create_file\|create_file.py]] | Creates a new file, optionally with text in it. |
| [[files/create_folder\|create_folder.py]] | Creates a folder and any missing parent folders. |
| [[files/move_file\|move_file.py]] | Moves a file or folder to another place. |
| [[files/copy_file\|copy_file.py]] | Copies a file or a whole folder. |
| [[files/rename_file\|rename_file.py]] | Renames a file or folder; it stays in the same place. |
| [[files/delete_file\|delete_file.py]] | Deletes a file or folder by sending it to the Recycle Bin. |
| [[files/read_file\|read_file.py]] | Reads a text file. |
| [[files/write_file\|write_file.py]] | Writes text to a file: replace it, or add to the end. |

### control

[[03 - Folder overviews/Folder - control|Folder overview]] · 6 files

| File | What it does |
|---|---|
| [[control/wait\|wait.py]] | Pauses for a number of seconds. |
| [[control/wait_until\|wait_until.py]] | Keeps checking a condition until it becomes true. |
| [[control/retry\|retry.py]] | Runs an action again if it fails. |
| [[control/kill_switch\|kill_switch.py]] | A global hotkey (default Ctrl+Alt+Esc) that stops everything at once. |
| [[control/action_log\|action_log.py]] | Records every action and its result in a log file. |
| [[control/safe_mode\|safe_mode.py]] | Asks for confirmation before dangerous actions. |

## 04 - pc_control
- [[04 - pc_control/pc_control]] - the one connecting file
- [[04 - pc_control/open_app]] - the decision chain
- [[04 - pc_control/run]] - the guarded way

## Tests
- [[tests/conftest|conftest.py]] - shared tools
- [[tests/test_open_app|test_open_app.py]] - 120 tests
- [[tests/test_mouse|test_mouse.py]] - 72 tests
- [[tests/test_keyboard|test_keyboard.py]] - 112 tests
- [[tests/test_screen|test_screen.py]] - 96 tests
- [[tests/test_window|test_window.py]] - 83 tests
- [[tests/test_ui_control|test_ui_control.py]] - 56 tests
- [[tests/test_apps|test_apps.py]] - 143 tests
- [[tests/test_browser|test_browser.py]] - 76 tests
- [[tests/test_clipboard|test_clipboard.py]] - 47 tests
- [[tests/test_system|test_system.py]] - 123 tests
- [[tests/test_files|test_files.py]] - 97 tests
- [[tests/test_control|test_control.py]] - 97 tests
- [[tests/test_pc_control|test_pc_control.py]] - 34 tests

## 05 - Other files and folders
- [[05 - Other files and folders/1All_Info vault]] - This Obsidian vault
- [[05 - Other files and folders/AppointmentPilot AI - Project Summary]] - A separate document; not part of this project
- [[05 - Other files and folders/PROJECT_DOC]] - The first requirements document (Word)
- [[05 - Other files and folders/PROJECT_DOC]] - The first requirements document (Markdown)
- [[05 - Other files and folders/Complete Project Document]] - The Word document this vault was split from
- [[05 - Other files and folders/data folder]] - Your own data; empty for now. Optional websites.json
- [[05 - Other files and folders/hello.py]] - Earlier experiment: creates and runs open_yt.bat
- [[05 - Other files and folders/hello2.py]] - Earlier experiment: smooth cursor move between display corners
- [[05 - Other files and folders/hello3.py]] - Earlier experiment: click the taskbar Start button
- [[05 - Other files and folders/open_yt.bat]] - Batch file that opens YouTube
- [[05 - Other files and folders/pytest.ini]] - Test settings
- [[05 - Other files and folders/screenshot_demo.png]] - Output of the screenshot demo

<!-- concepts-main:start -->
## 06 - Concepts
Plain-language explanations of every tool, library and Windows idea the code relies on - for example `subprocess`, `ctypes`, UI Automation or Playwright. Every code note also has a **Concepts explained** section that says exactly how that file uses them.

- [[06 - Concepts/Concepts index]] - the full list
- **Python built-in tools:** [[06 - Concepts/ctypes|ctypes]], [[06 - Concepts/Decorators|Decorators]], [[06 - Concepts/difflib|difflib]], [[06 - Concepts/fnmatch|fnmatch]], [[06 - Concepts/importlib and ast|importlib and ast]], [[06 - Concepts/json|json]], [[06 - Concepts/os module and paths|os module and paths]], [[06 - Concepts/Regular expressions (re)|Regular expressions (re)]], [[06 - Concepts/shutil|shutil]], [[06 - Concepts/subprocess|subprocess]], [[06 - Concepts/tempfile|tempfile]], [[06 - Concepts/threading|threading]], [[06 - Concepts/time - pausing and polling|time - pausing and polling]], [[06 - Concepts/tkinter|tkinter]], [[06 - Concepts/try except finally|try except finally]], [[06 - Concepts/urllib|urllib]], [[06 - Concepts/webbrowser|webbrowser]]
- **Windows:** [[06 - Concepts/Batch files|Batch files]], [[06 - Concepts/Hotkeys and message loop|Hotkeys and message loop]], [[06 - Concepts/Keyboard events|Keyboard events]], [[06 - Concepts/Mouse events|Mouse events]], [[06 - Concepts/OCR (Windows built-in)|OCR (Windows built-in)]], [[06 - Concepts/Power commands|Power commands]], [[06 - Concepts/Screen coordinates and DPI|Screen coordinates and DPI]], [[06 - Concepts/Start menu apps (Get-StartApps)|Start menu apps (Get-StartApps)]], [[06 - Concepts/Wi-Fi and Bluetooth radios|Wi-Fi and Bluetooth radios]], [[06 - Concepts/Windows and handles|Windows and handles]], [[06 - Concepts/Windows API|Windows API]], [[06 - Concepts/Windows clipboard|Windows clipboard]], [[06 - Concepts/Windows PowerShell|Windows PowerShell]], [[06 - Concepts/WMI brightness|WMI brightness]]
- **Third-party libraries:** [[06 - Concepts/OpenCV and NumPy|OpenCV and NumPy]], [[06 - Concepts/Pillow|Pillow]], [[06 - Concepts/Playwright and CDP|Playwright and CDP]], [[06 - Concepts/psutil|psutil]], [[06 - Concepts/pycaw|pycaw]], [[06 - Concepts/pytest|pytest]], [[06 - Concepts/pywin32|pywin32]], [[06 - Concepts/pywinauto and UI Automation|pywinauto and UI Automation]], [[06 - Concepts/send2trash|send2trash]]
- **Programming and testing ideas:** [[06 - Concepts/Fakes spies monkeypatch|Fakes spies monkeypatch]], [[06 - Concepts/Input validation|Input validation]], [[06 - Concepts/Smoothstep movement|Smoothstep movement]], [[06 - Concepts/Standalone file and demo guard|Standalone file and demo guard]], [[06 - Concepts/Unicode and UTF-16|Unicode and UTF-16]]
<!-- concepts-main:end -->

## Reference
- [[02 - Overview/Glossary]]
- [[02 - Overview/Change log]]
- [[02 - Overview/Bugs found and fixed]]
