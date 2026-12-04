---
title: "Execution layer - what has been built"
type: "overview"
tags:
  - "voice-pc-assistant"
  - "overview"
---
# Execution layer - what has been built

> The first build is only the execution layer: the "hands and eyes" of the assistant. It has no speech, no AI and no decision logic. Each part is one small Python file that takes a plain command such as `pc.mouse.click(500, 300)` and carries it out. Voice and the planner come later and simply call these parts.

## Offline rule
> [!important] Every calculation, prediction and decision happens on this PC. No API, cloud AI or network tool is used to think or to build the steps. The internet is used only by the website or app being operated (for example YouTube loading in the browser), exactly as if a person were using the mouse and keyboard.

## At a glance

| Item | Summary |
|---|---|
| Folders | 11 (mouse, keyboard, screen, window, ui_control, apps, browser, clipboard, system, files, control) |
| Standalone files | 90 - each runs alone with `python file.py`, uses only functions (no classes) and imports no other project file |
| Connecting file | [[04 - pc_control/pc_control]] - one import gives 130 actions, the smart `open_app` workflow and the guarded `run()` wrapper |
| Tests | 1,156 tests in 14 files under `tests/` - see [[02 - Overview/Tests overview]] |
| Network use | none for thinking; web pages use the user's own internet when the browser opens them |
| Platform | Windows 11, Python 3.11; libraries already installed: pywinauto, psutil, pycaw, playwright, pillow, numpy, opencv-python, send2trash, pytest |

## The 11 folders

| Folder | Files | What it does | Built on |
|---|---|---|---|
| [[03 - Folder overviews/Folder - mouse\|mouse]] | 5 | move, click, double/right/middle click, drag, scroll, hold/release | Windows API through ctypes |
| [[03 - Folder overviews/Folder - keyboard\|keyboard]] | 7 | type text, paste text, press a key, shortcuts, hold/release, media keys | Windows API through ctypes |
| [[03 - Folder overviews/Folder - screen\|screen]] | 8 | screen size, screenshot, pixel colour, OCR, find text, find image, wait for them | Pillow, OpenCV, built-in Windows OCR |
| [[03 - Folder overviews/Folder - window\|window]] | 11 | list, find, focus, minimize, maximize, restore, close, move, resize, wait | Win32 API through ctypes |
| [[03 - Folder overviews/Folder - ui_control\|ui_control]] | 9 | list controls, click a named button, set/get text, select, check, expand, wait | pywinauto (UI Automation) |
| [[03 - Folder overviews/Folder - apps\|apps]] | 8 | scan installed apps, fuzzy find, launch, is running, kill, open file/folder/url | PowerShell Get-StartApps, psutil |
| [[03 - Folder overviews/Folder - browser\|browser]] | 11 | start browser, go to address, click, type, wait, tabs, read page text | Playwright over the debugging port |
| [[03 - Folder overviews/Folder - clipboard\|clipboard]] | 4 | read, write, copy the selection, paste | Windows clipboard API |
| [[03 - Folder overviews/Folder - system\|system]] | 12 | volume, mute, brightness, lock, sleep, shutdown, restart, Wi-Fi, Bluetooth, battery, screenshot | pycaw, WMI, shutdown.exe, psutil |
| [[03 - Folder overviews/Folder - files\|files]] | 9 | search, create, copy, move, rename, delete (Recycle Bin), read, write | Python standard library, send2trash |
| [[03 - Folder overviews/Folder - control\|control]] | 6 | wait, wait until, retry, kill switch, action log, safe mode | Windows hotkey API, JSON log |

## Design rules followed by every file
- **Standalone:** a file can be copied anywhere and run alone; the small helpers it needs are repeated inside it.
- **Plain functions only, no classes.**
- **Check first, act second:** every input is validated before any key, click or file is touched, so a refused command changes nothing.
- **Always let go:** a pressed key or mouse button is released even when something fails (`try/finally`), and the kill switch releases everything.
- **Never overwrite silently, never delete for good:** create/copy/move/rename raise `FileExistsError`; delete uses the Recycle Bin.
- **Clear errors:** `TypeError` for a wrong kind of value, `ValueError` for a wrong value, `LookupError` for something not found, `RuntimeError` for something that could not be done.
- **Dangerous actions ask first** when run through `pc.run()` (delete, shutdown, restart, kill, close window).

## Suggested build order and status
1. **Done** - mouse, keyboard, screen size and the kill switch. These are the foundation.
2. **Done** - windows and apps, so the assistant can open or focus app X.
3. **Done** - UI control, to press named buttons inside apps.
4. **Done** - screenshot and OCR, as a fallback when UI control cannot see a button.
5. **Done** - browser control and clipboard.
6. **Done** - system controls, files and timing.

The "done when" test from the plan - a routine that runs with no voice and no AI - exists as an end-to-end test that uses only `pc.run()`: it opens Calculator, presses 7 x 6, reads *Display is 42* from the screen controls, opens Calculator again (which must focus the existing window, not start a second one) and closes it. A Notepad-then-YouTube routine can be written with the same calls.

Home: [[00 - MAIN INFO]] · Next: [[02 - Overview/Project structure]]
