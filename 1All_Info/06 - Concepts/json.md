---
title: "json"
aliases:
  - "json"
type: "concept"
kind: "Python standard library"
used-in-files: 4
tags:
  - "voice-pc-assistant"
  - "concept"
---
# json

> JSON is a simple text format for data: `{"name": "x", "list": [1, 2]}`.

*Python standard library* · used by **4** files of this project · [[06 - Concepts/Concepts index|all concepts]] · Home: [[00 - MAIN INFO]]

## What it is
JSON is a simple text format for data: `{"name": "x", "list": [1, 2]}`. The `json` module turns Python data into that text (`json.dumps`) and back (`json.load`, `json.loads`). The action log writes one JSON object per line, and `open_app` can read extra website names from `data/websites.json`.

`ensure_ascii=False` keeps non-English letters readable instead of writing `\u0928`-style escapes.

`default=str` makes values that JSON does not know (a set, a path) fall back to their text instead of crashing.

One JSON object per line ("JSON lines") means a damaged line can be skipped without losing the others - `read_log` does exactly that.

## A small example
```python
import json

text = json.dumps({"action": "click", "x": 10}, ensure_ascii=False)
print(text)                 # {"action": "click", "x": 10}
print(json.loads(text)["x"])  # 10
```

## Common mistakes and limits
- A single missing comma makes a JSON file unreadable; the project ignores a damaged `websites.json` instead of failing.

## How this project uses it
| File | How it uses it |
|---|---|
| [[control/action_log\|action_log.py]] | `json.dumps(entry, ensure_ascii=False, default=str)` writes each entry as one line (non-English letters stay readable; values JSON cannot store become text). |
| [[04 - pc_control/pc_control\|pc_control.py]] | `json.load(f)` reads the optional `data/websites.json`. |
| [[tests/test_control\|test_control.py]] | The tests check the log file's JSON-lines format through `read_log` (which parses each line with `json.loads`): the fields of an entry, non-English text, values JSON cannot store, damaged lines that must be skipped, and many threads ... |
| [[tests/test_open_app\|test_open_app.py]] | `json.dumps` writes temporary websites files for the tests: a valid file whose entries override the built-in names, and several damaged or wrongly shaped files that must be ignored. |

## Related concepts
[[06 - Concepts/os module and paths|os and os.path (files and folders)]] · [[06 - Concepts/threading|threading]]

## Where to learn more
Python documentation: `json`. (Search for that name; the official documentation is the reference.)
