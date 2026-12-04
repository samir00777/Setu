---
title: "webbrowser"
aliases:
  - "webbrowser"
type: "concept"
kind: "Python standard library"
used-in-files: 6
tags:
  - "voice-pc-assistant"
  - "concept"
---
# webbrowser

> `webbrowser.open(url)` asks Windows to open an address in your **default browser**, in a new tab or window, and returns `True` if it could.

*Python standard library* · used by **6** files of this project · [[06 - Concepts/Concepts index|all concepts]] · Home: [[00 - MAIN INFO]]

## What it is
`webbrowser.open(url)` asks Windows to open an address in your **default browser**, in a new tab or window, and returns `True` if it could. The program gets no control over the page afterwards - it only opens it. That is why `open_url` and `open_default_browser` are the simple, last-step way to show a website, while the `browser` folder (Playwright) is used when the assistant must click and type on the page.

The project accepts only `http` and `https` addresses, so `file:`, `ftp:` or `javascript:` addresses can never be opened this way.

If `open` returns `False` (no browser available), the project raises `RuntimeError` instead of pretending it worked.

## A small example
```python
import webbrowser

opened = webbrowser.open("https://www.youtube.com")   # True if a browser took it
```

## Common mistakes and limits
- Which browser opens depends on the user's Windows settings; the assistant cannot choose it here.

## How this project uses it
| File | How it uses it |
|---|---|
| [[apps/open_url\|open_url.py]] | `webbrowser.open(url)` hands the address to the default browser. |
| [[browser/open_default_browser\|open_default_browser.py]] | Same rules as `open_url`: `https://` is added (except for `about:blank`), only `http`/`https` are accepted, and `webbrowser.open` opens it; a `False` answer raises `RuntimeError`. |
| [[tests/conftest\|conftest.py]] | The `opened` fixture replaces `webbrowser.open` with a function that records the address, so no test ever opens a real browser. |
| [[tests/test_apps\|test_apps.py]] | The tests of `open_url` use the shared `opened` fixture, which replaces `webbrowser.open` with a recorder, so the exact address can be checked (`https://` added, `file:` and `ftp:` refused). |
| [[tests/test_browser\|test_browser.py]] | Tests of `open_default_browser` use the recording replacement of `webbrowser.open` and check the exact address, the refusal of `file:`, `ftp:` and `javascript:` addresses, and the `RuntimeError` when no browser opens. |
| [[tests/test_open_app\|test_open_app.py]] | `open_app` ends by calling `webbrowser.open`; the tests check the exact address for web addresses, known websites, search text and the error when no browser is available. |

## Related concepts
[[06 - Concepts/urllib|urllib (talking to a local web address)]] · [[06 - Concepts/Playwright and CDP|Playwright and the browser debugging port]]

## Where to learn more
Python documentation: `webbrowser`. (Search for that name; the official documentation is the reference.)
