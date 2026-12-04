---
title: "open_url.py"
aliases:
  - "open_url.py"
  - "open_url"
type: "code-file"
project-folder: "apps"
path: "apps/open_url.py"
source: "C:\\Users\\samir\\OneDrive\\Desktop\\BBT\\Voice-Controlled PC Assistant\\apps\\open_url.py"
lines: 25
functions:
  - "open_url"
windows-api: []
libraries: []
tested-by:
  - "[[tests/test_apps]]"
  - "[[tests/test_open_app]]"
  - "[[tests/test_pc_control]]"
concepts:
  - "[[06 - Concepts/webbrowser]]"
  - "[[06 - Concepts/Input validation]]"
  - "[[06 - Concepts/Standalone file and demo guard]]"
tags:
  - "voice-pc-assistant"
  - "code"
  - "folder/apps"
---
# open_url.py

> Opens a web address in the default browser.

Part of [[03 - Folder overviews/Folder - apps|the apps folder]] · Project path `apps/open_url.py` · Python 3.11 · 25 lines · **standalone file**: it imports no other project file.

## What it does
Opens a web address in the default browser.

## Functions
| Function | Signature | Meaning |
|---|---|---|
| `open_url` | `open_url(url)` | the address that was opened. |

## How it works
'https://' is added when missing, then Python's webbrowser module hands the address to the default browser. Only http and https are accepted, so file:, ftp:, javascript: and ms-settings: addresses can never be opened this way.

<!-- concepts:start -->
## Concepts explained

> [!info] What this section is
> It explains, in plain language, every tool, library and Windows idea this file relies on. For each one you get **what it is**, then **exactly how this file uses it**, with the real lines of code. Longer versions with examples and common mistakes are in the concept notes (folder `06 - Concepts`).

**In this file:** [[06 - Concepts/webbrowser|webbrowser]] · [[06 - Concepts/Input validation|Input validation]] · [[06 - Concepts/Standalone file and demo guard|The standalone file and its demo guard]]

### 1. webbrowser

**What it is.** `webbrowser.open(url)` asks Windows to open an address in your **default browser**, in a new tab or window, and returns `True` if it could. The program gets no control over the page afterwards - it only opens it. That is why `open_url` and `open_default_browser` are the simple, last-step way to show a website, while the `browser` folder (Playwright) is used when the assistant must click and type on the page.

**How this file uses it.** `webbrowser.open(url)` hands the address to the default browser. The function first adds `https://` when missing and accepts only `http`/`https`. If `open` returns `False` (no browser), it raises `RuntimeError('could not open the default browser')`.

**In the code:**

```python
# line 19
    if not webbrowser.open(url):
```

*Full explanation with example and common mistakes: [[06 - Concepts/webbrowser|webbrowser]].*

### 2. Input validation

**What it is.** *Check first, act second.* Before a function presses a key, moves the cursor, deletes a file or starts a program, it checks that every argument makes sense. A wrong command then stops with a clear error message instead of doing something half-way or something unwanted. The checks use `isinstance(...)` and `raise TypeError(...)` / `raise ValueError(...)`.

**How this file uses it.** Before anything is done, the file checks its arguments and raises a clear error for a wrong one. The errors it can raise by itself are listed below.

- line 12: `ValueError` - url is empty
- line 16: `ValueError` - only http and https addresses are allowed, got ...
- line 20: `RuntimeError` - could not open the default browser

*Full explanation with example and common mistakes: [[06 - Concepts/Input validation|Input validation]].*

### 3. The standalone file and its demo guard

**What it is.** Every project file ends with `if __name__ == "__main__":` followed by a small demo. Python sets the special name `__name__` to `"__main__"` only when the file is **run directly** (`python click.py`). When another program loads the file, `__name__` is the module's name and the block is skipped. So one file can be both a **library** (other code calls its functions) and a **runnable demo**.

**How this file uses it.** The file ends with a demo that runs only when you start the file directly. Because the file imports no other project file, it works alone.

```python
# line 24
if __name__ == "__main__":
    print(open_url("example.com"))
```

*Full explanation with example and common mistakes: [[06 - Concepts/Standalone file and demo guard|Standalone file and demo guard]].*

<!-- concepts:end -->

## Windows API and libraries used
- Only the Python 3.11 standard library; no Windows API call and no third-party library.
- No network call is made by the code in this file.

## Errors it handles
Empty text raises ValueError; another scheme raises ValueError; no browser raises RuntimeError.

## How to call it
```python
pc.apps.open_url('youtube.com')
```

Names in [[04 - pc_control/pc_control|pc_control.py]]:

| Direct call | Guarded call with logging | Function in this file |
|---|---|---|
| `pc.apps.open_url(...)` | `pc.run("apps.open_url", ...)` | `open_url()` |

## Run this file alone
```powershell
cd apps
python open_url.py
```
Most demos wait 3 seconds first, so you can click into a text box; the demo then uses the real mouse, keyboard or screen.

## Core code
```python
def open_url(url):
    if not isinstance(url, str) or not url.strip():
        raise ValueError("url is empty")
    url = url.strip()
    if "://" in url:
        if url.split("://", 1)[0].lower() not in ("http", "https"):
            raise ValueError("only http and https addresses are allowed, got %r" % url)
    else:
        url = "https://" + url
    if not webbrowser.open(url):
        raise RuntimeError("could not open the default browser")
    return url
```

> [!example]- Full code of open_url.py (25 lines)
> ```python
> """open_url.py - open a web address in the default browser.
>
> Standalone file. Run it with:  python open_url.py
> open_url("youtube.com")  -> https://youtube.com opens in your default browser
> Needs nothing except Python.
> """
> import webbrowser
>
>
> def open_url(url):
>     if not isinstance(url, str) or not url.strip():
>         raise ValueError("url is empty")
>     url = url.strip()
>     if "://" in url:
>         if url.split("://", 1)[0].lower() not in ("http", "https"):
>             raise ValueError("only http and https addresses are allowed, got %r" % url)
>     else:
>         url = "https://" + url
>     if not webbrowser.open(url):
>         raise RuntimeError("could not open the default browser")
>     return url
>
>
> if __name__ == "__main__":
>     print(open_url("example.com"))
> ```

## Tests
Checked by [[tests/test_apps|test_apps.py]], [[tests/test_open_app|test_open_app.py]], [[tests/test_pc_control|test_pc_control.py]]. See [[02 - Overview/Tests overview]].

## Related
- [[browser/open_default_browser]] - the same idea
- [[browser/goto_url]] - navigate the assistant's own browser
- Same folder: [[apps/scan_apps]], [[apps/find_app]], [[apps/launch]], [[apps/is_running]], [[apps/kill]], [[apps/open_file]], [[apps/open_folder]]
- Folder overview: [[03 - Folder overviews/Folder - apps]] · Home: [[00 - MAIN INFO]]
