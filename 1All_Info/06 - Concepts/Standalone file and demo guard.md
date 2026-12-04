---
title: "The standalone file and its demo guard"
aliases:
  - "The standalone file and its demo guard"
  - "Standalone file and demo guard"
type: "concept"
kind: "Programming idea"
used-in-files: 91
tags:
  - "voice-pc-assistant"
  - "concept"
---
# The standalone file and its demo guard

> Every project file ends with `if __name__ == "__main__":` followed by a small demo.

*Programming idea* · used by **91** files of this project · [[06 - Concepts/Concepts index|all concepts]] · Home: [[00 - MAIN INFO]]

## What it is
Every project file ends with `if __name__ == "__main__":` followed by a small demo. Python sets the special name `__name__` to `"__main__"` only when the file is **run directly** (`python click.py`). When another program loads the file, `__name__` is the module's name and the block is skipped. So one file can be both a **library** (other code calls its functions) and a **runnable demo**.

**Standalone** means the file imports no other project file: the small helpers it needs (for example `key_code` or `window_info`) are repeated inside it. A file can therefore be copied anywhere and still run.

`pc_control.py` loads the files with `importlib` under names like `pc_mouse_click`, so the demos never run by accident.

Some demos act at once (`lock_pc.py` locks the PC, `sleep_pc.py` sleeps it); others only print an example.

## A small example
```python
def greet():
    return "hello"

if __name__ == "__main__":      # runs only for: python this_file.py
    print(greet())
```

## Common mistakes and limits
- Code outside the guard runs on every import, so the files keep everything except definitions inside functions or the guard.

## How this project uses it
This idea is used all over the project, so the files are listed by folder. Each file's own note explains exactly how it uses it, with the real lines of code.

- **mouse:** [[mouse/click|click.py]], [[mouse/drag|drag.py]], [[mouse/hold_release|hold_release.py]], [[mouse/move|move.py]], [[mouse/scroll|scroll.py]]
- **keyboard:** [[keyboard/hold_key|hold_key.py]], [[keyboard/hotkey|hotkey.py]], [[keyboard/media_keys|media_keys.py]], [[keyboard/paste_text|paste_text.py]], [[keyboard/press_key|press_key.py]], [[keyboard/release_key|release_key.py]], [[keyboard/type_text|type_text.py]]
- **screen:** [[screen/find_image|find_image.py]], [[screen/find_text|find_text.py]], [[screen/get_pixel_color|get_pixel_color.py]], [[screen/get_screen_size|get_screen_size.py]], [[screen/read_text|read_text.py]], [[screen/screenshot|screenshot.py]], [[screen/wait_for_image|wait_for_image.py]], [[screen/wait_for_text|wait_for_text.py]]
- **window:** [[window/close_window|close_window.py]], [[window/find_window|find_window.py]], [[window/focus_window|focus_window.py]], [[window/get_active_window|get_active_window.py]], [[window/list_windows|list_windows.py]], [[window/maximize_window|maximize_window.py]], [[window/minimize_window|minimize_window.py]], [[window/move_window|move_window.py]], [[window/resize_window|resize_window.py]], [[window/restore_window|restore_window.py]], [[window/wait_for_window|wait_for_window.py]]
- **ui_control:** [[ui_control/check_control|check_control.py]], [[ui_control/click_control|click_control.py]], [[ui_control/expand_control|expand_control.py]], [[ui_control/get_text|get_text.py]], [[ui_control/list_controls|list_controls.py]], [[ui_control/select_item|select_item.py]], [[ui_control/set_text|set_text.py]], [[ui_control/uncheck_control|uncheck_control.py]], [[ui_control/wait_for_control|wait_for_control.py]]
- **apps:** [[apps/find_app|find_app.py]], [[apps/is_running|is_running.py]], [[apps/kill|kill.py]], [[apps/launch|launch.py]], [[apps/open_file|open_file.py]], [[apps/open_folder|open_folder.py]], [[apps/open_url|open_url.py]], [[apps/scan_apps|scan_apps.py]]
- **browser:** [[browser/click_element|click_element.py]], [[browser/close_tab|close_tab.py]], [[browser/goto_url|goto_url.py]], [[browser/new_tab|new_tab.py]], [[browser/open_default_browser|open_default_browser.py]], [[browser/read_page_text|read_page_text.py]], [[browser/start_browser|start_browser.py]], [[browser/stop_browser|stop_browser.py]], [[browser/switch_tab|switch_tab.py]], [[browser/type_in_element|type_in_element.py]], [[browser/wait_for_element|wait_for_element.py]]
- **clipboard:** [[clipboard/copy_selection|copy_selection.py]], [[clipboard/get_clipboard|get_clipboard.py]], [[clipboard/paste|paste.py]], [[clipboard/set_clipboard|set_clipboard.py]]
- **system:** [[system/battery_status|battery_status.py]], [[system/bluetooth_control|bluetooth_control.py]], [[system/brightness_control|brightness_control.py]], [[system/get_volume|get_volume.py]], [[system/lock_pc|lock_pc.py]], [[system/mute_volume|mute_volume.py]], [[system/restart_pc|restart_pc.py]], [[system/screenshot_save|screenshot_save.py]], [[system/set_volume|set_volume.py]], [[system/shutdown_pc|shutdown_pc.py]], [[system/sleep_pc|sleep_pc.py]], [[system/wifi_control|wifi_control.py]]
- **files:** [[files/copy_file|copy_file.py]], [[files/create_file|create_file.py]], [[files/create_folder|create_folder.py]], [[files/delete_file|delete_file.py]], [[files/move_file|move_file.py]], [[files/read_file|read_file.py]], [[files/rename_file|rename_file.py]], [[files/search_file|search_file.py]], [[files/write_file|write_file.py]]
- **control:** [[control/action_log|action_log.py]], [[control/kill_switch|kill_switch.py]], [[control/retry|retry.py]], [[control/safe_mode|safe_mode.py]], [[control/wait|wait.py]], [[control/wait_until|wait_until.py]]
- **other:** [[04 - pc_control/pc_control|pc_control.py]]

## Related concepts
[[06 - Concepts/importlib and ast|importlib and ast (loading and reading Python files)]]

## Where to learn more
Python documentation: `__main__` - top-level code environment. (Search for that name; the official documentation is the reference.)
