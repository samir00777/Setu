---
title: "Unicode and UTF-16"
aliases:
  - "Unicode and UTF-16"
type: "concept"
kind: "Text encoding"
used-in-files: 5
tags:
  - "voice-pc-assistant"
  - "concept"
---
# Unicode and UTF-16

> Python text is *Unicode*: every letter of every language has a number.

*Text encoding* · used by **5** files of this project · [[06 - Concepts/Concepts index|all concepts]] · Home: [[00 - MAIN INFO]]

## What it is
Python text is *Unicode*: every letter of every language has a number. Windows' own text functions expect **UTF-16**, where most letters take 2 bytes and rarer characters such as emoji take 4 (a *surrogate pair*). `text.encode("utf-16-le")` converts Python text to those bytes; Windows also wants a final two zero bytes (a *null terminator*) at the end.

`utf-16-le` means 16-bit units in little-endian order (the order Windows uses).

A broken emoji half (a lone surrogate) cannot be encoded: Python raises `UnicodeEncodeError`, which the project turns into a clear `ValueError`.

A real null character (`\x00`) inside the text would end the string early, so the clipboard functions refuse it.

Files are read and written as **UTF-8** (`encoding="utf-8"`), the usual choice for text files.

## A small example
```python
text = "Hi नमस्ते"
data = text.encode("utf-16-le") + b"\x00\x00"     # bytes Windows wants
print(len(text), len(data))                       # 9 characters -> 20 bytes (18 + 2)
```

## Common mistakes and limits
- Mixing encodings turns letters into question marks or boxes.

## How this project uses it
| File | How it uses it |
|---|---|
| [[clipboard/copy_selection\|copy_selection.py]] | Its copy of `set_clipboard` encodes the text as `utf-16-le` plus the two-byte terminator; the text read back with `ctypes.wstring_at` is converted from UTF-16 back to Python text. |
| [[clipboard/set_clipboard\|set_clipboard.py]] | `data = text.encode("utf-16-le") + b"\x00\x00"` produces the bytes Windows expects. |
| [[keyboard/paste_text\|paste_text.py]] | `text.encode("utf-16-le") + b"\x00\x00"` converts the text to what the clipboard needs. |
| [[keyboard/type_text\|type_text.py]] | Before typing anything, `text.encode("utf-16-le")` is tried once: a broken emoji half (a lone surrogate) cannot be encoded, and the resulting `UnicodeEncodeError` is turned into a clear `ValueError`, so nothing is typed. |
| [[tests/test_files\|test_files.py]] | Tests that files with Hindi and emoji names and contents work, and that `read_file(..., encoding="utf-16")` can read a file saved in UTF-16 (and that an unknown encoding raises `LookupError`). |

## Related concepts
[[06 - Concepts/Windows clipboard|The Windows clipboard]] · [[06 - Concepts/Keyboard events|Keyboard events (keybd_event and virtual-key codes)]]

## Where to learn more
Python documentation: Unicode HOWTO. (Search for that name; the official documentation is the reference.)
