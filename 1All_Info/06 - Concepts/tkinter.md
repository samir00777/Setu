---
title: "tkinter (the test windows)"
aliases:
  - "tkinter (the test windows)"
  - "tkinter"
type: "concept"
kind: "Python standard library"
used-in-files: 2
tags:
  - "voice-pc-assistant"
  - "concept"
---
# tkinter (the test windows)

> `tkinter` is Python's built-in toolkit for simple windows.

*Python standard library* · used by **2** files of this project · [[06 - Concepts/Concepts index|all concepts]] · Home: [[00 - MAIN INFO]]

## What it is
`tkinter` is Python's built-in toolkit for simple windows. The tests use it to create a **real window** with a text box and a drawing area (`Canvas`) that records every mouse event it receives. That lets a test prove that `pc.mouse.click(...)` really produced a press and a release at the right spot, or that `pc.keyboard.type_text(...)` really typed the text.

`root.update()` processes pending events; the tests call it in a loop (a *pump*) instead of `mainloop()` so the test keeps control.

One window is created for the whole test run: starting Tk again and again proved unreliable.

Actions run in a worker thread while the main thread keeps pumping the window, like a real program would.

## A small example
```python
import tkinter as tk

root = tk.Tk()
entry = tk.Entry(root); entry.pack()
root.update()                    # show the window
print(entry.get())               # what was typed into it
```

## Common mistakes and limits
- Tk objects must be used from the thread that created them.

## How this project uses it
| File | How it uses it |
|---|---|
| [[tests/conftest\|conftest.py]] | The `_lab_window` fixture creates one `tkinter` window for the whole test run (a text `Entry`, a `Text` area and a `Canvas` whose mouse events are recorded). |
| [[tests/test_window\|test_window.py]] | The `tk_app` fixture starts small `tkinter` windows with unique titles in their own processes; these are the windows that the tests list, find, focus, minimize, maximize, move, resize and close. |

## Related concepts
[[06 - Concepts/threading|threading]] · [[06 - Concepts/pytest|pytest (the test framework)]] · [[06 - Concepts/Mouse events|Mouse events (mouse_event)]] · [[06 - Concepts/Keyboard events|Keyboard events (keybd_event and virtual-key codes)]]

## Where to learn more
Python documentation: `tkinter`. (Search for that name; the official documentation is the reference.)
