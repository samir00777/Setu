---
title: "open_default_browser.py"
aliases:
  - "open_default_browser.py"
  - "open_default_browser"
type: "code-file"
project-folder: "browser"
path: "browser/open_default_browser.py"
source: "C:\\Users\\samir\\OneDrive\\Desktop\\BBT\\Voice-Controlled PC Assistant\\browser\\open_default_browser.py"
lines: 25
functions:
  - "open_default_browser"
windows-api: []
libraries: []
tested-by:
  - "[[tests/test_browser]]"
  - "[[tests/test_pc_control]]"
concepts:
  - "[[06 - Concepts/webbrowser]]"
  - "[[06 - Concepts/Input validation]]"
  - "[[06 - Concepts/Standalone file and demo guard]]"
tags:
  - "voice-pc-assistant"
  - "code"
  - "folder/browser"
---
# open_default_browser.py

> Opens a web address in your normal default browser - the fallback when an app is not installed.

Part of [[03 - Folder overviews/Folder - browser|the browser folder]] · Project path `browser/open_default_browser.py` · Python 3.11 · 25 lines · **standalone file**: it imports no other project file.

## What it does
Opens a web address in your normal default browser - the fallback when an app is not installed.

## Functions
| Function | Signature | Meaning |
|---|---|---|
| `open_default_browser` | `open_default_browser(url='about:blank')` | the address opened. |

## How it works
Same safe rules as open_url: https:// is added, only http/https (or about:blank) are accepted, and the standard webbrowser module opens it.

<!-- concepts:start -->
## Concepts explained

> [!info] What this section is
> It explains, in plain language, every tool, library and Windows idea this file relies on. For each one you get **what it is**, then **exactly how this file uses it**, with the real lines of code. Longer versions with examples and common mistakes are in the concept notes (folder `06 - Concepts`).

**In this file:** [[06 - Concepts/webbrowser|webbrowser]] · [[06 - Concepts/Input validation|Input validation]] · [[06 - Concepts/Standalone file and demo guard|The standalone file and its demo guard]]

### 1. webbrowser

**What it is.** `webbrowser.open(url)` asks Windows to open an address in your **default browser**, in a new tab or window, and returns `True` if it could. The program gets no control over the page afterwards - it only opens it. That is why `open_url` and `open_default_browser` are the simple, last-step way to show a website, while the `browser` folder (Playwright) is used when the assistant must click and type on the page.

**How this file uses it.** Same rules as `open_url`: `https://` is added (except for `about:blank`), only `http`/`https` are accepted, and `webbrowser.open` opens it; a `False` answer raises `RuntimeError`.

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
    print(open_default_browser("example.com"))
```

*Full explanation with example and common mistakes: [[06 - Concepts/Standalone file and demo guard|Standalone file and demo guard]].*

<!-- concepts:end -->

## Windows API and libraries used
- Only the Python 3.11 standard library; no Windows API call and no third-party library.
- No network call is made by the code in this file.

## Errors it handles
Empty url or another scheme raises ValueError; no browser raises RuntimeError.

## How to call it
```python
pc.browser.open_default_browser('github.com')
```

Names in [[04 - pc_control/pc_control|pc_control.py]]:

| Direct call | Guarded call with logging | Function in this file |
|---|---|---|
| `pc.browser.open_default_browser(...)` | `pc.run("browser.open_default_browser", ...)` | `open_default_browser()` |

## Run this file alone
```powershell
cd browser
python open_default_browser.py
```
Most demos wait 3 seconds first, so you can click into a text box; the demo then uses the real mouse, keyboard or screen.

## Core code
```python
def open_default_browser(url="about:blank"):
    if not isinstance(url, str) or not url.strip():
        raise ValueError("url is empty")
    url = url.strip()
    if "://" in url:
        if url.split("://", 1)[0].lower() not in ("http", "https"):
            raise ValueError("only http and https addresses are allowed, got %r" % url)
    elif url != "about:blank":
        url = "https://" + url
    if not webbrowser.open(url):
        raise RuntimeError("could not open the default browser")
    return url
```

> [!example]- Full code of open_default_browser.py (25 lines)
> ```python
> """open_default_browser.py - open a web address in your normal default browser.
>
> Standalone file. Run it with:  python open_default_browser.py
> Needs nothing except Python. Use this when an app is not installed and the website
> is the fallback. (For full automation use start_browser.py and the files next to it.)
> """
> import webbrowser
>
>
> def open_default_browser(url="about:blank"):
>     if not isinstance(url, str) or not url.strip():
>         raise ValueError("url is empty")
>     url = url.strip()
>     if "://" in url:
>         if url.split("://", 1)[0].lower() not in ("http", "https"):
>             raise ValueError("only http and https addresses are allowed, got %r" % url)
>     elif url != "about:blank":
>         url = "https://" + url
>     if not webbrowser.open(url):
>         raise RuntimeError("could not open the default browser")
>     return url
>
>
> if __name__ == "__main__":
>     print(open_default_browser("example.com"))
> ```

## Tests
Checked by [[tests/test_browser|test_browser.py]], [[tests/test_pc_control|test_pc_control.py]]. See [[02 - Overview/Tests overview]].

## Related
- Same folder: [[browser/start_browser]], [[browser/stop_browser]], [[browser/goto_url]], [[browser/click_element]], [[browser/type_in_element]], [[browser/wait_for_element]], [[browser/new_tab]], [[browser/close_tab]], [[browser/switch_tab]], [[browser/read_page_text]]
- Folder overview: [[03 - Folder overviews/Folder - browser]] · Home: [[00 - MAIN INFO]]
