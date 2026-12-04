---
title: "Tests overview"
type: "overview"
tests: 1156
tags:
  - "voice-pc-assistant"
  - "overview"
  - "tests"
---
# Tests overview

> Every function is tested with its normal cases and its error cases. The tests live in the `tests` folder and use pytest.

Most tests work on real windows, the real clipboard, real files and a real browser. Anything that could disturb the user (lock, sleep, shutdown, restart, switching Wi-Fi off, extreme volume) is checked against fakes that record the exact command instead. There are **1,156 tests** in total.

| File | Tests | What it covers |
|---|---|---|
| [[tests/conftest\|conftest.py]] | - | The shared test toolkit. Fixtures: `pc` (the connecting file), `opened` (replaces webbrowser.open so tests never open a real browser and record the addresses), `tk_app` (starts small real windows in their own process), `lab` (one real window with a text box and a canvas that records every mouse event it receives, brought to the front with retries) and `clipboard_guard` (restores your clipboard). `Spy` stands in for the Windows API and records the exact events that would be sent without sending them; `key_is_down` checks that no key or mouse button is left pressed. |
| [[tests/test_open_app\|test_open_app.py]] | 120 | The deep test of one functionality. Bad input (types, empty, too long, control characters), web addresses, dangerous schemes, file names that are not websites, running apps by program name and by title part, minimized and maximized windows, launching installed apps, launch errors falling back to the website, a damaged websites file, URL-safe search text, plus real Calculator launch, focus, minimize and misspelling tests. |
| [[tests/test_mouse\|test_mouse.py]] | 72 | Real events received by a test window (press, release, double, right, middle, wheel deltas, drag motion), exact event codes through the Spy, a drag that fails halfway and must still release, and every bad argument. |
| [[tests/test_keyboard\|test_keyboard.py]] | 112 | Typing ASCII, symbols, Hindi, emoji and line endings into a real text box, pasting, key names, combinations (including a failure halfway), hold and release, media key codes, and refusal of unknown keys. |
| [[tests/test_screen\|test_screen.py]] | 96 | Draws a known picture (a red square and text) and checks screenshots, pixel colours, OCR words and boxes, find_text, find_image, the wait functions with late-appearing content, and all region/threshold errors. |
| [[tests/test_window\|test_window.py]] | 83 | Real test windows: list, find (case, exact, odd titles, handles), focus, every state change in many orders, close, move, resize, active window and waiting for a window that opens later. |
| [[tests/test_ui_control\|test_ui_control.py]] | 56 | A real Windows Forms form with a text box, checkbox, dropdown, enabled and disabled buttons and a button that appears after 3.5 seconds: listing, clicking, text, checking, selecting, expanding, waiting and errors. |
| [[tests/test_apps\|test_apps.py]] | 143 | The real Start-menu index, fuzzy matching with typos and short names, ranking, launch commands, running checks, kill with protected processes and the own-process guard, and the open file/folder/url functions. |
| [[tests/test_browser\|test_browser.py]] | 76 | A real Edge on port 9222 with data: pages (no internet needed): navigation, reading, clicking, typing, waiting, tabs, stop and restart, plus the errors when no browser is running. |
| [[tests/test_clipboard\|test_clipboard.py]] | 47 | Round trips of many texts (Hindi, emoji, one million characters), non-text clipboard content, a busy clipboard, concurrent writers, copy_selection and paste in a real window. |
| [[tests/test_system\|test_system.py]] | 123 | Volume and mute (real, with tiny reversible changes, and with fakes for extremes), brightness commands, lock/sleep/shutdown/restart verified only as commands, radios, battery mapping and screenshots. |
| [[tests/test_files\|test_files.py]] | 97 | Every file operation in a temporary folder: odd names, overwrite protection, folders, rename escapes, Recycle Bin delete, search patterns and limits. |
| [[tests/test_control\|test_control.py]] | 97 | Timing and retry behaviour, the log (including 5 threads writing at once), safe mode in every mode, and the kill switch firing for real. |
| [[tests/test_pc_control\|test_pc_control.py]] | 34 | The registry of 130 actions, the run() wrapper (logging, unknown actions, confirmation), and project rules: no classes, standalone files, docstrings, no stray bytes; plus two end-to-end chains. |
| **Total** | **1,156** |  |

## The `real` marker
Tests that touch real windows, apps or the browser carry the marker `real`; `python -B -m pytest -m "not real"` skips them. The marker is declared in [[05 - Other files and folders/pytest.ini]].

## Result
Every suite passed in its last run with no failure. A single combined run of all 13 files was stopped by Windows at about 70% because the PC ran low on memory (the tests start real windows and a browser); the part that had run showed no failure. For that reason it is best to run the files one at a time (see [[02 - Overview/How to run]]).

## What testing found and fixed
See [[02 - Overview/Bugs found and fixed]].

Home: [[00 - MAIN INFO]]
