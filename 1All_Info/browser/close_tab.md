---
title: "close_tab.py"
aliases:
  - "close_tab.py"
  - "close_tab"
type: "code-file"
project-folder: "browser"
path: "browser/close_tab.py"
source: "C:\\Users\\samir\\OneDrive\\Desktop\\BBT\\Voice-Controlled PC Assistant\\browser\\close_tab.py"
lines: 102
functions:
  - "fix_url"
  - "connect"
  - "target_id"
  - "remember"
  - "forget"
  - "active_page"
  - "close_tab"
windows-api: []
libraries:
  - "playwright"
tested-by:
  - "[[tests/test_browser]]"
  - "[[tests/test_pc_control]]"
concepts:
  - "[[06 - Concepts/Playwright and CDP]]"
  - "[[06 - Concepts/os module and paths]]"
  - "[[06 - Concepts/try except finally]]"
  - "[[06 - Concepts/Input validation]]"
  - "[[06 - Concepts/Standalone file and demo guard]]"
tags:
  - "voice-pc-assistant"
  - "code"
  - "folder/browser"
---
# close_tab.py

> Closes a tab.

Part of [[03 - Folder overviews/Folder - browser|the browser folder]] · Project path `browser/close_tab.py` · Python 3.11 · 102 lines · **standalone file**: it imports no other project file.

## What it does
Closes a tab.

## Functions
| Function | Signature | Meaning |
|---|---|---|
| `close_tab` | `close_tab(index=None)` | True. No index closes the active tab. |

## How it works
Closes the chosen page and forgets the remembered active tab, so the next action picks the visible one.

<!-- concepts:start -->
## Concepts explained

> [!info] What this section is
> It explains, in plain language, every tool, library and Windows idea this file relies on. For each one you get **what it is**, then **exactly how this file uses it**, with the real lines of code. Longer versions with examples and common mistakes are in the concept notes (folder `06 - Concepts`).

**In this file:** [[06 - Concepts/Playwright and CDP|Playwright and the browser debugging port]] · [[06 - Concepts/os module and paths|os and os.path (files and folders)]] · [[06 - Concepts/try except finally|try / except / finally]] · [[06 - Concepts/Input validation|Input validation]] · [[06 - Concepts/Standalone file and demo guard|The standalone file and its demo guard]]

### 1. Playwright and the browser debugging port

**What it is.** Playwright controls a web browser like a person: open an address, click something by its text, type into a box, wait for an element, read the page text, switch tabs. The assistant does not call any web API; it only drives the page. To make this possible, `start_browser.py` starts Chrome, Edge or Brave with a **debugging port** (`--remote-debugging-port=9222`) and its own **profile folder** (`--user-data-dir`). Every other browser file then *connects* to that port with `connect_over_cdp("http://127.0.0.1:9222")`, does one job and disconnects.

**How this file uses it.** `page.close()` closes the chosen tab (`pages[index]`, or the active one), then `forget()` deletes the remembered tab id so the next action picks the visible tab. `connect(p)` attaches to the browser on port 9222 (`p.chromium.connect_over_cdp("http://127.0.0.1:9222")`) and raises `RuntimeError('no assistant browser is running - call start_browser() first')` if nothing answers; `active_page(browser)` picks the remembered tab.

**In the code:**

```python
# line 10
from playwright.sync_api import sync_playwright

# line 25
        return p.chromium.connect_over_cdp("http://127.0.0.1:%d" % port)

# line 35
    session = page.context.new_cdp_session(page)

# line 81
            if page.evaluate("document.visibilityState") == "visible":

# line 93
    with sync_playwright() as p:
```

*Full explanation with example and common mistakes: [[06 - Concepts/Playwright and CDP|Playwright and CDP]].*

### 2. os and os.path (files and folders)

**What it is.** The `os` module talks to the operating system about files, folders and processes. `os.path` builds and checks file paths. The project uses it to create folders, walk through a folder tree, open a file with its default program, test whether a path exists, expand `~` to your user folder, and remove temporary files.

**How this file uses it.** Functions used in this file: `os.path.abspath`, `os.path.dirname`, `os.path.join`, `os.remove`.

| Function | What it does |
|---|---|
| `os.path.abspath` | Turns a path into a full absolute path. |
| `os.path.dirname` | The folder part of a path. |
| `os.path.join` | Joins path parts with the correct separator. |
| `os.remove` | Deletes a file permanently (used only for the project's own temporary files). |

**In the code:**

```python
# line 30
STATE_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "active_tab.txt")

# line 53
        os.remove(STATE_FILE)
```

*Full explanation with example and common mistakes: [[06 - Concepts/os module and paths|os module and paths]].*

### 3. try / except / finally

**What it is.** `try` runs code that might fail. `except` catches a failure, and `finally` is a block that runs **no matter what** - whether the code succeeded, failed or returned early. This project relies on `finally` for one important promise: *whatever you pressed, you let go*. A key, a mouse button, a clipboard, a temporary file or a browser connection is always released, even if an error happens in the middle.

**How this file uses it.** The `try ... finally` blocks below make sure something is always put back or cleaned up - a pressed key or button, a clipboard, a temporary file, a debugging session - even when an error happens in the middle.

```python
# line 36
    try:
        return session.send("Target.getTargetInfo")["targetInfo"]["targetId"]
    finally:
        session.detach()
```

*Full explanation with example and common mistakes: [[06 - Concepts/try except finally|try except finally]].*

### 4. Input validation

**What it is.** *Check first, act second.* Before a function presses a key, moves the cursor, deletes a file or starts a program, it checks that every argument makes sense. A wrong command then stops with a clear error message instead of doing something half-way or something unwanted. The checks use `isinstance(...)` and `raise TypeError(...)` / `raise ValueError(...)`.

**How this file uses it.** Before anything is done, the file checks its arguments and raises a clear error for a wrong one. The errors it can raise by itself are listed below.

- line 27: `RuntimeError` - no assistant browser is running - call start_browser() first
- line 92: `TypeError` - index must be a whole number or None, got ...

*Full explanation with example and common mistakes: [[06 - Concepts/Input validation|Input validation]].*

### 5. The standalone file and its demo guard

**What it is.** Every project file ends with `if __name__ == "__main__":` followed by a small demo. Python sets the special name `__name__` to `"__main__"` only when the file is **run directly** (`python click.py`). When another program loads the file, `__name__` is the module's name and the block is skipped. So one file can be both a **library** (other code calls its functions) and a **runnable demo**.

**How this file uses it.** The file ends with a demo that runs only when you start the file directly. Because the file imports no other project file, it works alone.

```python
# line 101
if __name__ == "__main__":
    print(close_tab())
```

*Full explanation with example and common mistakes: [[06 - Concepts/Standalone file and demo guard|Standalone file and demo guard]].*

<!-- concepts:end -->

## Windows API and libraries used
- **Third-party libraries:** `playwright`
- No network call is made by the code in this file.

## Errors it handles
A non-integer index raises TypeError; an index that does not exist raises IndexError.

## How to call it
```python
pc.browser.close_tab()      # the active one
pc.browser.close_tab(2)
```

Names in [[04 - pc_control/pc_control|pc_control.py]]:

| Direct call | Guarded call with logging | Function in this file |
|---|---|---|
| `pc.browser.close_tab(...)` | `pc.run("browser.close_tab", ...)` | `close_tab()` |

## Run this file alone
```powershell
cd browser
python close_tab.py
```
Most demos wait 3 seconds first, so you can click into a text box; the demo then uses the real mouse, keyboard or screen.

## Core code
```python
def close_tab(index=None):
    if index is not None and (isinstance(index, bool) or not isinstance(index, int)):
        raise TypeError("index must be a whole number or None, got %r" % (index,))
    with sync_playwright() as p:
        browser = connect(p)
        page = active_page(browser) if index is None else browser.contexts[0].pages[index]
        page.close()
        forget()
        return True
```

> [!example]- Full code of close_tab.py (102 lines)
> ```python
> """close_tab.py - close a tab of the assistant's browser.
>
> Standalone file. Run it with:  python close_tab.py
> Needs playwright (already installed) and start_browser.py to have been run.
> close_tab()      -> closes the tab you are looking at
> close_tab(2)     -> closes tab number 2 (0 = first tab)
> """
> import os
>
> from playwright.sync_api import sync_playwright
>
> PORT = 9222  # the port start_browser.py opens
>
>
> def fix_url(url):
>     """Add https:// when the address has no scheme (about:blank and file: are left alone)."""
>     if "://" in url or url.startswith(("about:", "file:", "data:", "chrome:", "edge:")):
>         return url
>     return "https://" + url
>
>
> def connect(p, port=PORT):
>     """Attach to the browser that start_browser.py started."""
>     try:
>         return p.chromium.connect_over_cdp("http://127.0.0.1:%d" % port)
>     except Exception:
>         raise RuntimeError("no assistant browser is running - call start_browser() first")
>
>
> STATE_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "active_tab.txt")
>
>
> def target_id(page):
>     """The browser's own id of a tab (stays the same while the tab lives)."""
>     session = page.context.new_cdp_session(page)
>     try:
>         return session.send("Target.getTargetInfo")["targetInfo"]["targetId"]
>     finally:
>         session.detach()
>
>
> def remember(page):
>     """Remember this tab as the one the assistant works on (until another one is chosen)."""
>     try:
>         with open(STATE_FILE, "w", encoding="utf-8") as f:
>             f.write(target_id(page))
>     except Exception:
>         pass
>
>
> def forget():
>     try:
>         os.remove(STATE_FILE)
>     except OSError:
>         pass
>
>
> def active_page(browser):
>     """The tab the assistant works on: the one it last opened or switched to; if that is gone,
>     the tab you are looking at; failing that, the newest tab."""
>     pages = browser.contexts[0].pages
>     if not pages:
>         page = browser.contexts[0].new_page()
>         remember(page)
>         return page
>     try:
>         with open(STATE_FILE, encoding="utf-8") as f:
>             wanted = f.read().strip()
>     except OSError:
>         wanted = ""
>     if wanted:
>         for page in pages:
>             try:
>                 if target_id(page) == wanted:
>                     return page
>             except Exception:
>                 pass
>     chosen = pages[-1]
>     for page in pages:
>         try:
>             if page.evaluate("document.visibilityState") == "visible":
>                 chosen = page
>                 break
>         except Exception:
>             pass
>     remember(chosen)
>     return chosen
>
>
> def close_tab(index=None):
>     if index is not None and (isinstance(index, bool) or not isinstance(index, int)):
>         raise TypeError("index must be a whole number or None, got %r" % (index,))
>     with sync_playwright() as p:
>         browser = connect(p)
>         page = active_page(browser) if index is None else browser.contexts[0].pages[index]
>         page.close()
>         forget()
>         return True
>
>
> if __name__ == "__main__":
>     print(close_tab())
> ```

## Tests
Checked by [[tests/test_browser|test_browser.py]], [[tests/test_pc_control|test_pc_control.py]]. See [[02 - Overview/Tests overview]].

## Related
- Same folder: [[browser/start_browser]], [[browser/stop_browser]], [[browser/open_default_browser]], [[browser/goto_url]], [[browser/click_element]], [[browser/type_in_element]], [[browser/wait_for_element]], [[browser/new_tab]], [[browser/switch_tab]], [[browser/read_page_text]]
- Folder overview: [[03 - Folder overviews/Folder - browser]] · Home: [[00 - MAIN INFO]]
