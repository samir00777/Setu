---
title: "threading"
aliases:
  - "threading"
type: "concept"
kind: "Python standard library"
used-in-files: 6
tags:
  - "voice-pc-assistant"
  - "concept"
---
# threading

> A *thread* is a second line of execution inside the same program.

*Python standard library* · used by **6** files of this project · [[06 - Concepts/Concepts index|all concepts]] · Home: [[00 - MAIN INFO]]

## What it is
A *thread* is a second line of execution inside the same program. `threading` lets one part of the program wait or listen while the rest keeps working. This project uses it in two places: the **kill switch** listens for a global hotkey in the background, and the **action log** uses a **lock** so that several threads writing at once do not mix their lines.

**`threading.Thread(target=function, daemon=True)`** starts `function` in a new thread. A *daemon* thread is stopped automatically when the main program ends, so it can never keep the program alive by accident.

**`threading.Event`** is a flag that threads can wait on: `.set()` raises the flag, `.is_set()` asks whether it is raised, `.wait(timeout)` blocks until it is raised.

**`threading.Lock`** lets only one thread at a time into a protected block: `with _lock:` ... Without it, two threads writing to the same file can interleave their text. A test found that about 6% of log entries were lost before the lock was added.

**Why the hotkey needs its own thread.** Waiting for a hotkey message blocks (see the message loop note). Doing it in a thread leaves the main program free.

## A small example
```python
import threading

lock = threading.Lock()
counter = 0

def work():
    global counter
    for _ in range(1000):
        with lock:            # only one thread inside at a time
            counter += 1

threads = [threading.Thread(target=work) for _ in range(4)]
[t.start() for t in threads]
[t.join() for t in threads]
print(counter)                # 4000
```

## Common mistakes and limits
- Threads share memory, so shared data must be protected (locks) or avoided.
- Tkinter windows must be used from the thread that created them; the tests therefore run actions in a worker thread while the main thread keeps the window alive.

## How this project uses it
| File | How it uses it |
|---|---|
| [[control/action_log\|action_log.py]] | `_lock = threading.Lock()` and `with _lock:` around the file write make sure two threads logging at the same time never mix their lines. |
| [[control/kill_switch\|kill_switch.py]] | `threading.Thread(target=listen, daemon=True).start()` runs the hotkey listener in the background. |
| [[tests/conftest\|conftest.py]] | The shared window's `run(function, ...)` helper runs an assistant action in a worker thread while the main thread keeps pumping the window's events, like a real program would. |
| [[tests/test_clipboard\|test_clipboard.py]] | Starts 3 threads that write to the clipboard 15 times each, to prove the clipboard is never corrupted; also uses the `lab.run` helper to copy a selection while the window stays alive. |
| [[tests/test_control\|test_control.py]] | Starts 5 threads that log 40 entries each and checks that all 200 lines are complete; and waits on a `threading.Event` for the kill-switch callback. |
| [[tests/test_keyboard\|test_keyboard.py]] | `run_in_lab` runs each keyboard action in a worker thread while the window processes the keys. |

## Related concepts
[[06 - Concepts/Hotkeys and message loop|Global hotkeys and the message loop]] · [[06 - Concepts/time - pausing and polling|time: pausing and polling]] · [[06 - Concepts/tkinter|tkinter (the test windows)]]

## Where to learn more
Python documentation: the `threading` module. (Search for that name; the official documentation is the reference.)
