---
title: "Project structure"
type: "overview"
tags:
  - "voice-pc-assistant"
  - "overview"
---
# Project structure

The project folder is `C:\Users\samir\OneDrive\Desktop\BBT\Voice-Controlled PC Assistant`. This is the layout of the source (files created while the assistant runs are listed below the tree; this vault `1All_Info` is not drawn).

```text
Voice-Controlled PC Assistant
├───pc_control.py
├───pytest.ini
│
├───apps
│   ├───find_app.py
│   ├───is_running.py
│   ├───kill.py
│   ├───launch.py
│   ├───open_file.py
│   ├───open_folder.py
│   ├───open_url.py
│   └───scan_apps.py
│
├───browser
│   ├───click_element.py
│   ├───close_tab.py
│   ├───goto_url.py
│   ├───new_tab.py
│   ├───open_default_browser.py
│   ├───read_page_text.py
│   ├───start_browser.py
│   ├───stop_browser.py
│   ├───switch_tab.py
│   ├───type_in_element.py
│   └───wait_for_element.py
│
├───clipboard
│   ├───copy_selection.py
│   ├───get_clipboard.py
│   ├───paste.py
│   └───set_clipboard.py
│
├───control
│   ├───action_log.py
│   ├───kill_switch.py
│   ├───retry.py
│   ├───safe_mode.py
│   ├───wait.py
│   ├───wait_until.py
│   └───logs
│       └───actions.log
│
├───data
│
├───files
│   ├───copy_file.py
│   ├───create_file.py
│   ├───create_folder.py
│   ├───delete_file.py
│   ├───move_file.py
│   ├───read_file.py
│   ├───rename_file.py
│   ├───search_file.py
│   └───write_file.py
│
├───keyboard
│   ├───hold_key.py
│   ├───hotkey.py
│   ├───media_keys.py
│   ├───paste_text.py
│   ├───press_key.py
│   ├───release_key.py
│   └───type_text.py
│
├───mouse
│   ├───click.py
│   ├───drag.py
│   ├───hold_release.py
│   ├───move.py
│   └───scroll.py
│
├───screen
│   ├───find_image.py
│   ├───find_text.py
│   ├───get_pixel_color.py
│   ├───get_screen_size.py
│   ├───read_text.py
│   ├───screenshot.py
│   ├───wait_for_image.py
│   └───wait_for_text.py
│
├───system
│   ├───battery_status.py
│   ├───bluetooth_control.py
│   ├───brightness_control.py
│   ├───get_volume.py
│   ├───lock_pc.py
│   ├───mute_volume.py
│   ├───restart_pc.py
│   ├───screenshot_save.py
│   ├───set_volume.py
│   ├───shutdown_pc.py
│   ├───sleep_pc.py
│   └───wifi_control.py
│
├───tests
│   ├───conftest.py
│   ├───test_apps.py
│   ├───test_browser.py
│   ├───test_clipboard.py
│   ├───test_control.py
│   ├───test_files.py
│   ├───test_keyboard.py
│   ├───test_mouse.py
│   ├───test_open_app.py
│   ├───test_pc_control.py
│   ├───test_screen.py
│   ├───test_system.py
│   ├───test_ui_control.py
│   └───test_window.py
│
├───ui_control
│   ├───check_control.py
│   ├───click_control.py
│   ├───expand_control.py
│   ├───get_text.py
│   ├───list_controls.py
│   ├───select_item.py
│   ├───set_text.py
│   ├───uncheck_control.py
│   └───wait_for_control.py
│
└───window
    ├───close_window.py
    ├───find_window.py
    ├───focus_window.py
    ├───get_active_window.py
    ├───list_windows.py
    ├───maximize_window.py
    ├───minimize_window.py
    ├───move_window.py
    ├───resize_window.py
    ├───restore_window.py
    └───wait_for_window.py
```

## Everything in the project folder

| Item in the project folder | Note | What it is |
|---|---|---|
| `AppointmentPilot AI – Project Summary.docx` | [[05 - Other files and folders/AppointmentPilot AI - Project Summary]] | A separate document; not part of this project |
| `hello.py` | [[05 - Other files and folders/hello.py]] | Earlier experiment: creates and runs open_yt.bat |
| `hello2.py` | [[05 - Other files and folders/hello2.py]] | Earlier experiment: smooth cursor move between display corners |
| `hello3.py` | [[05 - Other files and folders/hello3.py]] | Earlier experiment: click the taskbar Start button |
| `open_yt.bat` | [[05 - Other files and folders/open_yt.bat]] | Batch file that opens YouTube |
| `pc_control.py` | [[04 - pc_control/pc_control]] | The one connecting file: all 130 actions, open_app and run() |
| `PROJECT_DOC.docx` | [[05 - Other files and folders/PROJECT_DOC]] | The first requirements document (Word) |
| `PROJECT_DOC.md` | [[05 - Other files and folders/PROJECT_DOC]] | The first requirements document (Markdown) |
| `pytest.ini` | [[05 - Other files and folders/pytest.ini]] | Test settings |
| `screenshot_demo.png` | [[05 - Other files and folders/screenshot_demo.png]] | Output of the screenshot demo |
| `Voice-Controlled PC Assistant (Siri for Windows PC) – Complete Project Document.docx` | [[05 - Other files and folders/Complete Project Document]] | The Word document this vault was split from |
| `1All_Info`/ | [[05 - Other files and folders/1All_Info vault]] | This Obsidian vault |
| `apps`/ | [[03 - Folder overviews/Folder - apps]] | 8 standalone files |
| `browser`/ | [[03 - Folder overviews/Folder - browser]] | 11 standalone files |
| `clipboard`/ | [[03 - Folder overviews/Folder - clipboard]] | 4 standalone files |
| `control`/ | [[03 - Folder overviews/Folder - control]] | 6 standalone files + the logs folder |
| `data`/ | [[05 - Other files and folders/data folder]] | Your own data; empty for now. Optional websites.json |
| `files`/ | [[03 - Folder overviews/Folder - files]] | 9 standalone files |
| `keyboard`/ | [[03 - Folder overviews/Folder - keyboard]] | 7 standalone files |
| `mouse`/ | [[03 - Folder overviews/Folder - mouse]] | 5 standalone files |
| `screen`/ | [[03 - Folder overviews/Folder - screen]] | 8 standalone files |
| `system`/ | [[03 - Folder overviews/Folder - system]] | 12 standalone files |
| `tests`/ | [[02 - Overview/Tests overview]] | conftest.py and 13 test files, 1,156 tests |
| `ui_control`/ | [[03 - Folder overviews/Folder - ui_control]] | 9 standalone files |
| `window`/ | [[03 - Folder overviews/Folder - window]] | 11 standalone files |

## Runtime files
These are created while the assistant runs and are not part of the source: `browser/browser_profile` and `browser/active_tab.txt` (see [[05 - Other files and folders/Browser runtime files]]) and `control/logs/actions.log` (see [[05 - Other files and folders/actions.log]]).

## Folder by folder

- [[03 - Folder overviews/Folder - mouse|mouse]]
- [[03 - Folder overviews/Folder - keyboard|keyboard]]
- [[03 - Folder overviews/Folder - screen|screen]]
- [[03 - Folder overviews/Folder - window|window]]
- [[03 - Folder overviews/Folder - ui_control|ui_control]]
- [[03 - Folder overviews/Folder - apps|apps]]
- [[03 - Folder overviews/Folder - browser|browser]]
- [[03 - Folder overviews/Folder - clipboard|clipboard]]
- [[03 - Folder overviews/Folder - system|system]]
- [[03 - Folder overviews/Folder - files|files]]
- [[03 - Folder overviews/Folder - control|control]]

- Tests: [[02 - Overview/Tests overview]]

Previous: [[02 - Overview/Execution layer - what has been built]] · Home: [[00 - MAIN INFO]]
