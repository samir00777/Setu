---
title: "fnmatch (wildcards)"
aliases:
  - "fnmatch (wildcards)"
  - "fnmatch"
type: "concept"
kind: "Python standard library"
used-in-files: 1
tags:
  - "voice-pc-assistant"
  - "concept"
---
# fnmatch (wildcards)

> `fnmatch` matches a file name against a wildcard pattern like the ones used in the command line: `*` means any characters, `?` means one character, `[abc]` means one of those characters.

*Python standard library* · used by **1** files of this project · [[06 - Concepts/Concepts index|all concepts]] · Home: [[00 - MAIN INFO]]

## What it is
`fnmatch` matches a file name against a wildcard pattern like the ones used in the command line: `*` means any characters, `?` means one character, `[abc]` means one of those characters. `search_file` uses it so you can search `*.pdf` or `report?.pdf`.

A name without any wildcard character is turned into `*name*`, meaning *contains*. Both the name and the pattern are lower-cased so the search ignores capital letters.

## A small example
```python
import fnmatch

print(fnmatch.fnmatch("report2.pdf", "report?.pdf"))   # True
print(fnmatch.fnmatch("notes.txt", "*.pdf"))          # False
```

## Common mistakes and limits
- Wildcards are not regular expressions; `.` is just a dot here.

## How this project uses it
| File | How it uses it |
|---|---|
| [[files/search_file\|search_file.py]] | A name without `*`, `?` or `[` is turned into `*name*` (contains); otherwise it is used as a wildcard pattern. |

## Related concepts
[[06 - Concepts/os module and paths|os and os.path (files and folders)]] · [[06 - Concepts/Regular expressions (re)|re (regular expressions)]]

## Where to learn more
Python documentation: `fnmatch`. (Search for that name; the official documentation is the reference.)
