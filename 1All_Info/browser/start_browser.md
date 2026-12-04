---
title: "start_browser.py"
aliases:
  - "start_browser.py"
  - "start_browser"
type: "code-file"
project-folder: "browser"
path: "browser/start_browser.py"
source: "C:\\Users\\samir\\OneDrive\\Desktop\\BBT\\Voice-Controlled PC Assistant\\browser\\start_browser.py"
lines: 71
functions:
  - "is_running"
  - "find_browser"
  - "start_browser"
windows-api: []
libraries: []
tested-by:
  - "[[tests/test_browser]]"
  - "[[tests/test_pc_control]]"
concepts:
  - "[[06 - Concepts/subprocess]]"
  - "[[06 - Concepts/urllib]]"
  - "[[06 - Concepts/os module and paths]]"
  - "[[06 - Concepts/time - pausing and polling]]"
  - "[[06 - Concepts/Input validation]]"
  - "[[06 - Concepts/Standalone file and demo guard]]"
tags:
  - "voice-pc-assistant"
  - "code"
  - "folder/browser"
---
# start_browser.py

> Starts the assistant's own browser that the other browser files control.

Part of [[03 - Folder overviews/Folder - browser|the browser folder]] · Project path `browser/start_browser.py` · Python 3.11 · 71 lines · **standalone file**: it imports no other project file.

## What it does
Starts the assistant's own browser that the other browser files control.

## Functions
| Function | Signature | Meaning |
|---|---|---|
| `start_browser` | `start_browser(url=None, browser=None, port=PORT)` | the port. |
| `find_browser` | `find_browser(name=None)` | path of Chrome, Edge or Brave. |
| `is_running` | `is_running(port=PORT)` | whether the assistant browser answers. |

## How it works
Looks for chrome.exe, msedge.exe or brave.exe in the Program Files folders, then starts it with --remote-debugging-port, --user-data-dir (the profile), --no-first-run, --no-default-browser-check and --disable-sync. It waits up to 10 seconds until the debugging port answers. If the browser already runs and a url is given, the page opens in a new tab (through the /json/new endpoint) instead of starting a second browser.

<!-- concepts:start -->
## Concepts explained

> [!info] What this section is
> It explains, in plain language, every tool, library and Windows idea this file relies on. For each one you get **what it is**, then **exactly how this file uses it**, with the real lines of code. Longer versions with examples and common mistakes are in the concept notes (folder `06 - Concepts`).

**In this file:** [[06 - Concepts/subprocess|subprocess]] · [[06 - Concepts/urllib|urllib (talking to a local web address)]] · [[06 - Concepts/os module and paths|os and os.path (files and folders)]] · [[06 - Concepts/time - pausing and polling|time: pausing and polling]] · [[06 - Concepts/Input validation|Input validation]] · [[06 - Concepts/Standalone file and demo guard|The standalone file and its demo guard]]

### 1. subprocess

**What it is.** `subprocess` is the Python module for starting another program from your own program. Python launches the other program as a separate *process*, can wait for it to finish, and can collect what it printed (its *standard output*), what it complained about (its *standard error*) and a number saying how it ended (its *exit code*). It is how a Python file can use tools that Python itself does not have, such as Windows PowerShell or `shutdown.exe`.

**How this file uses it.** `subprocess.Popen([...])` starts the browser (Chrome, Edge or Brave) with the flags `--remote-debugging-port=9222`, `--user-data-dir=<profile folder>`, `--no-first-run`, `--no-default-browser-check` and `--disable-sync`, followed by the address to open. `Popen` returns at once, so the browser keeps running after the function ends; the function then checks the debugging port until it answers.

**The call on line 59, explained** (`subprocess.Popen`):

| Part of the command | Meaning |
|---|---|
| `subprocess.Popen` | starts the program and does **not** wait for it |

*Full explanation with example and common mistakes: [[06 - Concepts/subprocess|subprocess]].*

### 2. urllib (talking to a local web address)

**What it is.** `urllib.request.urlopen(address)` fetches a web address and `urllib.parse.quote_plus(text)` makes text safe to put inside an address. In this project `urllib.request` talks only to the assistant's *own* browser on this PC (`http://127.0.0.1:9222`, the debugging port) to ask whether it is running and to open a tab. `urllib.parse.quote_plus` builds the Google search address when a name is not an app or a known site.

**How this file uses it.** `is_running(port)` asks the assistant browser itself: `urllib.request.urlopen("http://127.0.0.1:9222/json/version", timeout=1)` - an answer means the browser is up. When the browser already runs and an address is given, `urllib.request.Request("http://127.0.0.1:9222/json/new?<address>", method="PUT")` opens it in a new tab. Both go only to this PC.

**In the code:**

```python
# line 14
import urllib.request

# line 29
        urllib.request.urlopen("http://127.0.0.1:%d/json/version" % port, timeout=1)

# line 53
            request = urllib.request.Request("http://127.0.0.1:%d/json/new?%s" % (port, target), method="PUT")
```

*Full explanation with example and common mistakes: [[06 - Concepts/urllib|urllib]].*

### 3. os and os.path (files and folders)

**What it is.** The `os` module talks to the operating system about files, folders and processes. `os.path` builds and checks file paths. The project uses it to create folders, walk through a folder tree, open a file with its default program, test whether a path exists, expand `~` to your user folder, and remove temporary files.

**How this file uses it.** Functions used in this file: `os.environ`, `os.path.abspath`, `os.path.dirname`, `os.path.exists`, `os.path.join`.

| Function | What it does |
|---|---|
| `os.environ` | The environment variables of the program. |
| `os.path.abspath` | Turns a path into a full absolute path. |
| `os.path.dirname` | The folder part of a path. |
| `os.path.exists` | True if the path exists. |
| `os.path.join` | Joins path parts with the correct separator. |

**In the code:**

```python
# line 17
PROGRAM_FILES = [os.environ.get("ProgramFiles", r"C:\Program Files"),
                 os.environ.get("ProgramFiles(x86)", r"C:\Program Files (x86)"),
                 os.environ.get("LocalAppData", "")]

# line 41
                path = os.path.join(base, rel)

# line 42
                if os.path.exists(path):

# line 56
    profile = os.path.join(os.path.dirname(os.path.abspath(__file__)), "browser_profile")
```

*Full explanation with example and common mistakes: [[06 - Concepts/os module and paths|os module and paths]].*

### 4. time: pausing and polling

**What it is.** `time.sleep(seconds)` pauses the program, and `time.time()` reads the clock. Together they make two patterns used all over this project: a **short pause** so another program has time to react (for example 0.05 s after moving the cursor), and **polling** - checking something again and again until it is true or a deadline passes (for example waiting for a window to open).

**How this file uses it.** After starting the browser, the code checks up to 50 times whether the debugging port answers, with `time.sleep(0.2)` between checks - at most about 10 seconds - before it reports `RuntimeError('the browser did not start')`.

**In the code:**

```python
# line 66
        time.sleep(0.2)
```

*Full explanation with example and common mistakes: [[06 - Concepts/time - pausing and polling|time - pausing and polling]].*

### 5. Input validation

**What it is.** *Check first, act second.* Before a function presses a key, moves the cursor, deletes a file or starts a program, it checks that every argument makes sense. A wrong command then stops with a clear error message instead of doing something half-way or something unwanted. The checks use `isinstance(...)` and `raise TypeError(...)` / `raise ValueError(...)`.

**How this file uses it.** Before anything is done, the file checks its arguments and raises a clear error for a wrong one. The errors it can raise by itself are listed below.

- line 37: `ValueError` - browser must be one of ..., got ...
- line 44: `FileNotFoundError` - no Chrome, Edge or Brave found
- line 49: `ValueError` - url is empty
- line 67: `RuntimeError` - the browser did not start

*Full explanation with example and common mistakes: [[06 - Concepts/Input validation|Input validation]].*

### 6. The standalone file and its demo guard

**What it is.** Every project file ends with `if __name__ == "__main__":` followed by a small demo. Python sets the special name `__name__` to `"__main__"` only when the file is **run directly** (`python click.py`). When another program loads the file, `__name__` is the module's name and the block is skipped. So one file can be both a **library** (other code calls its functions) and a **runnable demo**.

**How this file uses it.** The file ends with a demo that runs only when you start the file directly. Because the file imports no other project file, it works alone.

```python
# line 70
if __name__ == "__main__":
    print("started on port", start_browser("example.com"))
```

*Full explanation with example and common mistakes: [[06 - Concepts/Standalone file and demo guard|Standalone file and demo guard]].*

<!-- concepts:end -->

## Windows API and libraries used
- Only the Python 3.11 standard library; no Windows API call and no third-party library.
- No network call is made by the code in this file.

## Errors it handles
An unknown browser name or an empty url raises ValueError; no browser installed raises FileNotFoundError; a browser that does not come up raises RuntimeError.

## How to call it
```python
pc.browser.start_browser('youtube.com', browser='edge')
```

Names in [[04 - pc_control/pc_control|pc_control.py]]:

| Direct call | Guarded call with logging | Function in this file |
|---|---|---|
| `pc.browser.start_browser(...)` | `pc.run("browser.start_browser", ...)` | `start_browser()` |

## Run this file alone
```powershell
cd browser
python start_browser.py
```
Most demos wait 3 seconds first, so you can click into a text box; the demo then uses the real mouse, keyboard or screen.

## Core code
```python
def start_browser(url=None, browser=None, port=PORT):
    if url is not None and (not isinstance(url, str) or not url.strip()):
        raise ValueError("url is empty")
    if is_running(port):
        if url:  # already running: show the page in a new tab
            target = url.strip() if "://" in url or url.startswith(("about:", "file:", "data:", "chrome:", "edge:")) else "https://" + url.strip()
            request = urllib.request.Request("http://127.0.0.1:%d/json/new?%s" % (port, target), method="PUT")
            urllib.request.urlopen(request, timeout=5).read()
        return port
    profile = os.path.join(os.path.dirname(os.path.abspath(__file__)), "browser_profile")
    if url and "://" not in url and not url.startswith(("about:", "file:", "data:", "chrome:", "edge:")):
        url = "https://" + url
    subprocess.Popen([
        find_browser(browser), "--remote-debugging-port=%d" % port, "--user-data-dir=" + profile,
        "--no-first-run", "--no-default-browser-check", "--disable-sync", url or "about:blank",
    ])
    for _ in range(50):
        if is_running(port):
            return port
        time.sleep(0.2)
    raise RuntimeError("the browser did not start")
```

> [!example]- Full code of start_browser.py (71 lines)
> ```python
> """start_browser.py - start the assistant's own browser that the other files here can control.
>
> Standalone file. Run it with:  python start_browser.py
> Needs nothing except Python and an installed Chrome, Edge or Brave.
> start_browser()                      -> starts it (or reuses it if already running)
> start_browser("youtube.com")         -> and opens that page
> start_browser(browser="brave")       -> choose 'chrome', 'edge' or 'brave'
> It uses its OWN profile folder (browser_profile, next to this file), so logins such as
> WhatsApp Web or Gmail are remembered between runs and your normal browser is untouched.
> """
> import os
> import subprocess
> import time
> import urllib.request
>
> PORT = 9222
> PROGRAM_FILES = [os.environ.get("ProgramFiles", r"C:\Program Files"),
>                  os.environ.get("ProgramFiles(x86)", r"C:\Program Files (x86)"),
>                  os.environ.get("LocalAppData", "")]
> EXE_PATHS = {
>     "chrome": [r"Google\Chrome\Application\chrome.exe"],
>     "edge": [r"Microsoft\Edge\Application\msedge.exe"],
>     "brave": [r"BraveSoftware\Brave-Browser\Application\brave.exe"],
> }
>
>
> def is_running(port=PORT):
>     try:
>         urllib.request.urlopen("http://127.0.0.1:%d/json/version" % port, timeout=1)
>         return True
>     except Exception:
>         return False
>
>
> def find_browser(name=None):
>     if name and name not in EXE_PATHS:
>         raise ValueError("browser must be one of %s, got %r" % (sorted(EXE_PATHS), name))
>     for key in ([name] if name else ["chrome", "edge", "brave"]):
>         for base in PROGRAM_FILES:
>             for rel in EXE_PATHS[key]:
>                 path = os.path.join(base, rel)
>                 if os.path.exists(path):
>                     return path
>     raise FileNotFoundError("no Chrome, Edge or Brave found")
>
>
> def start_browser(url=None, browser=None, port=PORT):
>     if url is not None and (not isinstance(url, str) or not url.strip()):
>         raise ValueError("url is empty")
>     if is_running(port):
>         if url:  # already running: show the page in a new tab
>             target = url.strip() if "://" in url or url.startswith(("about:", "file:", "data:", "chrome:", "edge:")) else "https://" + url.strip()
>             request = urllib.request.Request("http://127.0.0.1:%d/json/new?%s" % (port, target), method="PUT")
>             urllib.request.urlopen(request, timeout=5).read()
>         return port
>     profile = os.path.join(os.path.dirname(os.path.abspath(__file__)), "browser_profile")
>     if url and "://" not in url and not url.startswith(("about:", "file:", "data:", "chrome:", "edge:")):
>         url = "https://" + url
>     subprocess.Popen([
>         find_browser(browser), "--remote-debugging-port=%d" % port, "--user-data-dir=" + profile,
>         "--no-first-run", "--no-default-browser-check", "--disable-sync", url or "about:blank",
>     ])
>     for _ in range(50):
>         if is_running(port):
>             return port
>         time.sleep(0.2)
>     raise RuntimeError("the browser did not start")
>
>
> if __name__ == "__main__":
>     print("started on port", start_browser("example.com"))
> ```

## Tests
Checked by [[tests/test_browser|test_browser.py]], [[tests/test_pc_control|test_pc_control.py]]. See [[02 - Overview/Tests overview]].

## Related
- [[browser/stop_browser]] - closes it
- [[browser/goto_url]] - first thing to do after starting
- Same folder: [[browser/stop_browser]], [[browser/open_default_browser]], [[browser/goto_url]], [[browser/click_element]], [[browser/type_in_element]], [[browser/wait_for_element]], [[browser/new_tab]], [[browser/close_tab]], [[browser/switch_tab]], [[browser/read_page_text]]
- Folder overview: [[03 - Folder overviews/Folder - browser]] · Home: [[00 - MAIN INFO]]
