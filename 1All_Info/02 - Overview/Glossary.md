---
title: "Glossary"
type: "overview"
tags:
  - "voice-pc-assistant"
  - "overview"
  - "glossary"
---
# Glossary

> Short meanings of the words used in this vault.

| Term | Meaning |
|---|---|
| **Pixel / screen coordinates** | The screen is a grid of dots. (0, 0) is the top-left corner; x grows to the right and y grows downward. A second monitor to the left or above has negative numbers. |
| **Window handle (hwnd)** | The number Windows gives every window. Many `window/` functions accept a title or a handle. |
| **Window state** | `normal`, `minimized` or `maximized`. |
| **Virtual-key code** | The number Windows uses for a key (Enter is `0x0D`, Esc is `0x1B`, F5 is `0x74`). |
| **Extended key** | Arrows, Home, End, Page Up/Down, Insert, Delete, the Windows key and a few others need an extra flag when they are sent. |
| **ctypes** | Python's built-in library for calling Windows functions without installing anything. |
| **user32 / kernel32 / gdi32 / dwmapi** | Windows system libraries: windows, input and the clipboard; processes and memory; graphics (pixels); the desktop window manager. |
| **DPI awareness** | The program asks Windows for real pixels instead of scaled ones, so coordinates stay exact when display scaling is on. |
| **Wheel notch** | One click of the mouse wheel. Windows counts 120 units per notch. |
| **Clipboard format CF_UNICODETEXT** | The clipboard format for Unicode text (number 13); it is why Hindi and emoji can be pasted. |
| **UI Automation (UIA)** | The Windows interface in which every button, text box, checkbox and menu publishes a name, a type and abilities called \*patterns\* (Invoke, Value, Toggle, Selection, ExpandCollapse). |
| **pywinauto** | The Python library on top of UI Automation used in [[03 - Folder overviews/Folder - ui_control]]. |
| **OCR** | Reading text from a picture. The assistant uses the OCR engine built into Windows, which works offline. |
| **Template matching** | Searching a screenshot for a smaller picture (OpenCV). See [[screen/find_image]]. |
| **Playwright and the debugging port** | Playwright controls a browser through a debugging port (9222). [[browser/start_browser]] starts the browser with that port and its own profile folder. |
| **WMI** | Windows Management Instrumentation; used to read and set screen brightness in [[system/brightness_control]]. |
| **Start-menu app index / AppID** | `Get-StartApps` lists installed apps with an AppID; `explorer.exe shell:AppsFolder\<AppID>` starts any of them. See [[apps/scan_apps]]. |
| **Fuzzy matching** | Finding the closest name even when it is spelled a little differently (`difflib`). See [[apps/find_app]]. |
| **Idempotent** | Doing it twice gives the same result as doing it once; for example [[ui_control/check_control]] leaves a checkbox ticked if you call it again. |
| **Kill switch** | A global hotkey (Ctrl+Alt+Esc) that stops everything. See [[control/kill_switch]]. |
| **Safe mode / confirmation levels** | `safe`, `medium` and `dangerous` actions; dangerous ones ask first. See [[control/safe_mode]]. |
| **Recycle Bin delete** | [[files/delete_file]] moves items to the Recycle Bin through `send2trash`, so they can be restored. |
| **Spy (in tests)** | A stand-in for the Windows API that records the exact calls without sending them, so dangerous or disturbing actions can be tested safely. See [[tests/conftest]]. |
| **Fixture / parametrize (pytest)** | A fixture prepares something a test needs; `parametrize` runs one test function with many different inputs. |
| **Wikilink / callout / properties (Obsidian)** | `[[note]]` links notes; `> [!note]` makes a highlighted box (a `-` after it makes it collapsible); the block between `---` lines at the top of a note holds its properties. |
<!-- concepts-glossary:start -->
More detailed, example-based explanations of the tools and ideas used by the code: [[06 - Concepts/Concepts index]].
<!-- concepts-glossary:end -->


Home: [[00 - MAIN INFO]]
