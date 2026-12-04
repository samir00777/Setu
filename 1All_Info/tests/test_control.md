---
title: "test_control.py"
aliases:
  - "test_control.py"
  - "test_control"
type: "test-file"
path: "tests/test_control.py"
source: "C:\\Users\\samir\\OneDrive\\Desktop\\BBT\\Voice-Controlled PC Assistant\\tests\\test_control.py"
lines: 436
tests: 97
covers: "control"
concepts:
  - "[[06 - Concepts/Mouse events]]"
  - "[[06 - Concepts/Keyboard events]]"
  - "[[06 - Concepts/Hotkeys and message loop]]"
  - "[[06 - Concepts/threading]]"
  - "[[06 - Concepts/importlib and ast]]"
  - "[[06 - Concepts/json]]"
  - "[[06 - Concepts/pytest]]"
  - "[[06 - Concepts/Fakes spies monkeypatch]]"
  - "[[06 - Concepts/Windows API]]"
  - "[[06 - Concepts/ctypes]]"
  - "[[06 - Concepts/os module and paths]]"
  - "[[06 - Concepts/time - pausing and polling]]"
  - "[[06 - Concepts/try except finally]]"
  - "[[06 - Concepts/Input validation]]"
tags:
  - "voice-pc-assistant"
  - "tests"
  - "folder/control"
---
# test_control.py

> Timing and retry behaviour, the log (including 5 threads writing at once), safe mode in every mode, and the kill switch firing for real.

**97 tests.** Run just this file with `python -B -m pytest tests/test_control.py`.

## What it covers
Timing and retry behaviour, the log (including 5 threads writing at once), safe mode in every mode, and the kill switch firing for real.

## Fixtures and helpers
| Name | What it is |
|---|---|
| `log` | - |
| `safe` | - |

## Test functions
A function with several cases (written as `parametrize`) runs once per case, so the number of cases can be larger than the number of functions.

| Test | Cases |
|---|---|
| `test_wait_pauses` | 1 |
| `test_wait_zero_and_fraction` | 1 |
| `test_wait_bad_values` | 1 |
| `test_wait_until_true_at_once` | 1 |
| `test_wait_until_returns_the_value_of_the_condition` | 1 |
| `test_wait_until_becomes_true_later` | 1 |
| `test_wait_until_all_falsy_values_keep_waiting_then_none` | 7 |
| `test_wait_until_zero_timeout_checks_exactly_once_or_twice` | 1 |
| `test_wait_until_checks_every_interval` | 1 |
| `test_wait_until_error_inside_condition_is_not_hidden` | 1 |
| `test_wait_until_bad_arguments` | 1 |
| `test_retry_success_first_time_calls_once` | 1 |
| `test_retry_succeeds_after_failures` | 3 |
| `test_retry_gives_up_and_raises_the_last_error` | 1 |
| `test_retry_times_one_is_a_single_try` | 1 |
| `test_retry_waits_between_tries_but_not_after_the_last` | 1 |
| `test_retry_fail_on_falsy` | 4 |
| `test_retry_bad_times` | 6 |
| `test_retry_action_must_be_callable` | 1 |
| `test_retry_does_not_swallow_ctrl_c` | 1 |
| `test_log_action_writes_json_lines` | 1 |
| `test_log_creates_the_folder_and_appends` | 1 |
| `test_log_unicode_and_odd_values` | 1 |
| `test_log_values_that_are_not_json` | 1 |
| `test_read_log_last_n_and_edge_values` | 1 |
| `test_read_log_without_a_file` | 1 |
| `test_read_log_skips_damaged_lines` | 1 |
| `test_logged_decorator_success_and_metadata` | 1 |
| `test_logged_decorator_logs_and_reraises_errors` | 1 |
| `test_log_is_safe_with_many_threads` | 1 |
| `test_levels` | 12 |
| `test_safe_actions_never_ask` | 1 |
| `test_dangerous_asks_and_needs_a_clear_yes` | 11 |
| `test_dangerous_without_anyone_to_answer_is_refused` | 1 |
| `test_input_problems_mean_no` | 2 |
| `test_modes` | 1 |
| `test_invalid_mode` | 5 |
| `test_invalid_hotkeys` | 10 |
| `test_hotkey_is_parsed_into_the_right_codes` | 5 |
| `test_hotkey_already_taken_by_another_program` | 1 |
| `test_kill_switch_really_fires_and_releases_keys` | 1 |
| `test_release_everything_lets_go_of_held_keys_and_buttons` | 1 |

<!-- concepts:start -->
## Concepts explained

> [!info] What this section is
> It explains, in plain language, every tool, library and Windows idea this file relies on. For each one you get **what it is**, then **exactly how this file uses it**, with the real lines of code. Longer versions with examples and common mistakes are in the concept notes (folder `06 - Concepts`).

**In this file:** [[06 - Concepts/Mouse events|Mouse events (mouse_event)]] · [[06 - Concepts/Keyboard events|Keyboard events (keybd_event and virtual-key codes)]] · [[06 - Concepts/Hotkeys and message loop|Global hotkeys and the message loop]] · [[06 - Concepts/threading|threading]] · [[06 - Concepts/importlib and ast|importlib and ast (loading and reading Python files)]] · [[06 - Concepts/json|json]] · [[06 - Concepts/pytest|pytest (the test framework)]] · [[06 - Concepts/Fakes spies monkeypatch|Fakes, spies and monkeypatching]] · [[06 - Concepts/Windows API|The Windows API (user32, kernel32, gdi32 ...)]] · [[06 - Concepts/ctypes|ctypes (calling Windows from Python)]] · [[06 - Concepts/os module and paths|os and os.path (files and folders)]] · [[06 - Concepts/time - pausing and polling|time: pausing and polling]] · [[06 - Concepts/try except finally|try / except / finally]] · [[06 - Concepts/Input validation|Input validation]]

### 1. Mouse events (mouse_event)

**What it is.** `mouse_event` tells Windows that something happened with the mouse: a button went down, a button went up, or the wheel turned. Windows delivers it to the window under the cursor exactly like a real mouse, so the target program cannot tell the difference. A click is two events (down, then up); a drag is down, movement, up; a scroll is one wheel event. The cursor itself is moved separately with `SetCursorPos`.

**How this file uses it.** One test holds Shift, Ctrl and the left mouse button (`keybd_event` and `mouse_event(0x0002, ...)`), calls `release_everything()` and checks with `GetAsyncKeyState` that all three are up again.

**In the code:**

```python
# line 432
    user32.mouse_event(0x0002, 0, 0, 0, 0)
```

*Full explanation with example and common mistakes: [[06 - Concepts/Mouse events|Mouse events]].*

### 2. Keyboard events (keybd_event and virtual-key codes)

**What it is.** `keybd_event(vk, scan, flags, extra)` tells Windows that a keyboard key went down or up. The key is named by a **virtual-key code** - a number such as `0x0D` for Enter, `0x1B` for Esc or `0x74` for F5. Letters use the code of the capital letter (`A` is `0x41`), digits use their ASCII code. Windows delivers the event to the window that has the keyboard focus, so the target program sees a real key press.

**How this file uses it.** The kill-switch test *presses the hotkey for real* by sending Ctrl, Alt and F11 down and up with `keybd_event`, and waits for the callback to fire.

**In the code:**

```python
# line 417
        user32.keybd_event(vk, 0, 0, 0)

# line 419
        user32.keybd_event(vk, 0, 2, 0)

# line 430
    user32.keybd_event(0x10, 0, 0, 0)

# line 431
    user32.keybd_event(0x11, 0, 0, 0)
```

*Full explanation with example and common mistakes: [[06 - Concepts/Keyboard events|Keyboard events]].*

### 3. Global hotkeys and the message loop

**What it is.** Windows delivers events to a program as **messages** in a queue. A program that wants to react waits in a *message loop*: `GetMessageW` blocks until a message arrives, then the program handles it. `RegisterHotKey` asks Windows to send a special message (`WM_HOTKEY`, `0x0312`) whenever a key combination such as Ctrl+Alt+Esc is pressed - **even when another window is in front**. The kill switch uses this to stop everything at once.

**How this file uses it.** A fake `user32` records the `RegisterHotKey` call so the tests can check the parsed modifier and key codes (for example `ctrl+alt+esc` -> `0x0002 | 0x0001 | 0x4000` and `0x1B`) without really registering a hotkey; one test fires the real hotkey with simulated key presses.

**In the code:**

```python
# line 370
    def RegisterHotKey(self, hwnd, ident, modifiers, vk):

# line 395
    real_get = fake.GetMessageW

# line 396
    fake.GetMessageW = lambda *a: 0  # end the listener thread at once
```

*Full explanation with example and common mistakes: [[06 - Concepts/Hotkeys and message loop|Hotkeys and message loop]].*

### 4. threading

**What it is.** A *thread* is a second line of execution inside the same program. `threading` lets one part of the program wait or listen while the rest keeps working. This project uses it in two places: the **kill switch** listens for a global hotkey in the background, and the **action log** uses a **lock** so that several threads writing at once do not mix their lines.

**How this file uses it.** Starts 5 threads that log 40 entries each and checks that all 200 lines are complete; and waits on a `threading.Event` for the kill-switch callback.

**In the code:**

```python
# line 279
    threads = [threading.Thread(target=writer, args=(n,)) for n in range(5)]

# line 394
    stopper = threading.Event()

# line 411
    fired = threading.Event()
```

*Full explanation with example and common mistakes: [[06 - Concepts/threading|threading]].*

### 5. importlib and ast (loading and reading Python files)

**What it is.** `importlib` can load a Python file *by its path* under a name you choose, and `ast` can read a Python file's structure *without running it*. `pc_control.py` uses `importlib` to load each of the 90 standalone files only when first needed, and `ast` to read each file's first docstring line for the catalogue of actions. The tests use `ast` to check project rules (no classes, no imports between files).

**How this file uses it.** The helper `fresh(pc, name)` loads a brand-new copy of one control file with `importlib`, so tests of safe mode, the log and the kill switch start with clean global state.

**In the code:**

```python
# line 3
import importlib.util

# line 17
    spec = importlib.util.spec_from_file_location("fresh_" + name, path)

# line 18
    module = importlib.util.module_from_spec(spec)
```

*Full explanation with example and common mistakes: [[06 - Concepts/importlib and ast|importlib and ast]].*

### 6. json

**What it is.** JSON is a simple text format for data: `{"name": "x", "list": [1, 2]}`. The `json` module turns Python data into that text (`json.dumps`) and back (`json.load`, `json.loads`). The action log writes one JSON object per line, and `open_app` can read extra website names from `data/websites.json`.

**How this file uses it.** The tests check the log file's JSON-lines format through `read_log` (which parses each line with `json.loads`): the fields of an entry, non-English text, values JSON cannot store, damaged lines that must be skipped, and many threads writing at once.

*Full explanation with example and common mistakes: [[06 - Concepts/json|json]].*

### 7. pytest (the test framework)

**What it is.** pytest finds every function whose name starts with `test_` and runs it; a test passes if it finishes without a failed `assert` or an unexpected error. Around that simple idea it offers **fixtures** (prepared things a test can ask for by name), **parametrize** (run one test with many inputs), **monkeypatch** (temporarily replace something), `tmp_path` (a fresh temporary folder) and **marks** (labels such as `real`).

**How this file uses it.** 97 tests: `monkeypatch` for fake input and fake `user32`; `tmp_path` for log files; the helper `fresh` (a new copy of each control file) and the fixtures `log` and `safe`; `pytest.raises` for the errors.

**In the code:**

```python
# line 36
    with pytest.raises(ValueError):

# line 39
        with pytest.raises(TypeError):

# line 59
@pytest.mark.parametrize("falsy", [False, None, 0, "", [], {}, 0.0])

# line 83
    with pytest.raises(RuntimeError, match="exploded"):
```

*Full explanation with example and common mistakes: [[06 - Concepts/pytest|pytest]].*

### 8. Fakes, spies and monkeypatching

**What it is.** Some actions are too dangerous or disturbing to run for real in a test (lock the PC, shut down, switch Wi-Fi off, press keys in someone else's window). A *test double* is a stand-in that records what *would* have happened. A **spy** (`Spy` in `conftest.py`) replaces the Windows API object and records each `keybd_event` or `mouse_event` call instead of sending it. A **fake** (`FakeEndpoint`, `FakeUser32`) imitates a small part of something. **Monkeypatching** (`monkeypatch.setattr`) temporarily replaces a function or object for one test.

**How this file uses it.** `FakeUser32` records `RegisterHotKey` calls; fake `stdin` and `input` simulate a person answering *yes* or *no* to safe mode; a recorder replaces `time.sleep` to check retry's waiting times.

**In the code:**

```python
# line 296
    monkeypatch.setattr(sys, "stdin", types.SimpleNamespace(isatty=lambda: True))

# line 305
    monkeypatch.setattr("builtins.input", fake_input)

# line 330
    monkeypatch.setattr(sys, "stdin", None)

# line 332
    monkeypatch.setattr(sys, "stdin", types.SimpleNamespace(isatty=lambda: False))
```

*Full explanation with example and common mistakes: [[06 - Concepts/Fakes spies monkeypatch|Fakes spies monkeypatch]].*

### 9. The Windows API (user32, kernel32, gdi32 ...)

**What it is.** The *Windows API* (also called Win32) is the set of thousands of functions Windows offers to programs: open windows, read keys, draw pixels, query processes, change power state. They live in system libraries. This project calls only the handful it needs, always through `ctypes`, and every call is explained in the table of each file.

**How this file uses it.** This file calls the Windows functions listed below (libraries: `user32`). Each call goes through `ctypes`; the table says what every function does.

| Windows function | Library | What it does |
|---|---|---|
| `keybd_event` | user32 | Sends a keyboard event: arguments are the virtual-key code, a scan code (0), flags (0x0001 extended key, 0x0002 key up) and extra info (0). |
| `mouse_event` | user32 | Sends a mouse event: button down/up or wheel turn. The first argument is the flag (0x0002 left down, 0x0004 left up, 0x0800 wheel ...). |

*Full explanation with example and common mistakes: [[06 - Concepts/Windows API|Windows API]].*

### 10. ctypes (calling Windows from Python)

**What it is.** `ctypes` lets Python call functions that live in Windows' own system libraries (DLL files such as `user32.dll`) without installing anything. `ctypes.windll.user32` loads `user32.dll`; after that `user32.SetCursorPos(100, 200)` is an ordinary-looking Python call that moves the real cursor. This is how the mouse, keyboard, window, clipboard and screen files work.

**How this file uses it.** The file loads `user32` with `ctypes.windll` and calls its functions like Python functions.

**In the code:**

```python
# line 368
        self._real = ctypes.windll.user32

# line 415
    user32 = ctypes.windll.user32

# line 429
    user32 = ctypes.windll.user32
```

*Full explanation with example and common mistakes: [[06 - Concepts/ctypes|ctypes]].*

### 11. os and os.path (files and folders)

**What it is.** The `os` module talks to the operating system about files, folders and processes. `os.path` builds and checks file paths. The project uses it to create folders, walk through a folder tree, open a file with its default program, test whether a path exists, expand `~` to your user folder, and remove temporary files.

**How this file uses it.** Functions used in this file: `os.path.dirname`, `os.path.exists`, `os.path.join`.

| Function | What it does |
|---|---|
| `os.path.dirname` | The folder part of a path. |
| `os.path.exists` | True if the path exists. |
| `os.path.join` | Joins path parts with the correct separator. |

**In the code:**

```python
# line 16
    path = os.path.join(pc.ROOT, "control", name + ".py")

# line 210
    assert not os.path.exists(os.path.dirname(log.LOG_FILE))

# line 228
    log.log_action("x", {"obj": Thing(), "set": {1, 2}, "bytes": b"ab", "path": os.path}, Thing())
```

*Full explanation with example and common mistakes: [[06 - Concepts/os module and paths|os module and paths]].*

### 12. time: pausing and polling

**What it is.** `time.sleep(seconds)` pauses the program, and `time.time()` reads the clock. Together they make two patterns used all over this project: a **short pause** so another program has time to react (for example 0.05 s after moving the cursor), and **polling** - checking something again and again until it is true or a deadline passes (for example waiting for a window to open).

**How this file uses it.** This file uses `time.sleep(...)` pauses so the other program has time to react or so a waiting loop does not use the whole processor; `time.time()` reads the clock to compute a deadline (`end = time.time() + timeout`).

**In the code:**

```python
# line 25
    start = time.time()

# line 27
    assert 0.28 <= time.time() - start < 1.0

# line 54
    start = time.time()

# line 55
    assert pc.control.wait_until(lambda: time.time() - start > 0.5, timeout=5, interval=0.05) is True

# line 56
    assert 0.5 <= time.time() - start < 2
```

*Full explanation with example and common mistakes: [[06 - Concepts/time - pausing and polling|time - pausing and polling]].*

### 13. try / except / finally

**What it is.** `try` runs code that might fail. `except` catches a failure, and `finally` is a block that runs **no matter what** - whether the code succeeded, failed or returned early. This project relies on `finally` for one important promise: *whatever you pressed, you let go*. A key, a mouse button, a clipboard, a temporary file or a browser connection is always released, even if an error happens in the middle.

**How this file uses it.** The `try ... finally` blocks below make sure something is always put back or cleaned up - a pressed key or button, a clipboard, a temporary file, a debugging session - even when an error happens in the middle.

```python
# line 143
    try:
        with pytest.raises(RuntimeError):
            pc.control.retry(lambda: (_ for _ in ()).throw(RuntimeError("x")), times=4, delay=0.7)
    finally:
        mod.time.sleep = real
```

*Full explanation with example and common mistakes: [[06 - Concepts/try except finally|try except finally]].*

### 14. Input validation

**What it is.** *Check first, act second.* Before a function presses a key, moves the cursor, deletes a file or starts a program, it checks that every argument makes sense. A wrong command then stops with a clear error message instead of doing something half-way or something unwanted. The checks use `isinstance(...)` and `raise TypeError(...)` / `raise ValueError(...)`.

**How this file uses it.** Before anything is done, the file checks its arguments and raises a clear error for a wrong one. The errors it can raise by itself are listed below.

- line 81: `RuntimeError` - condition exploded
- line 108: `ValueError` - not yet
- line 131: `RuntimeError` - x
- line 267: `ValueError` - bad thing

*Full explanation with example and common mistakes: [[06 - Concepts/Input validation|Input validation]].*

<!-- concepts:end -->

## What it tests
The functions in the control folder - see [[03 - Folder overviews/Folder - control|Folder - control]].

> [!example]- Full code of test_control.py (436 lines)
> ```python
> """Timing and control: wait, wait_until, retry, kill switch, action log, safe mode."""
> import ctypes
> import importlib.util
> import json
> import os
> import sys
> import threading
> import time
> import types
>
> import pytest
>
>
> def fresh(pc, name):
>     """Load a brand-new copy of one control file (so its global state starts clean)."""
>     path = os.path.join(pc.ROOT, "control", name + ".py")
>     spec = importlib.util.spec_from_file_location("fresh_" + name, path)
>     module = importlib.util.module_from_spec(spec)
>     spec.loader.exec_module(module)
>     return module
>
>
> # ------------------------------------------------------------------------- wait
> def test_wait_pauses(pc):
>     start = time.time()
>     pc.control.wait(0.3)
>     assert 0.28 <= time.time() - start < 1.0
>
>
> def test_wait_zero_and_fraction(pc):
>     pc.control.wait(0)
>     pc.control.wait(0.01)
>
>
> def test_wait_bad_values(pc):
>     with pytest.raises(ValueError):
>         pc.control.wait(-1)
>     for bad in ("1", None, [1]):
>         with pytest.raises(TypeError):
>             pc.control.wait(bad)
>
>
> # ------------------------------------------------------------------- wait_until
> def test_wait_until_true_at_once(pc):
>     assert pc.control.wait_until(lambda: True, timeout=1) is True
>
>
> def test_wait_until_returns_the_value_of_the_condition(pc):
>     assert pc.control.wait_until(lambda: "found it", timeout=1) == "found it"
>     assert pc.control.wait_until(lambda: {"a": 1}, timeout=1) == {"a": 1}
>
>
> def test_wait_until_becomes_true_later(pc):
>     start = time.time()
>     assert pc.control.wait_until(lambda: time.time() - start > 0.5, timeout=5, interval=0.05) is True
>     assert 0.5 <= time.time() - start < 2
>
>
> @pytest.mark.parametrize("falsy", [False, None, 0, "", [], {}, 0.0])
> def test_wait_until_all_falsy_values_keep_waiting_then_none(pc, falsy):
>     start = time.time()
>     assert pc.control.wait_until(lambda: falsy, timeout=0.4, interval=0.05) is None
>     assert 0.4 <= time.time() - start < 1.5
>
>
> def test_wait_until_zero_timeout_checks_exactly_once_or_twice(pc):
>     calls = []
>     assert pc.control.wait_until(lambda: calls.append(1) or False, timeout=0, interval=0.01) is None
>     assert 1 <= len(calls) <= 2
>     assert pc.control.wait_until(lambda: True, timeout=0) is True
>
>
> def test_wait_until_checks_every_interval(pc):
>     calls = []
>     pc.control.wait_until(lambda: calls.append(1) or False, timeout=0.5, interval=0.1)
>     assert 4 <= len(calls) <= 8
>
>
> def test_wait_until_error_inside_condition_is_not_hidden(pc):
>     def broken():
>         raise RuntimeError("condition exploded")
>
>     with pytest.raises(RuntimeError, match="exploded"):
>         pc.control.wait_until(broken, timeout=1)
>
>
> def test_wait_until_bad_arguments(pc):
>     for bad in (None, 5, "text", True):
>         with pytest.raises(TypeError):
>             pc.control.wait_until(bad)
>     with pytest.raises(ValueError):
>         pc.control.wait_until(lambda: True, timeout=-1)
>
>
> # ------------------------------------------------------------------------ retry
> def test_retry_success_first_time_calls_once(pc):
>     calls = []
>     assert pc.control.retry(lambda: calls.append(1) or "ok", times=5) == "ok" and len(calls) == 1
>
>
> @pytest.mark.parametrize("fail_times", [1, 2, 4])
> def test_retry_succeeds_after_failures(pc, fail_times):
>     state = {"n": 0}
>
>     def flaky():
>         state["n"] += 1
>         if state["n"] <= fail_times:
>             raise ValueError("not yet")
>         return state["n"]
>
>     assert pc.control.retry(flaky, times=5, delay=0.01) == fail_times + 1
>
>
> def test_retry_gives_up_and_raises_the_last_error(pc):
>     state = {"n": 0}
>
>     def always():
>         state["n"] += 1
>         raise KeyError("attempt %d" % state["n"])
>
>     with pytest.raises(KeyError, match="attempt 3"):
>         pc.control.retry(always, times=3, delay=0.01)
>     assert state["n"] == 3
>
>
> def test_retry_times_one_is_a_single_try(pc):
>     state = {"n": 0}
>
>     def once():
>         state["n"] += 1
>         raise RuntimeError("x")
>
>     with pytest.raises(RuntimeError):
>         pc.control.retry(once, times=1)
>     assert state["n"] == 1
>
>
> def test_retry_waits_between_tries_but_not_after_the_last(pc):
>     mod = pc._module("control", "retry")
>     slept = []
>     real = mod.time.sleep
>     mod.time.sleep = slept.append
>     try:
>         with pytest.raises(RuntimeError):
>             pc.control.retry(lambda: (_ for _ in ()).throw(RuntimeError("x")), times=4, delay=0.7)
>     finally:
>         mod.time.sleep = real
>     assert slept == [0.7, 0.7, 0.7]
>
>
> @pytest.mark.parametrize("falsy", [False, None, 0, ""])
> def test_retry_fail_on_falsy(pc, falsy):
>     state = {"n": 0}
>
>     def sometimes():
>         state["n"] += 1
>         return falsy if state["n"] < 3 else "good"
>
>     assert pc.control.retry(sometimes, times=5, delay=0.01, fail_on_falsy=True) == "good"
>     state["n"] = 0
>     assert pc.control.retry(lambda: falsy, times=3, delay=0.01) == falsy  # without the flag a falsy result is accepted
>     with pytest.raises(RuntimeError, match="returned"):
>         pc.control.retry(lambda: falsy, times=2, delay=0.01, fail_on_falsy=True)
>
>
> @pytest.mark.parametrize("bad", [0, -1, 2.5, "3", None, True])
> def test_retry_bad_times(pc, bad):
>     called = []
>     with pytest.raises(ValueError):
>         pc.control.retry(lambda: called.append(1), times=bad)
>     assert called == []  # the action never ran (this used to raise a confusing "exceptions must derive from BaseException")
>
>
> def test_retry_action_must_be_callable(pc):
>     with pytest.raises(TypeError):
>         pc.control.retry("not a function")
>
>
> def test_retry_does_not_swallow_ctrl_c(pc):
>     state = {"n": 0}
>
>     def interrupted():
>         state["n"] += 1
>         raise KeyboardInterrupt
>
>     with pytest.raises(KeyboardInterrupt):
>         pc.control.retry(interrupted, times=5, delay=0.01)
>     assert state["n"] == 1
>
>
> # ------------------------------------------------------------------- action_log
> @pytest.fixture
> def log(pc, tmp_path):
>     mod = fresh(pc, "action_log")
>     mod.LOG_FILE = str(tmp_path / "logs" / "actions.log")
>     return mod
>
>
> def test_log_action_writes_json_lines(log):
>     log.log_action("click", {"x": 1, "y": 2}, "ok")
>     log.log_action("type", {"text": "hi"}, None)
>     entries = log.read_log()
>     assert [e["action"] for e in entries] == ["click", "type"]
>     assert entries[0]["details"] == {"x": 1, "y": 2} and entries[0]["result"] == "ok" and entries[1]["result"] is None
>     assert set(entries[0]) == {"time", "action", "details", "result"}
>     assert len(entries[0]["time"]) == 19
>
>
> def test_log_creates_the_folder_and_appends(log):
>     assert not os.path.exists(os.path.dirname(log.LOG_FILE))
>     log.log_action("a")
>     log.log_action("b")
>     assert len(open(log.LOG_FILE, encoding="utf-8").read().splitlines()) == 2
>
>
> def test_log_unicode_and_odd_values(log):
>     log.log_action("\u0928\u092e\u0938\u094d\u0924\u0947", {"emoji": "\U0001F600", "path": "C:\\x\\y"}, "line1\nline2")
>     e = log.read_log()[0]
>     assert e["action"] == "\u0928\u092e\u0938\u094d\u0924\u0947" and e["details"]["emoji"] == "\U0001F600" and e["result"] == "line1\nline2"
>     assert len(open(log.LOG_FILE, encoding="utf-8").read().splitlines()) == 1  # a newline in a value does not split the entry
>
>
> def test_log_values_that_are_not_json(log):
>     class Thing:
>         def __repr__(self):
>             return "<Thing>"
>
>     log.log_action("x", {"obj": Thing(), "set": {1, 2}, "bytes": b"ab", "path": os.path}, Thing())
>     assert log.read_log()[0]["details"]["obj"] == "<Thing>"
>
>
> def test_read_log_last_n_and_edge_values(log):
>     for i in range(10):
>         log.log_action("a%d" % i)
>     assert [e["action"] for e in log.read_log(3)] == ["a7", "a8", "a9"]
>     assert len(log.read_log(100)) == 10
>     assert log.read_log(0) == []
>     assert log.read_log(-4) == []
>
>
> def test_read_log_without_a_file(log):
>     assert log.read_log() == []
>
>
> def test_read_log_skips_damaged_lines(log):
>     log.log_action("good1")
>     with open(log.LOG_FILE, "a", encoding="utf-8") as f:
>         f.write("this is not json\n{broken\n\n")
>     log.log_action("good2")
>     assert [e["action"] for e in log.read_log()] == ["good1", "good2"]
>
>
> def test_logged_decorator_success_and_metadata(log):
>     @log.logged
>     def add(a, b=0):
>         """adds"""
>         return a + b
>
>     assert add(2, b=3) == 5 and add.__name__ == "add" and add.__doc__ == "adds"
>     e = log.read_log()[0]
>     assert e["action"] == "add" and e["result"] == 5 and e["details"] == {"args": [2], "kwargs": {"b": 3}}
>
>
> def test_logged_decorator_logs_and_reraises_errors(log):
>     @log.logged
>     def boom():
>         raise ValueError("bad thing")
>
>     with pytest.raises(ValueError, match="bad thing"):
>         boom()
>     assert log.read_log()[0]["result"] == "ERROR: bad thing"
>
>
> def test_log_is_safe_with_many_threads(log):
>     def writer(n):
>         for i in range(40):
>             log.log_action("t%d" % n, {"i": i}, "x" * 200)
>
>     threads = [threading.Thread(target=writer, args=(n,)) for n in range(5)]
>     [t.start() for t in threads]
>     [t.join() for t in threads]
>     entries = log.read_log(1000)
>     assert len(entries) == 200 and all(e["result"] == "x" * 200 for e in entries)  # no line was cut or mixed
>
>
> # -------------------------------------------------------------------- safe_mode
> @pytest.fixture
> def safe(pc):
>     mod = fresh(pc, "safe_mode")
>     yield mod
>     mod.set_safe_mode("normal")
>
>
> def tty(monkeypatch, answers):
>     """Pretend a person is at the console and answers with the given texts."""
>     monkeypatch.setattr(sys, "stdin", types.SimpleNamespace(isatty=lambda: True))
>     given = iter(answers)
>
>     def fake_input(prompt=""):
>         value = next(given)
>         if isinstance(value, BaseException):
>             raise value
>         return value
>
>     monkeypatch.setattr("builtins.input", fake_input)
>
>
> @pytest.mark.parametrize("action,level", [
>     ("delete_file", "dangerous"), ("shutdown_pc", "dangerous"), ("restart_pc", "dangerous"), ("kill", "dangerous"),
>     ("close_window", "dangerous"), ("send_message", "medium"), ("type_text", "medium"), ("write_file", "medium"),
>     ("click", "safe"), ("open_app", "safe"), ("anything_else", "safe"), ("", "safe"),
> ])
> def test_levels(safe, action, level):
>     assert safe.level_of(action) == level
>
>
> def test_safe_actions_never_ask(safe, monkeypatch):
>     tty(monkeypatch, [])  # an answer would raise StopIteration
>     assert safe.confirm_action("click") is True
>
>
> @pytest.mark.parametrize("answer,allowed", [("yes", True), ("y", True), ("YES", True), ("Y", True), (" yes ", True),
>                                              ("no", False), ("n", False), ("", False), ("maybe", False), ("yess", False), ("ok", False)])
> def test_dangerous_asks_and_needs_a_clear_yes(safe, monkeypatch, answer, allowed):
>     tty(monkeypatch, [answer])
>     assert safe.confirm_action("delete_file", "Delete it?") is allowed
>
>
> def test_dangerous_without_anyone_to_answer_is_refused(safe, monkeypatch):
>     monkeypatch.setattr(sys, "stdin", None)
>     assert safe.confirm_action("delete_file") is False
>     monkeypatch.setattr(sys, "stdin", types.SimpleNamespace(isatty=lambda: False))
>     assert safe.confirm_action("shutdown_pc") is False
>
>
> @pytest.mark.parametrize("problem", [EOFError(), KeyboardInterrupt()])
> def test_input_problems_mean_no(safe, monkeypatch, problem):
>     tty(monkeypatch, [problem])
>     assert safe.confirm_action("delete_file") is False
>
>
> def test_modes(safe, monkeypatch):
>     tty(monkeypatch, ["no"] * 10)
>     assert safe.confirm_action("type_text") is True            # normal: medium is allowed
>     safe.set_safe_mode("strict")
>     assert safe.confirm_action("type_text") is False           # strict: medium asks (and we said no)
>     assert safe.confirm_action("click") is True                # safe never asks
>     safe.set_safe_mode("off")
>     assert safe.confirm_action("delete_file") is True          # off: nothing asks
>     safe.set_safe_mode("normal")
>     assert safe.confirm_action("delete_file") is False
>
>
> @pytest.mark.parametrize("bad", ["", "STRICT", "loose", None, 1])
> def test_invalid_mode(safe, bad):
>     with pytest.raises(ValueError):
>         safe.set_safe_mode(bad)
>     assert safe.confirm_action("click") is True  # the old mode is still in place
>
>
> # ------------------------------------------------------------------ kill switch
> class FakeUser32:
>     """Records RegisterHotKey and plays back a hotkey press."""
>
>     def __init__(self, register_result=True):
>         self.registered = []
>         self.register_result = register_result
>         self._real = ctypes.windll.user32
>
>     def RegisterHotKey(self, hwnd, ident, modifiers, vk):
>         self.registered.append((modifiers, vk))
>         return self.register_result
>
>     def __getattr__(self, name):
>         return getattr(self._real, name)
>
>
> @pytest.mark.parametrize("bad", ["", "esc", "ctrl+", "+esc", "ctrl++esc", "ctrl+alt", "hyper+esc", "ctrl+notakey", None, 5])
> def test_invalid_hotkeys(pc, bad):
>     mod = fresh(pc, "kill_switch")
>     mod.user32 = FakeUser32()
>     with pytest.raises(ValueError):
>         mod.start_kill_switch(bad)
>     assert mod.user32.registered == []  # nothing was registered
>
>
> @pytest.mark.parametrize("hotkey,modifiers,vk", [
>     ("ctrl+alt+esc", 0x0002 | 0x0001, 0x1B), ("ctrl+shift+f12", 0x0002 | 0x0004, 0x7B),
>     ("CTRL + ALT + ESC", 0x0003, 0x1B), ("win+x", 0x0008, ord("X")), ("alt+q", 0x0001, ord("Q")),
> ])
> def test_hotkey_is_parsed_into_the_right_codes(pc, hotkey, modifiers, vk):
>     mod = fresh(pc, "kill_switch")
>     fake = mod.user32 = FakeUser32(register_result=True)
>     stopper = threading.Event()
>     real_get = fake.GetMessageW
>     fake.GetMessageW = lambda *a: 0  # end the listener thread at once
>     mod.start_kill_switch(hotkey, on_stop=stopper.set)
>     assert fake.registered == [(modifiers | 0x4000, vk)]
>
>
> def test_hotkey_already_taken_by_another_program(pc):
>     mod = fresh(pc, "kill_switch")
>     mod.user32 = FakeUser32(register_result=False)
>     with pytest.raises(RuntimeError, match="could not register"):
>         mod.start_kill_switch("ctrl+alt+f11")
>     assert not mod.is_stopped()
>
>
> def test_kill_switch_really_fires_and_releases_keys(pc):
>     mod = pc._module("control", "kill_switch")
>     fired = threading.Event()
>     mod.start_kill_switch("ctrl+alt+f11", on_stop=fired.set)
>     mod.start_kill_switch("ctrl+alt+f11", on_stop=fired.set)  # a second start is harmless
>     assert not mod.is_stopped()
>     user32 = ctypes.windll.user32
>     for vk in (0x11, 0x12, 0x7A):
>         user32.keybd_event(vk, 0, 0, 0)
>     for vk in (0x7A, 0x12, 0x11):
>         user32.keybd_event(vk, 0, 2, 0)
>     assert fired.wait(5), "the hotkey did not trigger the stop"
>     assert mod.is_stopped()
>     from conftest import key_is_down
>     assert not key_is_down(0x11) and not key_is_down(0x12)
>
>
> def test_release_everything_lets_go_of_held_keys_and_buttons(pc):
>     from conftest import key_is_down
>     mod = pc._module("control", "kill_switch")
>     user32 = ctypes.windll.user32
>     user32.keybd_event(0x10, 0, 0, 0)
>     user32.keybd_event(0x11, 0, 0, 0)
>     user32.mouse_event(0x0002, 0, 0, 0, 0)
>     assert key_is_down(0x10) and key_is_down(0x11) and key_is_down(0x01)
>     mod.release_everything()
>     time.sleep(0.1)
>     assert not key_is_down(0x10) and not key_is_down(0x11) and not key_is_down(0x01)
> ```

See also: [[02 - Overview/Tests overview]] · [[02 - Overview/How to run]] · [[00 - MAIN INFO]]
