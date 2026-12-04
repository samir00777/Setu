---
title: "difflib (similar-text matching)"
aliases:
  - "difflib (similar-text matching)"
  - "difflib"
type: "concept"
kind: "Python standard library"
used-in-files: 3
tags:
  - "voice-pc-assistant"
  - "concept"
---
# difflib (similar-text matching)

> `difflib` measures how similar two pieces of text are.

*Python standard library* · used by **3** files of this project · [[06 - Concepts/Concepts index|all concepts]] · Home: [[00 - MAIN INFO]]

## What it is
`difflib` measures how similar two pieces of text are. `SequenceMatcher(None, a, b).ratio()` returns a number from 0 (nothing in common) to 1 (identical). `find_app` uses it to match `calculater` with `Calculator`, and `pc.run()` uses `get_close_matches` to say *did you mean ...?* when an action name is misspelled.

The ratio is `2 * M / T`, where `M` is the number of matching characters and `T` is the total length of both texts. Two nearly equal words therefore score close to 1.

`find_app` first normalises both names (lower case, letters and digits only) and only then compares, so spaces and capital letters do not matter.

The cut-off is 0.7: anything less similar is treated as *not installed* instead of guessing.

## A small example
```python
import difflib

print(difflib.SequenceMatcher(None, "calculater", "calculator").ratio())   # about 0.9
print(difflib.get_close_matches("mouse.clik", ["mouse.click", "mouse.drag"]))  # ['mouse.click']
```

## Common mistakes and limits
- Similar text is not the same meaning: `vs code` and `Visual Studio Code` share few letters, so an alias list is needed for abbreviations.

## How this project uses it
| File | How it uses it |
|---|---|
| [[apps/find_app\|find_app.py]] | `difflib.SequenceMatcher(None, wanted, name).ratio()` scores every installed app name from 0 to 1 when the name is neither equal, a prefix nor contained. |
| [[apps/launch\|launch.py]] | Contains the same `find_app`, so it uses the same `SequenceMatcher` ratio to resolve a misspelled name such as `calculater`. |
| [[04 - pc_control/pc_control\|pc_control.py]] | `difflib.get_close_matches(action, ACTIONS, n=3)` builds the \*did you mean ...?\* hint when `pc.run()` gets an unknown action name such as `mouse.clik`. |

## Related concepts
[[06 - Concepts/Regular expressions (re)|re (regular expressions)]] · [[06 - Concepts/Start menu apps (Get-StartApps)|The Start menu app list (Get-StartApps and AppID)]]

## Where to learn more
Python documentation: `difflib`. (Search for that name; the official documentation is the reference.)
