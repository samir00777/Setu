---
title: "The Windows clipboard"
aliases:
  - "The Windows clipboard"
  - "Windows clipboard"
type: "concept"
kind: "Windows"
used-in-files: 6
tags:
  - "voice-pc-assistant"
  - "concept"
---
# The Windows clipboard

> The clipboard is a place Windows keeps for copy and paste.

*Windows* · used by **6** files of this project · [[06 - Concepts/Concepts index|all concepts]] · Home: [[00 - MAIN INFO]]

## What it is
The clipboard is a place Windows keeps for copy and paste. Text is stored in the format **CF_UNICODETEXT** (number 13), which holds any language and emoji. To put text on it, a program must (1) open the clipboard, (2) empty it, (3) hand Windows a block of memory containing the text, (4) close it. To read, it opens the clipboard, locks the memory block Windows returns, reads the text and closes it again.

**`GlobalAlloc(0x0042, size)`** reserves a block of memory (`0x0040` zero-filled + `0x0002` movable). `GlobalLock` returns its address; `GlobalUnlock` gives it back. After `SetClipboardData` the memory belongs to Windows and must **not** be freed by the program.

**One clipboard for everyone.** While another program has it open, `OpenClipboard` fails. The project retries 20 times, 0.05 s apart, then raises `RuntimeError('could not open the clipboard')`.

**Side effect.** Setting the clipboard replaces what you had copied. `copy_selection(restore=True)` puts your old content back.

**Why paste instead of type.** Characters that no key can produce (Hindi, emoji) cannot be typed with `keybd_event`, but can be pasted instantly.

## A small example
```python
import ctypes

user32 = ctypes.windll.user32
CF_UNICODETEXT = 13
if user32.OpenClipboard(None):
    try:
        if user32.IsClipboardFormatAvailable(CF_UNICODETEXT):
            print("the clipboard holds text")
    finally:
        user32.CloseClipboard()           # always close it again
```

## Common mistakes and limits
- Forgetting `CloseClipboard` locks the clipboard for every program; it sits in `finally`.
- A clipboard that holds a picture has no text: `get_clipboard` returns `''`.

## How this project uses it
| File | How it uses it |
|---|---|
| [[clipboard/copy_selection\|copy_selection.py]] | Empties the clipboard first (`set_clipboard("")`) so it can tell when the copy really happened, sends Ctrl+C, then reads the clipboard every 0.05 s until text appears or `timeout` (1 s) is over. |
| [[clipboard/get_clipboard\|get_clipboard.py]] | `open_clipboard()` retries `OpenClipboard` 20 times (0.05 s apart). |
| [[clipboard/set_clipboard\|set_clipboard.py]] | Encodes the text (UTF-16 plus a terminator), reserves memory with `GlobalAlloc(0x0042, ...)`, copies the bytes in with `ctypes.memmove`, then (with retries) opens the clipboard, calls `EmptyClipboard`, hands the memory over with ... |
| [[keyboard/paste_text\|paste_text.py]] | Contains its own copy of the clipboard writer: UTF-16 encode, `GlobalAlloc`, `memmove`, `OpenClipboard` (20 retries), `EmptyClipboard`, `SetClipboardData(13, ...)`, `CloseClipboard`; then Ctrl+V pastes it. |
| [[keyboard/type_text\|type_text.py]] | For characters that no key produces (Hindi, emoji, accents that need AltGr), `paste_char(chars)` puts the text on the clipboard and presses Ctrl+V. A whole \*run\* of such characters is pasted in one go, because pasting them one by one raced ... |
| [[tests/test_clipboard\|test_clipboard.py]] | Tests round trips of many texts (including a one-million-character text), a clipboard that holds a picture, a clipboard that stays busy (the Windows call is replaced by a fake that always fails), and several threads writing at once. |

## Related concepts
[[06 - Concepts/Unicode and UTF-16|Unicode and UTF-16]] · [[06 - Concepts/Keyboard events|Keyboard events (keybd_event and virtual-key codes)]] · [[06 - Concepts/try except finally|try / except / finally]] · [[06 - Concepts/time - pausing and polling|time: pausing and polling]]

## Where to learn more
Microsoft Learn: Clipboard functions; Standard clipboard formats. (Search for that name; the official documentation is the reference.)
