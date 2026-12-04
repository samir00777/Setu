---
title: "pc_control.py"
aliases:
  - "pc_control"
  - "connecting file"
type: "code-file"
path: "pc_control.py"
source: "C:\\Users\\samir\\OneDrive\\Desktop\\BBT\\Voice-Controlled PC Assistant\\pc_control.py"
lines: 397
actions: 130
tests:
  - "[[tests/test_pc_control]]"
  - "[[tests/test_open_app]]"
concepts:
  - "[[06 - Concepts/urllib]]"
  - "[[06 - Concepts/difflib]]"
  - "[[06 - Concepts/importlib and ast]]"
  - "[[06 - Concepts/Regular expressions (re)]]"
  - "[[06 - Concepts/json]]"
  - "[[06 - Concepts/os module and paths]]"
  - "[[06 - Concepts/Input validation]]"
  - "[[06 - Concepts/Standalone file and demo guard]]"
tags:
  - "voice-pc-assistant"
  - "code"
  - "pc_control"
---
# pc_control.py

> The one file that connects all 90 standalone files: 130 actions, the smart `open_app` workflow and the guarded `run()` wrapper.

Project path `pc_control.py` · 397 lines · imports nothing from the project at import time.

## Why it exists
The 90 files are independent on purpose, but the assistant needs ONE place to call them from. `pc_control.py` does not repeat any logic: it only knows which function lives in which file and loads that file the first time it is used, so importing it is quick and loads nothing until an action is called.

## Three ways to use it
```python
import pc_control as pc

# 1. By group - direct and unguarded
pc.mouse.click(500, 300)
pc.keyboard.type_text("hello")
pc.window.focus_window("notepad")

# 2. By name - guarded (asks before dangerous actions) and logged.
#    This is what the planner will use later.
pc.run("mouse.click", 500, 300)
pc.run("files.delete_file", "old.txt")        # asks yes / no first

# 3. The smart workflow
pc.open_app("youtube")
```

## The registry: MANIFEST
`MANIFEST` is a dictionary `folder -> file -> exported function names`. At import time every entry becomes a small wrapper (`_make`) that calls `_module(folder, file)`; that loads the file with `importlib` the first time and keeps it. Every wrapper copies the file's first docstring line, so `pc.list_actions()` and `python pc_control.py` print a readable catalogue. Two details: `media_keys.stop` is exported as `pc.keyboard.media_stop`, and `open_app` is added as `apps.open_app`. If a project file is missing, the first call raises `FileNotFoundError('missing project file: ...')`.

## All 130 actions

**mouse** ([[03 - Folder overviews/Folder - mouse|overview]]): `click`, `double_click`, `drag`, `get_position`, `hold`, `middle_click`, `move`, `release`, `right_click`, `scroll`, `scroll_down`, `scroll_left`, `scroll_right`, `scroll_up`

**keyboard** ([[03 - Folder overviews/Folder - keyboard|overview]]): `hold_key`, `hotkey`, `media_stop`, `next_track`, `paste_text`, `play_pause`, `press`, `prev_track`, `release_key`, `type_text`, `volume_down`, `volume_mute`, `volume_up`

**screen** ([[03 - Folder overviews/Folder - screen|overview]]): `find_all_text`, `find_image`, `find_text`, `get_monitors`, `get_pixel_color`, `get_pixel_hex`, `get_screen_size`, `read_text`, `screenshot`, `wait_for_image`, `wait_for_text`

**window** ([[03 - Folder overviews/Folder - window|overview]]): `close_window`, `find_window`, `focus_window`, `get_active_window`, `list_windows`, `maximize_window`, `minimize_window`, `move_window`, `resize_window`, `restore_window`, `wait_for_window`

**ui_control** ([[03 - Folder overviews/Folder - ui_control|overview]]): `check_control`, `click_control`, `collapse_control`, `expand_control`, `get_text`, `is_checked`, `list_controls`, `select_item`, `set_text`, `uncheck_control`, `wait_for_control`

**apps** ([[03 - Folder overviews/Folder - apps|overview]]): `find_app`, `is_running`, `kill`, `launch`, `open_app`, `open_file`, `open_folder`, `open_url`, `running_processes`, `scan_apps`

**browser** ([[03 - Folder overviews/Folder - browser|overview]]): `click_element`, `close_tab`, `goto_url`, `list_tabs`, `new_tab`, `open_default_browser`, `read_page_text`, `start_browser`, `stop_browser`, `switch_tab`, `type_in_element`, `wait_for_element`

**clipboard** ([[03 - Folder overviews/Folder - clipboard|overview]]): `copy_selection`, `get_clipboard`, `paste`, `set_clipboard`

**system** ([[03 - Folder overviews/Folder - system|overview]]): `battery_status`, `bluetooth_off`, `bluetooth_on`, `bluetooth_state`, `cancel_restart`, `cancel_shutdown`, `change_volume`, `get_brightness`, `get_volume`, `is_muted`, `lock_pc`, `mute_volume`, `restart_pc`, `screenshot_save`, `set_brightness`, `set_volume`, `shutdown_pc`, `sleep_pc`, `toggle_mute`, `unmute_volume`, `wifi_off`, `wifi_on`, `wifi_state`

**files** ([[03 - Folder overviews/Folder - files|overview]]): `copy_file`, `create_file`, `create_folder`, `delete_file`, `move_file`, `read_file`, `rename_file`, `search_file`, `write_file`

**control** ([[03 - Folder overviews/Folder - control|overview]]): `confirm_action`, `is_stopped`, `level_of`, `log_action`, `logged`, `read_log`, `release_everything`, `retry`, `set_safe_mode`, `start_kill_switch`, `wait`, `wait_until`

<!-- concepts:start -->
## Concepts explained

> [!info] What this section is
> It explains, in plain language, every tool, library and Windows idea this file relies on. For each one you get **what it is**, then **exactly how this file uses it**, with the real lines of code. Longer versions with examples and common mistakes are in the concept notes (folder `06 - Concepts`).

**In this file:** [[06 - Concepts/urllib|urllib (talking to a local web address)]] · [[06 - Concepts/difflib|difflib (similar-text matching)]] · [[06 - Concepts/importlib and ast|importlib and ast (loading and reading Python files)]] · [[06 - Concepts/Regular expressions (re)|re (regular expressions)]] · [[06 - Concepts/json|json]] · [[06 - Concepts/os module and paths|os and os.path (files and folders)]] · [[06 - Concepts/Input validation|Input validation]] · [[06 - Concepts/Standalone file and demo guard|The standalone file and its demo guard]]

### 1. urllib (talking to a local web address)

**What it is.** `urllib.request.urlopen(address)` fetches a web address and `urllib.parse.quote_plus(text)` makes text safe to put inside an address. In this project `urllib.request` talks only to the assistant's *own* browser on this PC (`http://127.0.0.1:9222`, the debugging port) to ask whether it is running and to open a tab. `urllib.parse.quote_plus` builds the Google search address when a name is not an app or a known site.

**How this file uses it.** `urllib.parse.quote_plus(name)` makes the search text safe inside the Google address, for example `code with harry` becomes `code+with+harry`.

**In the code:**

```python
# line 36
import urllib.parse

# line 346
        url = "https://www.google.com/search?q=" + urllib.parse.quote_plus(name)
```

*Full explanation with example and common mistakes: [[06 - Concepts/urllib|urllib]].*

### 2. difflib (similar-text matching)

**What it is.** `difflib` measures how similar two pieces of text are. `SequenceMatcher(None, a, b).ratio()` returns a number from 0 (nothing in common) to 1 (identical). `find_app` uses it to match `calculater` with `Calculator`, and `pc.run()` uses `get_close_matches` to say *did you mean ...?* when an action name is misspelled.

**How this file uses it.** `difflib.get_close_matches(action, ACTIONS, n=3)` builds the *did you mean ...?* hint when `pc.run()` gets an unknown action name such as `mouse.clik`.

**In the code:**

```python
# line 373
        close = difflib.get_close_matches(action, ACTIONS, n=3)
```

*Full explanation with example and common mistakes: [[06 - Concepts/difflib|difflib]].*

### 3. importlib and ast (loading and reading Python files)

**What it is.** `importlib` can load a Python file *by its path* under a name you choose, and `ast` can read a Python file's structure *without running it*. `pc_control.py` uses `importlib` to load each of the 90 standalone files only when first needed, and `ast` to read each file's first docstring line for the catalogue of actions. The tests use `ast` to check project rules (no classes, no imports between files).

**How this file uses it.** `_module(folder, file)` loads a project file the first time it is needed: `importlib.util.spec_from_file_location("pc_<folder>_<file>", path)`, `module_from_spec`, then `spec.loader.exec_module(module)`; the module is kept in a dictionary. `_first_line` uses `ast.parse` and `ast.get_docstring` to read a file's first docstring line *without running it*, for the action catalogue.

**In the code:**

```python
# line 30
import importlib.util

# line 167
        spec = importlib.util.spec_from_file_location("pc_%s_%s" % (folder, file), path)

# line 168
        module = importlib.util.module_from_spec(spec)

# line 177
            doc = ast.get_docstring(ast.parse(f.read())) or ""
```

*Full explanation with example and common mistakes: [[06 - Concepts/importlib and ast|importlib and ast]].*

### 4. re (regular expressions)

**What it is.** A regular expression is a compact pattern that describes text. `pc_control.py` uses two: one decides whether a typed name *looks like a web address* (`youtube.com`, `localhost:3000`) and one splits a window title such as `Code With Harry - YouTube - Brave` into its parts.

**How this file uses it.** `DOMAIN = re.compile(r"^([\w-]+(\.[\w-]+)+|localhost)(:\d+)?(/\S*)?$", re.I)` decides whether a typed name looks like a web address; `looks_like_web_address` then rejects names ending in a known file extension (`notes.txt`). `SEPARATORS = re.compile(r"\s[-–—|·]\s")` splits a window title at ` - `, ` | ` and similar separators so a whole part (such as `YouTube`) can be matched.

**In the code:**

```python
# line 227
DOMAIN = re.compile(r"^([\w-]+(\.[\w-]+)+|localhost)(:\d+)?(/\S*)?$", re.I)

# line 237
    host = re.split(r"[/:]", text, 1)[0]

# line 239
SEPARATORS = re.compile(r"\s[-–—|·]\s")
```

*Full explanation with example and common mistakes: [[06 - Concepts/Regular expressions (re)|Regular expressions (re)]].*

### 5. json

**What it is.** JSON is a simple text format for data: `{"name": "x", "list": [1, 2]}`. The `json` module turns Python data into that text (`json.dumps`) and back (`json.load`, `json.loads`). The action log writes one JSON object per line, and `open_app` can read extra website names from `data/websites.json`.

**How this file uses it.** `json.load(f)` reads the optional `data/websites.json`. A missing, empty or damaged file is ignored, and only entries whose key and value are non-empty text are used.

**In the code:**

```python
# line 251
            extra = json.load(f)
```

*Full explanation with example and common mistakes: [[06 - Concepts/json|json]].*

### 6. os and os.path (files and folders)

**What it is.** The `os` module talks to the operating system about files, folders and processes. `os.path` builds and checks file paths. The project uses it to create folders, walk through a folder tree, open a file with its default program, test whether a path exists, expand `~` to your user folder, and remove temporary files.

**How this file uses it.** Functions used in this file: `os.path.abspath`, `os.path.dirname`, `os.path.isfile`, `os.path.join`.

| Function | What it does |
|---|---|
| `os.path.abspath` | Turns a path into a full absolute path. |
| `os.path.dirname` | The folder part of a path. |
| `os.path.isfile` | True if the path is an existing file. |
| `os.path.join` | Joins path parts with the correct separator. |

**In the code:**

```python
# line 38
ROOT = os.path.dirname(os.path.abspath(__file__))

# line 164
        path = os.path.join(ROOT, folder, file + ".py")

# line 165
        if not os.path.isfile(path):

# line 176
        with open(os.path.join(ROOT, folder, file + ".py"), encoding="utf-8") as f:
```

*Full explanation with example and common mistakes: [[06 - Concepts/os module and paths|os module and paths]].*

### 7. Input validation

**What it is.** *Check first, act second.* Before a function presses a key, moves the cursor, deletes a file or starts a program, it checks that every argument makes sense. A wrong command then stops with a clear error message instead of doing something half-way or something unwanted. The checks use `isinstance(...)` and `raise TypeError(...)` / `raise ValueError(...)`.

**How this file uses it.** Before anything is done, the file checks its arguments and raises a clear error for a wrong one. The errors it can raise by itself are listed below.

- line 166: `FileNotFoundError` - missing project file: ...
- line 301: `TypeError` - app name must be text, got ...
- line 306: `ValueError` - app name is empty
- line 308: `ValueError` - app name is too long (limit ... characters)
- line 310: `ValueError` - app name contains control characters
- line 314: `ValueError` - only http and https addresses are allowed, got ...
- line 379: `PermissionError` - ... was not confirmed

*Full explanation with example and common mistakes: [[06 - Concepts/Input validation|Input validation]].*

### 8. The standalone file and its demo guard

**What it is.** Every project file ends with `if __name__ == "__main__":` followed by a small demo. Python sets the special name `__name__` to `"__main__"` only when the file is **run directly** (`python click.py`). When another program loads the file, `__name__` is the module's name and the block is skipped. So one file can be both a **library** (other code calls its functions) and a **runnable demo**.

**How this file uses it.** The file ends with a demo that runs only when you start the file directly. Because the file imports no other project file, it works alone.

```python
# line 393
if __name__ == "__main__":
    actions = list_actions()
    print("%d actions available:\n" % len(actions))
    for key, doc in actions.items():
        print("  %-32s %s" % (key, doc[:70]))
```

*Full explanation with example and common mistakes: [[06 - Concepts/Standalone file and demo guard|Standalone file and demo guard]].*

<!-- concepts:end -->

## Websites known to open_app
`open_app` knows 40 site names by default (any name can be added in `data/websites.json`, see [[05 - Other files and folders/data folder]]):

| Name | Address |
|---|---|
| `amazon` | https://www.amazon.in |
| `bing` | https://www.bing.com |
| `chatgpt` | https://chatgpt.com |
| `claude` | https://claude.ai |
| `discord` | https://discord.com/app |
| `docs` | https://docs.google.com |
| `drive` | https://drive.google.com |
| `facebook` | https://www.facebook.com |
| `fb` | https://www.facebook.com |
| `flipkart` | https://www.flipkart.com |
| `github` | https://github.com |
| `gmail` | https://mail.google.com |
| `google` | https://www.google.com |
| `googledocs` | https://docs.google.com |
| `googledrive` | https://drive.google.com |
| `googlemaps` | https://maps.google.com |
| `googlemeet` | https://meet.google.com |
| `hotstar` | https://www.hotstar.com |
| `insta` | https://www.instagram.com |
| `instagram` | https://www.instagram.com |
| `linkedin` | https://www.linkedin.com |
| `maps` | https://maps.google.com |
| `netflix` | https://www.netflix.com |
| `outlook` | https://outlook.live.com |
| `paytm` | https://paytm.com |
| `pinterest` | https://www.pinterest.com |
| `primevideo` | https://www.primevideo.com |
| `reddit` | https://www.reddit.com |
| `spotify` | https://open.spotify.com |
| `stackoverflow` | https://stackoverflow.com |
| `telegram` | https://web.telegram.org |
| `twitch` | https://www.twitch.tv |
| `twitter` | https://x.com |
| `whatsapp` | https://web.whatsapp.com |
| `wikipedia` | https://www.wikipedia.org |
| `x` | https://x.com |
| `yahoo` | https://www.yahoo.com |
| `youtube` | https://www.youtube.com |
| `yt` | https://www.youtube.com |
| `zoom` | https://zoom.us |

## Related notes
- [[04 - pc_control/open_app]] - the decision chain
- [[04 - pc_control/run]] - the guarded way
- [[control/safe_mode]] and [[control/action_log]]
- Tests: [[tests/test_pc_control]], [[tests/test_open_app]]
- Home: [[00 - MAIN INFO]]

> [!example]- Full code of pc_control.py (397 lines)
> ```python
> """pc_control.py - ONE file that connects every function of the project.
>
> Run it with:  python pc_control.py         (prints the list of everything you can call)
>
> Three ways to use it:
>
> 1. By group:        import pc_control as pc
>                     pc.mouse.click(500, 300)
>                     pc.keyboard.type_text("hello")
>                     pc.window.focus_window("notepad")
>
> 2. By name (this is what the voice/AI part will use later):
>                     pc.run("mouse.click", 500, 300)
>                     pc.run("apps.open_app", "youtube")
>
>    run() is the guarded way: it asks before dangerous actions (delete, shutdown, kill...)
>    and writes every action to control/logs/actions.log.  pc.mouse.click(...) is the direct way.
>
> 3. The smart workflow:  pc.open_app("youtube")
>        - already running      -> bring its window to the front
>        - installed, not open  -> start it
>        - not installed        -> open the website in your default browser
>                                  (or a web search if the name is not a known website)
>
> The 90 small files stay standalone. This file only loads them when first used,
> so importing it is instant.
> """
> import ast
> import difflib
> import importlib.util
> import json
> import os
> import re
> import sys
> import types
> import urllib.parse
>
> ROOT = os.path.dirname(os.path.abspath(__file__))
>
> # folder -> file -> exported functions. A pair ("name", "function") renames an export.
> MANIFEST = {
>     "mouse": {
>         "move": ["move", "get_position"],
>         "click": ["click", "double_click", "right_click", "middle_click"],
>         "drag": ["drag"],
>         "scroll": ["scroll", "scroll_up", "scroll_down", "scroll_left", "scroll_right"],
>         "hold_release": ["hold", "release"],
>     },
>     "keyboard": {
>         "type_text": ["type_text"],
>         "paste_text": ["paste_text"],
>         "press_key": [("press", "press")],
>         "hotkey": ["hotkey"],
>         "hold_key": ["hold_key"],
>         "release_key": ["release_key"],
>         "media_keys": ["volume_up", "volume_down", "volume_mute", "play_pause",
>                        "next_track", "prev_track", ("media_stop", "stop")],
>     },
>     "screen": {
>         "get_screen_size": ["get_screen_size", "get_monitors"],
>         "screenshot": ["screenshot"],
>         "get_pixel_color": ["get_pixel_color", "get_pixel_hex"],
>         "read_text": ["read_text"],
>         "find_text": ["find_text", "find_all_text"],
>         "find_image": ["find_image"],
>         "wait_for_text": ["wait_for_text"],
>         "wait_for_image": ["wait_for_image"],
>     },
>     "window": {
>         "list_windows": ["list_windows"],
>         "find_window": ["find_window"],
>         "focus_window": ["focus_window"],
>         "minimize_window": ["minimize_window"],
>         "maximize_window": ["maximize_window"],
>         "restore_window": ["restore_window"],
>         "close_window": ["close_window"],
>         "move_window": ["move_window"],
>         "resize_window": ["resize_window"],
>         "get_active_window": ["get_active_window"],
>         "wait_for_window": ["wait_for_window"],
>     },
>     "ui_control": {
>         "list_controls": ["list_controls"],
>         "click_control": ["click_control"],
>         "set_text": ["set_text"],
>         "get_text": ["get_text"],
>         "select_item": ["select_item"],
>         "check_control": ["check_control", "is_checked"],
>         "uncheck_control": ["uncheck_control"],
>         "expand_control": ["expand_control", "collapse_control"],
>         "wait_for_control": ["wait_for_control"],
>     },
>     "apps": {
>         "scan_apps": ["scan_apps"],
>         "find_app": ["find_app"],
>         "launch": ["launch"],
>         "is_running": ["is_running", "running_processes"],
>         "kill": ["kill"],
>         "open_file": ["open_file"],
>         "open_folder": ["open_folder"],
>         "open_url": ["open_url"],
>     },
>     "browser": {
>         "open_default_browser": ["open_default_browser"],
>         "start_browser": ["start_browser"],
>         "stop_browser": ["stop_browser"],
>         "goto_url": ["goto_url"],
>         "click_element": ["click_element"],
>         "type_in_element": ["type_in_element"],
>         "wait_for_element": ["wait_for_element"],
>         "new_tab": ["new_tab"],
>         "close_tab": ["close_tab"],
>         "switch_tab": ["switch_tab", "list_tabs"],
>         "read_page_text": ["read_page_text"],
>     },
>     "clipboard": {
>         "get_clipboard": ["get_clipboard"],
>         "set_clipboard": ["set_clipboard"],
>         "copy_selection": ["copy_selection"],
>         "paste": ["paste"],
>     },
>     "system": {
>         "get_volume": ["get_volume"],
>         "set_volume": ["set_volume", "change_volume"],
>         "mute_volume": ["mute_volume", "unmute_volume", "toggle_mute", "is_muted"],
>         "brightness_control": ["get_brightness", "set_brightness"],
>         "lock_pc": ["lock_pc"],
>         "sleep_pc": ["sleep_pc"],
>         "shutdown_pc": ["shutdown_pc", "cancel_shutdown"],
>         "restart_pc": ["restart_pc", "cancel_restart"],
>         "wifi_control": ["wifi_state", "wifi_on", "wifi_off"],
>         "bluetooth_control": ["bluetooth_state", "bluetooth_on", "bluetooth_off"],
>         "battery_status": ["battery_status"],
>         "screenshot_save": ["screenshot_save"],
>     },
>     "files": {
>         "search_file": ["search_file"],
>         "create_file": ["create_file"],
>         "create_folder": ["create_folder"],
>         "move_file": ["move_file"],
>         "copy_file": ["copy_file"],
>         "rename_file": ["rename_file"],
>         "delete_file": ["delete_file"],
>         "read_file": ["read_file"],
>         "write_file": ["write_file"],
>     },
>     "control": {
>         "wait": ["wait"],
>         "wait_until": ["wait_until"],
>         "retry": ["retry"],
>         "kill_switch": ["start_kill_switch", "is_stopped", "release_everything"],
>         "action_log": ["log_action", "logged", "read_log"],
>         "safe_mode": ["set_safe_mode", "level_of", "confirm_action"],
>     },
> }
>
> _modules = {}
>
>
> def _module(folder, file):
>     """Load one of the standalone files the first time it is needed."""
>     key = (folder, file)
>     if key not in _modules:
>         path = os.path.join(ROOT, folder, file + ".py")
>         if not os.path.isfile(path):
>             raise FileNotFoundError("missing project file: %s" % path)
>         spec = importlib.util.spec_from_file_location("pc_%s_%s" % (folder, file), path)
>         module = importlib.util.module_from_spec(spec)
>         spec.loader.exec_module(module)
>         _modules[key] = module
>     return _modules[key]
>
>
> def _first_line(folder, file):
>     try:
>         with open(os.path.join(ROOT, folder, file + ".py"), encoding="utf-8") as f:
>             doc = ast.get_docstring(ast.parse(f.read())) or ""
>         return doc.splitlines()[0] if doc else ""
>     except (OSError, SyntaxError):
>         return ""
>
>
> def _make(folder, file, func, public):
>     def action(*args, **kwargs):
>         return getattr(_module(folder, file), func)(*args, **kwargs)
>
>     action.__name__ = public
>     action.__qualname__ = "%s.%s" % (folder, public)
>     action.__doc__ = "%s\n(%s/%s.py -> %s)" % (_first_line(folder, file), folder, file, func)
>     return action
>
>
> ACTIONS = {}
> for _folder, _files in MANIFEST.items():
>     _group = types.SimpleNamespace()
>     for _file, _exports in _files.items():
>         for _item in _exports:
>             _public, _func = _item if isinstance(_item, tuple) else (_item, _item)
>             _action = _make(_folder, _file, _func, _public)
>             setattr(_group, _public, _action)
>             ACTIONS["%s.%s" % (_folder, _public)] = _action
>     globals()[_folder] = _group
>
> # ------------------------------------------------------------------ open_app
> BUILTIN_WEBSITES = {
>     "youtube": "https://www.youtube.com", "gmail": "https://mail.google.com",
>     "google": "https://www.google.com", "github": "https://github.com",
>     "whatsapp": "https://web.whatsapp.com", "facebook": "https://www.facebook.com",
>     "instagram": "https://www.instagram.com", "twitter": "https://x.com", "x": "https://x.com",
>     "linkedin": "https://www.linkedin.com", "reddit": "https://www.reddit.com",
>     "amazon": "https://www.amazon.in", "flipkart": "https://www.flipkart.com",
>     "netflix": "https://www.netflix.com", "spotify": "https://open.spotify.com",
>     "stackoverflow": "https://stackoverflow.com", "wikipedia": "https://www.wikipedia.org",
>     "googlemaps": "https://maps.google.com", "maps": "https://maps.google.com",
>     "googledrive": "https://drive.google.com", "drive": "https://drive.google.com",
>     "googledocs": "https://docs.google.com", "docs": "https://docs.google.com",
>     "chatgpt": "https://chatgpt.com", "claude": "https://claude.ai",
>     "telegram": "https://web.telegram.org", "discord": "https://discord.com/app",
>     "zoom": "https://zoom.us", "googlemeet": "https://meet.google.com",
>     "outlook": "https://outlook.live.com", "yahoo": "https://www.yahoo.com",
>     "bing": "https://www.bing.com", "pinterest": "https://www.pinterest.com",
>     "twitch": "https://www.twitch.tv", "hotstar": "https://www.hotstar.com",
>     "primevideo": "https://www.primevideo.com", "paytm": "https://paytm.com",
>     "yt": "https://www.youtube.com", "fb": "https://www.facebook.com", "insta": "https://www.instagram.com",
> }
> WEBSITES_FILE = os.path.join(ROOT, "data", "websites.json")
> DOMAIN = re.compile(r"^([\w-]+(\.[\w-]+)+|localhost)(:\d+)?(/\S*)?$", re.I)
> FILE_EXTENSIONS = {"txt", "pdf", "doc", "docx", "xls", "xlsx", "ppt", "pptx", "csv", "py", "js", "exe", "msi",
>                    "zip", "rar", "png", "jpg", "jpeg", "gif", "mp3", "mp4", "json", "xml", "log", "bat", "md"}
> MAX_NAME_LENGTH = 200
>
>
> def looks_like_web_address(text):
>     """'youtube.com', 'www.site.co.in/page', 'localhost:3000' -> True;  'notes.txt', 'my app' -> False."""
>     if not DOMAIN.match(text):
>         return False
>     host = re.split(r"[/:]", text, 1)[0]
>     return host.lower() == "localhost" or host.rsplit(".", 1)[-1].lower() not in FILE_EXTENSIONS
> SEPARATORS = re.compile(r"\s[-–—|·]\s")
>
>
> def normalize(text):
>     return "".join(c for c in text.lower() if c.isalnum())
>
>
> def load_websites():
>     """Known websites: the built-in list plus data/websites.json (a damaged file is ignored)."""
>     sites = dict(BUILTIN_WEBSITES)
>     try:
>         with open(WEBSITES_FILE, encoding="utf-8") as f:
>             extra = json.load(f)
>         if isinstance(extra, dict):
>             for key, url in extra.items():
>                 if isinstance(key, str) and isinstance(url, str) and url.strip():
>                     sites[normalize(key)] = url.strip()
>     except (OSError, ValueError):
>         pass
>     return sites
>
>
> def find_running_window(name):
>     """The open window that belongs to `name`, or None.
>     Matches the program name (chrome.exe) or a whole part of the title
>     ('YouTube' in 'Code With Harry - YouTube - Brave')."""
>     wanted = normalize(name)
>     if len(wanted) < 2:
>         return None
>     by_process, by_title = None, None
>     for w in window.list_windows():
>         title = w["title"]
>         if title == "Program Manager":
>             continue
>         process = normalize(w["process"].rsplit(".", 1)[0]) if w["process"] else ""
>         if by_process is None and process and (process == wanted or (len(wanted) >= 3 and process.startswith(wanted))):
>             by_process = w
>         parts = [normalize(p) for p in SEPARATORS.split(title)] + [normalize(title)]
>         if by_title is None and wanted in parts:
>             by_title = w
>     return by_process or by_title
>
>
> def focus_result(win):
>     """Bring a window to the front (restoring it first if minimized) and describe what happened."""
>     foreground = window.focus_window(win["hwnd"])
>     if win["state"] == "minimized":
>         window.restore_window(win["hwnd"])
>         foreground = window.focus_window(win["hwnd"])
>     return {"ok": True, "action": "focused", "detail": win["title"], "foreground": bool(foreground)}
>
>
> def open_app(name, wait=0):
>     """Open an app the smart way. Returns {'ok', 'action', 'detail'}.
>
>     action = 'focused'          the app was already open: its window came to the front
>              'launched'         the app is installed: it was started
>              'opened_website'   not installed: the website opened in the default browser
>              'searched_web'     not a known website: a web search opened in the browser
>     wait   = seconds to wait for the window of a launched app (0 = do not wait)
>     """
>     if not isinstance(name, str):
>         raise TypeError("app name must be text, got %r" % (name,))
>     name = name.strip()
>     if len(name) >= 2 and name[0] == name[-1] and name[0] in "\"'":  # remove ONE matching pair of quotes
>         name = name[1:-1].strip()
>     if not name:
>         raise ValueError("app name is empty")
>     if len(name) > MAX_NAME_LENGTH:
>         raise ValueError("app name is too long (limit %d characters)" % MAX_NAME_LENGTH)
>     if any(ord(c) < 32 for c in name):
>         raise ValueError("app name contains control characters")
>
>     if "://" in name:  # the user said a full web address
>         if name.split("://", 1)[0].lower() not in ("http", "https"):
>             raise ValueError("only http and https addresses are allowed, got %r" % name)
>         return {"ok": True, "action": "opened_website", "detail": apps.open_url(name)}
>     if looks_like_web_address(name):
>         return {"ok": True, "action": "opened_website", "detail": apps.open_url(name)}
>
>     win = find_running_window(name)
>     if win:
>         return focus_result(win)
>
>     note = None
>     try:
>         app = apps.find_app(name)
>     except Exception as error:  # the Start-menu list could not be read: carry on with the website fallback
>         app, note = None, "could not check installed apps: %s" % error
>     if app:
>         win = find_running_window(app["name"])  # "calculater" -> Calculator, which may already be open
>         if win:
>             return focus_result(win)
>         try:
>             started = apps.launch(app["name"])
>         except Exception as error:  # could not start it: fall back to the website below
>             started, note = None, "could not start %s: %s" % (app["name"], error)
>         if started:
>             if wait:
>                 window.wait_for_window(app["name"], timeout=wait)
>             return {"ok": True, "action": "launched", "detail": app["name"]}
>
>     url = load_websites().get(normalize(name))
>     if url:
>         apps.open_url(url)
>         result = {"ok": True, "action": "opened_website", "detail": url}
>     else:
>         url = "https://www.google.com/search?q=" + urllib.parse.quote_plus(name)
>         apps.open_url(url)
>         result = {"ok": True, "action": "searched_web", "detail": url}
>     if note:
>         result["note"] = note
>     return result
>
>
> ACTIONS["apps.open_app"] = open_app
> apps.open_app = open_app
>
> # --------------------------------------------------------------- run / listing
>
>
> def list_actions():
>     """Every action name with a one-line description, sorted."""
>     return {name: (fn.__doc__ or "").splitlines()[0] for name, fn in sorted(ACTIONS.items())}
>
>
> def run(action, *args, confirm=True, log=True, **kwargs):
>     """Run an action by name, e.g. run('mouse.click', 500, 300).
>
>     - Dangerous actions (delete, shutdown, restart, kill, close_window) ask the user first;
>       if nobody can answer, they are refused (PermissionError). confirm=False skips the question.
>     - Every call is written to control/logs/actions.log (log=False to skip).
>     """
>     if action not in ACTIONS:
>         close = difflib.get_close_matches(action, ACTIONS, n=3)
>         raise KeyError("unknown action %r%s" % (action, ("; did you mean " + ", ".join(close)) if close else ""))
>     short = action.split(".")[-1]
>     if confirm:
>         safe = _module("control", "safe_mode")
>         if not safe.confirm_action(short, "Run %s?" % action):
>             raise PermissionError("%s was not confirmed" % action)
>     try:
>         result = ACTIONS[action](*args, **kwargs)
>     except Exception as error:
>         if log:
>             _module("control", "action_log").log_action(action, {"args": args, "kwargs": kwargs}, "ERROR: %s" % error)
>         raise
>     if log:
>         _module("control", "action_log").log_action(action, {"args": args, "kwargs": kwargs}, result)
>     return result
>
>
> __all__ = ["ACTIONS", "run", "list_actions", "open_app"] + list(MANIFEST)
>
> if __name__ == "__main__":
>     actions = list_actions()
>     print("%d actions available:\n" % len(actions))
>     for key, doc in actions.items():
>         print("  %-32s %s" % (key, doc[:70]))
> ```
