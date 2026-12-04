---
title: "open_app"
type: "function"
defined-in: "pc_control.py"
tests:
  - "[[tests/test_open_app]]"
tags:
  - "voice-pc-assistant"
  - "pc_control"
  - "key-feature"
---
# open_app

> `pc.open_app(name, wait=0)` - the heart of the "open YouTube" use case. It walks a fixed chain and stops at the first step that applies.

Defined in [[04 - pc_control/pc_control]] (`pc_control.py`). Tested in depth by [[tests/test_open_app]] (120 tests) - this is the one functionality tested for every case.

## The decision chain

| Step | What it checks | What it does -> result action |
|---|---|---|
| 0. Clean the input | Text only; remove one pair of quotes; not empty; at most 200 characters; no control characters | TypeError / ValueError on bad input |
| 1. A web address? | Contains `://` (only http/https allowed), or looks like a domain such as `youtube.com` or `localhost:3000` (a file name such as `notes.txt` is not a domain) | Opens it in the default browser -> `opened_website` |
| 2. Already running? | A window whose program name matches (`chrome.exe`), or whose title has the name as a whole part (`Code With Harry - YouTube - Brave` contains `YouTube`) | Focuses it, restoring it first if minimized -> `focused` |
| 3. Installed? | `pc.apps.find_app` (fuzzy). If the app found is already open, it is focused instead of started again | Launches it, optionally waits for its window -> `launched` |
| 4. A known website? | 40 built-in names plus `data/websites.json` | Opens the website -> `opened_website` |
| 5. Anything else | - | Google search for the words, URL-encoded -> `searched_web` |

## The result
A dictionary `{'ok', 'action', 'detail'}`. `action` is one of `focused`, `launched`, `opened_website`, `searched_web`. `foreground` is added when a window was focused, and `note` when a step was skipped (for example the app could not be started, so the website was used).

If the list of installed apps cannot be read, or an app cannot be started, the chain does not fail: it continues with the website step.

## Examples

| You say | Situation | Result action |
|---|---|---|
| `calculator` | not open | `launched` |
| `calculator` | already open (even minimized) | `focused` - never a second copy |
| `calculater` | misspelled, Calculator open | `focused` |
| `youtube.com` | - | `opened_website` |
| `youtube` | not installed as an app | `opened_website` (https://www.youtube.com) |
| `zzz qqq xyz` | unknown | `searched_web` |
| `ftp://x.com` | unsafe address | ValueError - nothing opens |

## Core code
```python
def find_running_window(name):
    wanted = normalize(name)
    if len(wanted) < 2:
        return None
    by_process, by_title = None, None
    for w in window.list_windows():
        title = w["title"]
        if title == "Program Manager":
            continue
        process = normalize(w["process"].rsplit(".", 1)[0]) if w["process"] else ""
        if by_process is None and process and (process == wanted or (len(wanted) >= 3 and process.startswith(wanted))):
            by_process = w
        parts = [normalize(p) for p in SEPARATORS.split(title)] + [normalize(title)]
        if by_title is None and wanted in parts:
            by_title = w
    return by_process or by_title

def focus_result(win):
    foreground = window.focus_window(win["hwnd"])
    if win["state"] == "minimized":
        window.restore_window(win["hwnd"])
        foreground = window.focus_window(win["hwnd"])
    return {"ok": True, "action": "focused", "detail": win["title"], "foreground": bool(foreground)}

def open_app(name, wait=0):
    if not isinstance(name, str):
        raise TypeError("app name must be text, got %r" % (name,))
    name = name.strip()
    if len(name) >= 2 and name[0] == name[-1] and name[0] in "\"'":  # remove ONE matching pair of quotes
        name = name[1:-1].strip()
    if not name:
        raise ValueError("app name is empty")
    if len(name) > MAX_NAME_LENGTH:
        raise ValueError("app name is too long (limit %d characters)" % MAX_NAME_LENGTH)
    if any(ord(c) < 32 for c in name):
        raise ValueError("app name contains control characters")

    if "://" in name:  # the user said a full web address
        if name.split("://", 1)[0].lower() not in ("http", "https"):
            raise ValueError("only http and https addresses are allowed, got %r" % name)
        return {"ok": True, "action": "opened_website", "detail": apps.open_url(name)}
    if looks_like_web_address(name):
        return {"ok": True, "action": "opened_website", "detail": apps.open_url(name)}

    win = find_running_window(name)
    if win:
        return focus_result(win)

    note = None
    try:
        app = apps.find_app(name)
    except Exception as error:  # the Start-menu list could not be read: carry on with the website fallback
        app, note = None, "could not check installed apps: %s" % error
    if app:
        win = find_running_window(app["name"])  # "calculater" -> Calculator, which may already be open
        if win:
            return focus_result(win)
        try:
            started = apps.launch(app["name"])
        except Exception as error:  # could not start it: fall back to the website below
            started, note = None, "could not start %s: %s" % (app["name"], error)
        if started:
            if wait:
                window.wait_for_window(app["name"], timeout=wait)
            return {"ok": True, "action": "launched", "detail": app["name"]}

    url = load_websites().get(normalize(name))
    if url:
        apps.open_url(url)
        result = {"ok": True, "action": "opened_website", "detail": url}
    else:
        url = "https://www.google.com/search?q=" + urllib.parse.quote_plus(name)
        apps.open_url(url)
        result = {"ok": True, "action": "searched_web", "detail": url}
    if note:
        result["note"] = note
    return result
```

## Related
- [[apps/find_app]] · [[apps/launch]] · [[apps/open_url]] · [[window/list_windows]] · [[window/focus_window]] · [[window/restore_window]]
- [[04 - pc_control/run]] - how it is called with logging
- Home: [[00 - MAIN INFO]]
