---
title: "Folder - browser"
aliases:
  - "browser folder"
type: "folder-overview"
project-folder: "browser"
files: 11
lines: 1042
tags:
  - "voice-pc-assistant"
  - "folder-overview"
  - "folder/browser"
---
# Folder: browser

> browser - control a web browser like a person

Project path `browser/` · 11 standalone files · 1042 lines of code in total.

## The idea
For simple cases pc.apps.open_url opens a page in your normal browser. For full control (click, type, wait, tabs, read the page) the assistant uses Playwright. start_browser.py starts Chrome, Edge or Brave with a debugging port (9222) and its OWN profile folder (browser/browser_profile). The other files connect to that port, do one job and disconnect. Because the profile is kept, a login such as WhatsApp Web or Gmail is remembered between runs, and your normal browser and its tabs are never touched.

Offline note: the assistant never calls a web API. It only drives the page like a human; your internet connection is used by the page itself. Every file except start_browser and open_default_browser raises RuntimeError('no assistant browser is running - call start_browser() first') when there is nothing to connect to.

## Files in this folder
| File | Functions | What it does |
|---|---|---|
| [[browser/start_browser\|start_browser.py]] | `start_browser`, `find_browser`, `is_running` | Starts the assistant's own browser that the other browser files control. |
| [[browser/stop_browser\|stop_browser.py]] | `stop_browser` | Closes the assistant's browser. Logins stay saved in the profile folder. |
| [[browser/open_default_browser\|open_default_browser.py]] | `open_default_browser` | Opens a web address in your normal default browser - the fallback when an app is not installed. |
| [[browser/goto_url\|goto_url.py]] | `goto_url`, `active_page` | Opens an address in the current tab of the assistant's browser and returns the page title. |
| [[browser/click_element\|click_element.py]] | `click_element` | Clicks something on the web page, by visible text or by CSS selector. |
| [[browser/type_in_element\|type_in_element.py]] | `type_in_element` | Types into a box on the web page. |
| [[browser/wait_for_element\|wait_for_element.py]] | `wait_for_element` | Waits until something becomes visible on the web page. |
| [[browser/new_tab\|new_tab.py]] | `new_tab` | Opens a new tab (optionally with an address) and makes it the active one. |
| [[browser/close_tab\|close_tab.py]] | `close_tab` | Closes a tab. |
| [[browser/switch_tab\|switch_tab.py]] | `list_tabs`, `switch_tab` | Lists the open tabs and switches to another one. |
| [[browser/read_page_text\|read_page_text.py]] | `read_page_text` | Reads the visible text of the current page, or of one part of it. |

## Names in pc_control.py
| Direct call | Guarded call |
|---|---|
| `pc.browser.open_default_browser(...)` | `pc.run("browser.open_default_browser", ...)` |
| `pc.browser.start_browser(...)` | `pc.run("browser.start_browser", ...)` |
| `pc.browser.stop_browser(...)` | `pc.run("browser.stop_browser", ...)` |
| `pc.browser.goto_url(...)` | `pc.run("browser.goto_url", ...)` |
| `pc.browser.click_element(...)` | `pc.run("browser.click_element", ...)` |
| `pc.browser.type_in_element(...)` | `pc.run("browser.type_in_element", ...)` |
| `pc.browser.wait_for_element(...)` | `pc.run("browser.wait_for_element", ...)` |
| `pc.browser.new_tab(...)` | `pc.run("browser.new_tab", ...)` |
| `pc.browser.close_tab(...)` | `pc.run("browser.close_tab", ...)` |
| `pc.browser.switch_tab(...)` | `pc.run("browser.switch_tab", ...)` |
| `pc.browser.list_tabs(...)` | `pc.run("browser.list_tabs", ...)` |
| `pc.browser.read_page_text(...)` | `pc.run("browser.read_page_text", ...)` |

## What this folder is built on
- **Windows functions:** none
- **Third-party libraries:** `playwright`

## Tests
[[tests/test_browser|test_browser.py]] · registry checks in [[tests/test_pc_control]].
<!-- concepts-folder:start -->
## Concepts used in this folder
- [[06 - Concepts/subprocess|subprocess]]
- [[06 - Concepts/Playwright and CDP|Playwright and the browser debugging port]]
- [[06 - Concepts/webbrowser|webbrowser]]
- [[06 - Concepts/urllib|urllib (talking to a local web address)]]
- [[06 - Concepts/os module and paths|os and os.path (files and folders)]]
- [[06 - Concepts/time - pausing and polling|time: pausing and polling]]
- [[06 - Concepts/try except finally|try / except / finally]]
- [[06 - Concepts/Input validation|Input validation]]
- [[06 - Concepts/Standalone file and demo guard|The standalone file and its demo guard]]

Each file's note explains how it uses them, with the real lines of code.
<!-- concepts-folder:end -->


Home: [[00 - MAIN INFO]] · How the files connect: [[04 - pc_control/pc_control]]
