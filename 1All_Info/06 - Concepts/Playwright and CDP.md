---
title: "Playwright and the browser debugging port"
aliases:
  - "Playwright and the browser debugging port"
  - "Playwright and CDP"
type: "concept"
kind: "Third-party library"
used-in-files: 10
tags:
  - "voice-pc-assistant"
  - "concept"
---
# Playwright and the browser debugging port

> Playwright controls a web browser like a person: open an address, click something by its text, type into a box, wait for an element, read the page text, switch tabs.

*Third-party library* · used by **10** files of this project · [[06 - Concepts/Concepts index|all concepts]] · Home: [[00 - MAIN INFO]]

## What it is
Playwright controls a web browser like a person: open an address, click something by its text, type into a box, wait for an element, read the page text, switch tabs. The assistant does not call any web API; it only drives the page. To make this possible, `start_browser.py` starts Chrome, Edge or Brave with a **debugging port** (`--remote-debugging-port=9222`) and its own **profile folder** (`--user-data-dir`). Every other browser file then *connects* to that port with `connect_over_cdp("http://127.0.0.1:9222")`, does one job and disconnects.

**CDP** is the Chrome DevTools Protocol: the language the browser speaks on the debugging port. Playwright translates its Python calls into CDP commands.

**Own profile.** Logins (WhatsApp Web, Gmail) are kept in `browser/browser_profile` between runs, and your everyday browser is never touched.

**Locators.** `page.locator("css")` or `page.get_by_text("text")` describe *what* to act on; Playwright waits until the element is visible and ready (*auto-waiting*). Timeouts are in **milliseconds**; a timeout of 0 means *wait forever*, so the project refuses 0 (and in `wait_for_element` turns it into a single look).

**Active tab.** The browser's own tab id is saved in `browser/active_tab.txt`, so actions keep going to the tab chosen by `new_tab` or `switch_tab`.

**`with sync_playwright() as p:`** starts and cleanly stops Playwright for one job.

## How it fits together
```mermaid
flowchart LR
    A["Your Python file"] -->|"Playwright"| B["CDP over http://127.0.0.1:9222"]
    B --> C["Edge / Chrome / Brave (own profile)"]
    C --> D["The web page"]
```

## A small example
```python
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.connect_over_cdp("http://127.0.0.1:9222")
    page = browser.contexts[0].pages[0]
    page.goto("https://example.com")
    print(page.title())
```

## Common mistakes and limits
- The browser must be started with the debugging port first (`start_browser`); otherwise the connection fails with a clear `RuntimeError`.
- Only one assistant browser can use port 9222 at a time.

## How this project uses it
| File | How it uses it |
|---|---|
| [[browser/click_element\|click_element.py]] | Builds a \*locator\* - `page.locator(selector).first` or `page.get_by_text(text).first` - and calls `.click(timeout=timeout * 1000)`. |
| [[browser/close_tab\|close_tab.py]] | `page.close()` closes the chosen tab (`pages[index]`, or the active one), then `forget()` deletes the remembered tab id so the next action picks the visible tab. |
| [[browser/goto_url\|goto_url.py]] | `with sync_playwright() as p:` connects, then `page.goto(fix_url(url), timeout=timeout * 1000)` navigates (milliseconds!) and `page.title()` is returned. |
| [[browser/new_tab\|new_tab.py]] | `browser.contexts[0].new_page()` opens a tab, `page.goto(...)` loads the address if given, `page.bring_to_front()` shows it and `remember(page)` stores its tab id in `active_tab.txt`. |
| [[browser/read_page_text\|read_page_text.py]] | `page.locator(selector).first.inner_text(timeout=timeout * 1000)` returns the text a person would see (hidden text is not included). |
| [[browser/stop_browser\|stop_browser.py]] | Sends the DevTools command `Browser.close` through `browser.new_browser_cdp_session().send(...)`. |
| [[browser/switch_tab\|switch_tab.py]] | `list_tabs()` reads `title` and `url` of every page. |
| [[browser/type_in_element\|type_in_element.py]] | `box = page.locator(selector).first`; with `clear=True` it calls `box.fill(text)` (replaces the content); with `clear=False` it clicks the box and `page.keyboard.type(text)` adds the text; `press_enter=True` then presses Enter with ... |
| [[browser/wait_for_element\|wait_for_element.py]] | `target.wait_for(state="visible", timeout=timeout * 1000)`: returns `True` when it appears and `False` on timeout. |
| [[tests/test_browser\|test_browser.py]] | Starts a real Edge on port 9222 and drives it through these files with `data:` pages (no internet needed): navigation, locators, typing, waiting (including the \*timeout 0 looks once\* rule), tabs, stop and restart. |

## Related concepts
[[06 - Concepts/urllib|urllib (talking to a local web address)]] · [[06 - Concepts/webbrowser|webbrowser]] · [[06 - Concepts/subprocess|subprocess]] · [[06 - Concepts/try except finally|try / except / finally]]

## Where to learn more
Playwright for Python documentation: `connect_over_cdp`, locators. (Search for that name; the official documentation is the reference.)
