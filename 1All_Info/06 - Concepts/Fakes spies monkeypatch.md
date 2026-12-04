---
title: "Fakes, spies and monkeypatching"
aliases:
  - "Fakes, spies and monkeypatching"
  - "Fakes spies monkeypatch"
type: "concept"
kind: "Testing idea"
used-in-files: 11
tags:
  - "voice-pc-assistant"
  - "concept"
---
# Fakes, spies and monkeypatching

> Some actions are too dangerous or disturbing to run for real in a test (lock the PC, shut down, switch Wi-Fi off, press keys in someone else's window).

*Testing idea* · used by **11** files of this project · [[06 - Concepts/Concepts index|all concepts]] · Home: [[00 - MAIN INFO]]

## What it is
Some actions are too dangerous or disturbing to run for real in a test (lock the PC, shut down, switch Wi-Fi off, press keys in someone else's window). A *test double* is a stand-in that records what *would* have happened. A **spy** (`Spy` in `conftest.py`) replaces the Windows API object and records each `keybd_event` or `mouse_event` call instead of sending it. A **fake** (`FakeEndpoint`, `FakeUser32`) imitates a small part of something. **Monkeypatching** (`monkeypatch.setattr`) temporarily replaces a function or object for one test.

Checking the recorded calls proves the *exact command* is correct: for example that shutdown sends `["shutdown", "/s", "/t", "60"]`, or that a refused command sent nothing at all.

Replacing `webbrowser.open` means the tests never open a real browser.

The test is restored automatically after it ends (`monkeypatch` undoes its changes).

## A small example
```python
def test_shutdown_command(monkeypatch):
    commands = []
    monkeypatch.setattr(subprocess, "run", lambda args, **k: commands.append(args))
    shutdown_pc(60)
    assert commands == [["shutdown", "/s", "/t", "60"]]    # nothing was really shut down
```

## Common mistakes and limits
- A fake that is too different from the real thing can pass a test that the real thing would fail; that is why many tests also use real windows.

## How this project uses it
| File | How it uses it |
|---|---|
| [[tests/conftest\|conftest.py]] | Defines the `Spy` class: it stands in for a module's `user32` object, records each call to `keybd_event`, `mouse_event` or `LockWorkStation` as a tuple and does not forward it; every other attribute goes to the real `user32`. |
| [[tests/test_apps\|test_apps.py]] | `fake_run` replaces `subprocess.run`; a fake `psutil.process_iter` proves that the own process is never killed; a fake process object whose `terminate()` and `kill()` raise `AccessDenied` simulates a protected process. |
| [[tests/test_browser\|test_browser.py]] | `monkeypatch` replaces `webbrowser.open` to test `open_default_browser` without a real browser. |
| [[tests/test_clipboard\|test_clipboard.py]] | A fake `user32` whose `OpenClipboard` always fails proves that a busy clipboard is retried 20 times and then reported as `RuntimeError`. |
| [[tests/test_control\|test_control.py]] | `FakeUser32` records `RegisterHotKey` calls; fake `stdin` and `input` simulate a person answering \*yes\* or \*no\* to safe mode; a recorder replaces `time.sleep` to check retry's waiting times. |
| [[tests/test_files\|test_files.py]] | `monkeypatch.chdir(tmp_path)` moves the working folder into a temporary folder, so tests of relative paths never touch your real folders. |
| [[tests/test_keyboard\|test_keyboard.py]] | The `Spy` records `keybd_event` calls to prove the press/release order (`ctrl` down, `shift` down, `esc` down, then released in reverse) and that an unknown key sends nothing; `paste_char` is replaced to prove that a run of Hindi letters ... |
| [[tests/test_mouse\|test_mouse.py]] | The `Spy` records the exact `mouse_event` flags and wheel values (`[("mouse_event", 0x0800, 0, 0, 60, 0)]`), proving what \*would\* be sent - including that a refused click sends nothing. |
| [[tests/test_open_app\|test_open_app.py]] | A `fake` fixture replaces the window list, `focus_window`, `restore_window`, `wait_for_window`, `find_app` and `launch` with recorders, and `webbrowser.open` with an address recorder, so every branch of `open_app` can be tested without ... |
| [[tests/test_pc_control\|test_pc_control.py]] | `monkeypatch` swaps `sys.stdin` and `input` to simulate a person confirming or refusing a dangerous action, and replaces `subprocess.run` to prove that a refused shutdown executes nothing. |
| [[tests/test_system\|test_system.py]] | `FakeEndpoint` imitates the audio endpoint (volume and mute), fake `ctypes` modules record `LockWorkStation` and `SetSuspendState`, recorders replace `subprocess.run` and `psutil.sensors_battery`, and `os.path.expanduser` is replaced so ... |

## Related concepts
[[06 - Concepts/pytest|pytest (the test framework)]] · [[06 - Concepts/subprocess|subprocess]] · [[06 - Concepts/webbrowser|webbrowser]]

## Where to learn more
pytest documentation: monkeypatch. (Search for that name; the official documentation is the reference.)
