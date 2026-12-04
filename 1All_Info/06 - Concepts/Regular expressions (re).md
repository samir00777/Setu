---
title: "re (regular expressions)"
aliases:
  - "re (regular expressions)"
  - "Regular expressions (re)"
type: "concept"
kind: "Python standard library"
used-in-files: 2
tags:
  - "voice-pc-assistant"
  - "concept"
---
# re (regular expressions)

> A regular expression is a compact pattern that describes text.

*Python standard library* · used by **2** files of this project · [[06 - Concepts/Concepts index|all concepts]] · Home: [[00 - MAIN INFO]]

## What it is
A regular expression is a compact pattern that describes text. `pc_control.py` uses two: one decides whether a typed name *looks like a web address* (`youtube.com`, `localhost:3000`) and one splits a window title such as `Code With Harry - YouTube - Brave` into its parts.

The address pattern is `^([\w-]+(\.[\w-]+)+|localhost)(:\d+)?(/\S*)?$`. Read it left to right: `^` start; a name made of letters/digits/hyphens (`[\w-]+`) followed by one or more `.part` groups, **or** the word `localhost`; an optional `:port`; an optional `/path` without spaces; `$` end.

The title splitter `\s[-–—|·]\s` matches a space, one separator character (hyphen, dashes, bar or middle dot) and a space.

`re.compile(...)` prepares the pattern once so it is fast to reuse.

## A small example
```python
import re

DOMAIN = re.compile(r"^([\w-]+(\.[\w-]+)+|localhost)(:\d+)?(/\S*)?$", re.I)
print(bool(DOMAIN.match("youtube.com")))     # True
print(bool(DOMAIN.match("my app")))          # False (has a space)
```

## Common mistakes and limits
- A pattern cannot know that `notes.txt` is a file, not a website; `pc_control` adds a list of file extensions to decide that.

## How this project uses it
| File | How it uses it |
|---|---|
| [[04 - pc_control/pc_control\|pc_control.py]] | `DOMAIN = re.compile(r"^([\w-]+(\.[\w-]+)+\|localhost)(:\d+)?(/\S*)?$", re.I)` decides whether a typed name looks like a web address; `looks_like_web_address` then rejects names ending in a known file extension (`notes.txt`). |
| [[tests/test_system\|test_system.py]] | `re.fullmatch(r"screenshot_\d{8}_\d{6}(_\d+)?\.png", name)` checks that an automatic screenshot name looks like `screenshot_20261202_153045.png`, optionally with `_1`, `_2` ... at the end. |

## Related concepts
[[06 - Concepts/difflib|difflib (similar-text matching)]]

## Where to learn more
Python documentation: `re`. (Search for that name; the official documentation is the reference.)
