---
title: "urllib (talking to a local web address)"
aliases:
  - "urllib (talking to a local web address)"
  - "urllib"
type: "concept"
kind: "Python standard library"
used-in-files: 4
tags:
  - "voice-pc-assistant"
  - "concept"
---
# urllib (talking to a local web address)

> `urllib.request.urlopen(address)` fetches a web address and `urllib.parse.quote_plus(text)` makes text safe to put inside an address.

*Python standard library* · used by **4** files of this project · [[06 - Concepts/Concepts index|all concepts]] · Home: [[00 - MAIN INFO]]

## What it is
`urllib.request.urlopen(address)` fetches a web address and `urllib.parse.quote_plus(text)` makes text safe to put inside an address. In this project `urllib.request` talks only to the assistant's *own* browser on this PC (`http://127.0.0.1:9222`, the debugging port) to ask whether it is running and to open a tab. `urllib.parse.quote_plus` builds the Google search address when a name is not an app or a known site.

`127.0.0.1` means *this computer*; these requests never leave the PC.

`quote_plus("a b&c")` gives `a+b%26c`: spaces become `+` and special characters become `%` codes, so the text cannot break the address.

## A small example
```python
import urllib.parse

print("https://www.google.com/search?q=" + urllib.parse.quote_plus("code with harry"))
# https://www.google.com/search?q=code+with+harry
```

## Common mistakes and limits
- Always set a timeout on `urlopen`, otherwise a dead server can freeze the program.

## How this project uses it
| File | How it uses it |
|---|---|
| [[browser/start_browser\|start_browser.py]] | `is_running(port)` asks the assistant browser itself: `urllib.request.urlopen("http://127.0.0.1:9222/json/version", timeout=1)` - an answer means the browser is up. |
| [[04 - pc_control/pc_control\|pc_control.py]] | `urllib.parse.quote_plus(name)` makes the search text safe inside the Google address, for example `code with harry` becomes `code+with+harry`. |
| [[tests/test_browser\|test_browser.py]] | `port_in_use()` uses `urlopen` to see whether something already answers on port 9222, so the browser tests never touch a browser that is not theirs. |
| [[tests/test_open_app\|test_open_app.py]] | Uses `urllib.parse.unquote_plus` to turn the encoded search address back into the original text and compare it - proving that special characters (`&`, `?`, Hindi, quotes) survive. |

## Related concepts
[[06 - Concepts/Playwright and CDP|Playwright and the browser debugging port]] · [[06 - Concepts/webbrowser|webbrowser]]

## Where to learn more
Python documentation: `urllib.request`, `urllib.parse`. (Search for that name; the official documentation is the reference.)
