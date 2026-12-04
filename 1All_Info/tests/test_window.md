---
title: "test_window.py"
aliases:
  - "test_window.py"
  - "test_window"
type: "test-file"
path: "tests/test_window.py"
source: "C:\\Users\\samir\\OneDrive\\Desktop\\BBT\\Voice-Controlled PC Assistant\\tests\\test_window.py"
lines: 358
tests: 83
covers: "window"
concepts:
  - "[[06 - Concepts/subprocess]]"
  - "[[06 - Concepts/pytest]]"
  - "[[06 - Concepts/tkinter]]"
  - "[[06 - Concepts/time - pausing and polling]]"
  - "[[06 - Concepts/try except finally]]"
tags:
  - "voice-pc-assistant"
  - "tests"
  - "folder/window"
---
# test_window.py

> Real test windows: list, find (case, exact, odd titles, handles), focus, every state change in many orders, close, move, resize, active window and waiting for a window that opens later.

**83 tests.** Run just this file with `python -B -m pytest tests/test_window.py`.

## What it covers
Real test windows: list, find (case, exact, odd titles, handles), focus, every state change in many orders, close, move, resize, active window and waiting for a window that opens later.

## Test functions
A function with several cases (written as `parametrize`) runs once per case, so the number of cases can be larger than the number of functions.

| Test | Cases | Note |
|---|---|---|
| `test_list_windows_shape` | 1 |  |
| `test_list_windows_states` | 1 |  |
| `test_list_windows_hidden_option` | 1 |  |
| `test_same_title_twice_lists_both_and_finds_first` | 1 |  |
| `test_find_by_part_of_title_any_case` | 1 |  |
| `test_find_exact` | 1 |  |
| `test_find_missing_is_none` | 1 |  |
| `test_find_odd_titles` | 5 |  |
| `test_find_unicode_title` | 1 |  |
| `test_find_by_handle_number` | 1 |  |
| `test_find_by_invalid_handle_is_none` | 6 |  |
| `test_find_empty_title_is_refused` | 4 | An empty title used to match the first window of any program. |
| `test_find_wrong_type` | 6 |  |
| `test_focus_brings_it_to_the_front` | 1 |  |
| `test_focus_restores_a_minimized_window` | 1 |  |
| `test_focus_keeps_a_maximized_window_maximized` | 1 |  |
| `test_focus_by_handle_and_does_not_leave_keys_down` | 1 |  |
| `test_state_changes` | 10 |  |
| `test_actions_on_a_missing_window` | 5 |  |
| `test_move_and_resize_missing_window` | 1 |  |
| `test_close_really_closes_and_second_close_fails` | 1 |  |
| `test_close_by_handle` | 1 |  |
| `test_close_a_minimized_window` | 1 |  |
| `test_close_only_closes_the_matching_window` | 1 |  |
| `test_move` | 6 |  |
| `test_move_far_off_screen_is_allowed` | 1 |  |
| `test_resize` | 4 |  |
| `test_resize_to_tiny_and_huge_do_not_crash` | 1 |  |
| `test_resize_zero_or_negative` | 4 |  |
| `test_move_resize_wrong_types` | 4 |  |
| `test_move_and_resize_restore_a_minimized_or_maximized_window_first` | 2 |  |
| `test_get_active_window_shape` | 1 |  |
| `test_wait_returns_at_once_if_open` | 1 |  |
| `test_wait_for_a_window_that_opens_later` | 1 |  |
| `test_wait_times_out_with_none` | 1 |  |
| `test_wait_zero_timeout_checks_once` | 1 |  |
| `test_wait_exact_option_and_bad_timeout` | 1 |  |
| `test_wait_for_window_empty_title` | 1 |  |

<!-- concepts:start -->
## Concepts explained

> [!info] What this section is
> It explains, in plain language, every tool, library and Windows idea this file relies on. For each one you get **what it is**, then **exactly how this file uses it**, with the real lines of code. Longer versions with examples and common mistakes are in the concept notes (folder `06 - Concepts`).

**In this file:** [[06 - Concepts/subprocess|subprocess]] · [[06 - Concepts/pytest|pytest (the test framework)]] · [[06 - Concepts/tkinter|tkinter (the test windows)]] · [[06 - Concepts/time - pausing and polling|time: pausing and polling]] · [[06 - Concepts/try except finally|try / except / finally]]

### 1. subprocess

**What it is.** `subprocess` is the Python module for starting another program from your own program. Python launches the other program as a separate *process*, can wait for it to finish, and can collect what it printed (its *standard output*), what it complained about (its *standard error*) and a number saying how it ended (its *exit code*). It is how a Python file can use tools that Python itself does not have, such as Windows PowerShell or `shutdown.exe`.

**How this file uses it.** Starts separate Python processes with a `tkinter` window (`subprocess.Popen([sys.executable, "-c", code])`), including one that opens its window after a delay, to test `wait_for_window`.

**The call on line 325, explained** (`subprocess.Popen`):

| Part of the command | Meaning |
|---|---|
| `subprocess.Popen` | starts the program and does **not** wait for it |

*Full explanation with example and common mistakes: [[06 - Concepts/subprocess|subprocess]].*

### 2. pytest (the test framework)

**What it is.** pytest finds every function whose name starts with `test_` and runs it; a test passes if it finishes without a failed `assert` or an unexpected error. Around that simple idea it offers **fixtures** (prepared things a test can ask for by name), **parametrize** (run one test with many inputs), **monkeypatch** (temporarily replace something), `tmp_path` (a fresh temporary folder) and **marks** (labels such as `real`).

**How this file uses it.** 83 tests: `parametrize` over state sequences, titles and sizes; `pytest.raises` for errors; the `tk_app` fixture supplies the real windows.

**In the code:**

```python
# line 92
@pytest.mark.parametrize("title", ["[brackets](1)*+?", "dots...and\\slashes", "100% done & more", "A" * 150, "tab and  double  space"])

# line 113
@pytest.mark.parametrize("hwnd", [0, 1, 999999999, -5, 2 ** 40, 2 ** 70])

# line 118
@pytest.mark.parametrize("empty", ["", " ", "\t", "\n  "])

# line 121
    with pytest.raises(ValueError):
```

*Full explanation with example and common mistakes: [[06 - Concepts/pytest|pytest]].*

### 3. tkinter (the test windows)

**What it is.** `tkinter` is Python's built-in toolkit for simple windows. The tests use it to create a **real window** with a text box and a drawing area (`Canvas`) that records every mouse event it receives. That lets a test prove that `pc.mouse.click(...)` really produced a press and a release at the right spot, or that `pc.keyboard.type_text(...)` really typed the text.

**How this file uses it.** The `tk_app` fixture starts small `tkinter` windows with unique titles in their own processes; these are the windows that the tests list, find, focus, minimize, maximize, move, resize and close.

**In the code:**

```python
# line 324
    code = ("import time, tkinter as tk; time.sleep(1.5); r = tk.Tk(); r.title(%r); r.geometry('200x100+300+300'); r.mainloop()" % title)
```

*Full explanation with example and common mistakes: [[06 - Concepts/tkinter|tkinter]].*

### 4. time: pausing and polling

**What it is.** `time.sleep(seconds)` pauses the program, and `time.time()` reads the clock. Together they make two patterns used all over this project: a **short pause** so another program has time to react (for example 0.05 s after moving the cursor), and **polling** - checking something again and again until it is true or a deadline passes (for example waiting for a window to open).

**How this file uses it.** This file uses `time.sleep(...)` pauses so the other program has time to react or so a waiting loop does not use the whole processor; `time.time()` reads the clock to compute a deadline (`end = time.time() + timeout`).

**In the code:**

```python
# line 13
    return "%s_%d_%d" % (prefix, next(counter), int(time.time() * 1000) % 100000)

# line 17
    time.sleep(seconds)

# line 22
    end = time.time() + wait

# line 25
        if w or time.time() > end:

# line 27
        time.sleep(0.15)
```

*Full explanation with example and common mistakes: [[06 - Concepts/time - pausing and polling|time - pausing and polling]].*

### 5. try / except / finally

**What it is.** `try` runs code that might fail. `except` catches a failure, and `finally` is a block that runs **no matter what** - whether the code succeeded, failed or returned early. This project relies on `finally` for one important promise: *whatever you pressed, you let go*. A key, a mouse button, a clipboard, a temporary file or a browser connection is always released, even if an error happens in the middle.

**How this file uses it.** The `try ... finally` blocks below make sure something is always put back or cleaned up - a pressed key or button, a clipboard, a temporary file, a debugging session - even when an error happens in the middle.

```python
# line 326
    try:
        start = time.time()
        found = pc.window.wait_for_window(title, timeout=15)
        assert found and 1.0 < time.time() - start < 12
    finally:
        proc.kill()
```

*Full explanation with example and common mistakes: [[06 - Concepts/try except finally|try except finally]].*

<!-- concepts:end -->

## What it tests
The functions in the window folder - see [[03 - Folder overviews/Folder - window|Folder - window]].

> [!example]- Full code of test_window.py (358 lines)
> ```python
> """Window management: list, find, focus, minimize/maximize/restore, close, move, resize, wait."""
> import itertools
> import subprocess
> import sys
> import time
>
> import pytest
>
> counter = itertools.count(1)
>
>
> def unique(prefix="WT"):
>     return "%s_%d_%d" % (prefix, next(counter), int(time.time() * 1000) % 100000)
>
>
> def settle(seconds=0.4):
>     time.sleep(seconds)
>
>
> def state_of(pc, title, wait=3):
>     """State of a window, waiting a moment if it is briefly invisible during an animation."""
>     end = time.time() + wait
>     while True:
>         w = pc.window.find_window(title)
>         if w or time.time() > end:
>             return w["state"] if w else None
>         time.sleep(0.15)
>
>
> # ---------------------------------------------------------------- list_windows
> def test_list_windows_shape(pc, tk_app):
>     title = unique()
>     tk_app(title)
>     windows = pc.window.list_windows()
>     assert windows and all(set(w) == {"hwnd", "title", "pid", "process", "x", "y", "width", "height", "state"} for w in windows)
>     mine = [w for w in windows if w["title"] == title]
>     assert len(mine) == 1
>     w = mine[0]
>     assert isinstance(w["hwnd"], int) and w["pid"] > 0 and "python" in w["process"].lower()
>     assert w["state"] == "normal" and (w["width"], w["height"]) == (316, 239) or w["width"] > 100
>     assert all(w["title"] for w in windows)  # windows without a title are never listed
>
>
> def test_list_windows_states(pc, tk_app):
>     title = unique()
>     tk_app(title)
>     pc.window.minimize_window(title); settle()
>     assert next(w for w in pc.window.list_windows() if w["title"] == title)["state"] == "minimized"
>     pc.window.maximize_window(title); settle()
>     assert next(w for w in pc.window.list_windows() if w["title"] == title)["state"] == "maximized"
>
>
> def test_list_windows_hidden_option(pc):
>     visible = pc.window.list_windows()
>     everything = pc.window.list_windows(include_hidden=True)
>     assert len(everything) >= len(visible)
>     assert {w["hwnd"] for w in visible} <= {w["hwnd"] for w in everything}
>
>
> def test_same_title_twice_lists_both_and_finds_first(pc, tk_app):
>     title = unique()
>     tk_app(title)
>     second = tk_app(title)
>     deadline = time.time() + 10
>     while time.time() < deadline and len([w for w in pc.window.list_windows() if w["title"] == title]) < 2:
>         time.sleep(0.2)  # the second window needs a moment to appear
>     assert len([w for w in pc.window.list_windows() if w["title"] == title]) == 2
>     assert pc.window.find_window(title)["title"] == title
>
>
> # ---------------------------------------------------------------- find_window
> def test_find_by_part_of_title_any_case(pc, tk_app):
>     title = unique("FindMeNow")
>     tk_app(title)
>     for query in (title, title.lower(), title.upper(), "findmenow", "FINDMENOW", title[3:12], "  %s  " % title):
>         found = pc.window.find_window(query)
>         assert found and found["title"] == title, query
>
>
> def test_find_exact(pc, tk_app):
>     title = unique("ExactTitle")
>     tk_app(title)
>     assert pc.window.find_window(title, exact=True)["title"] == title
>     assert pc.window.find_window(title.lower(), exact=True)["title"] == title  # exact, but still not case sensitive
>     assert pc.window.find_window(title[:-1], exact=True) is None
>
>
> def test_find_missing_is_none(pc):
>     assert pc.window.find_window("no such window " + unique()) is None
>
>
> @pytest.mark.parametrize("title", ["[brackets](1)*+?", "dots...and\\slashes", "100% done & more", "A" * 150, "tab and  double  space"])
> def test_find_odd_titles(pc, tk_app, title):
>     full = title + " " + unique("Q")
>     tk_app(full)
>     assert pc.window.find_window(full, exact=True)["title"] == full
>     assert pc.window.find_window(title)["title"] == full
>
>
> def test_find_unicode_title(pc, tk_app):
>     title = "नमस्ते 日本語 " + unique()
>     tk_app(title)
>     assert pc.window.find_window("नमस्ते")["title"] == title
>
>
> def test_find_by_handle_number(pc, tk_app):
>     title = unique()
>     tk_app(title)
>     hwnd = pc.window.find_window(title)["hwnd"]
>     assert pc.window.find_window(hwnd)["title"] == title
>
>
> @pytest.mark.parametrize("hwnd", [0, 1, 999999999, -5, 2 ** 40, 2 ** 70])
> def test_find_by_invalid_handle_is_none(pc, hwnd):
>     assert pc.window.find_window(hwnd) is None
>
>
> @pytest.mark.parametrize("empty", ["", " ", "\t", "\n  "])
> def test_find_empty_title_is_refused(pc, empty):
>     """An empty title used to match the first window of any program."""
>     with pytest.raises(ValueError):
>         pc.window.find_window(empty)
>
>
> @pytest.mark.parametrize("bad", [None, 1.5, [], {}, b"title", True])
> def test_find_wrong_type(pc, bad):
>     with pytest.raises(TypeError):
>         pc.window.find_window(bad)
>
>
> # --------------------------------------------------------------- focus_window
> def test_focus_brings_it_to_the_front(pc, tk_app):
>     a, b = unique("A"), unique("B")
>     tk_app(a); tk_app(b)
>     assert pc.window.focus_window(a) is True
>     settle()
>     assert pc.window.get_active_window()["title"] == a
>     assert pc.window.focus_window(b) is True
>     settle()
>     assert pc.window.get_active_window()["title"] == b
>
>
> def test_focus_restores_a_minimized_window(pc, tk_app):
>     title = unique()
>     tk_app(title)
>     pc.window.minimize_window(title); settle()
>     assert pc.window.focus_window(title) is True
>     settle()
>     assert pc.window.find_window(title)["state"] == "normal"
>
>
> def test_focus_keeps_a_maximized_window_maximized(pc, tk_app):
>     title = unique()
>     tk_app(title)
>     pc.window.maximize_window(title); settle()
>     pc.window.focus_window(title); settle()
>     assert pc.window.find_window(title)["state"] == "maximized"
>
>
> def test_focus_by_handle_and_does_not_leave_keys_down(pc, tk_app):
>     from conftest import key_is_down
>     title = unique()
>     tk_app(title)
>     pc.window.focus_window(pc.window.find_window(title)["hwnd"])
>     assert not key_is_down(0x12) and not key_is_down(0x11)  # no stuck Alt/Ctrl (an old version tapped Alt)
>
>
> # --------------------------------------------- minimize / maximize / restore
> @pytest.mark.parametrize("sequence,expected", [
>     (["minimize"], "minimized"), (["maximize"], "maximized"), (["restore"], "normal"),
>     (["minimize", "restore"], "normal"), (["maximize", "restore"], "normal"),
>     (["minimize", "minimize"], "minimized"), (["maximize", "maximize"], "maximized"),
>     (["minimize", "maximize"], "maximized"), (["maximize", "minimize"], "minimized"),
>     (["maximize", "minimize", "restore"], "maximized"),  # like the taskbar: comes back as it was
> ])
> def test_state_changes(pc, tk_app, sequence, expected):
>     title = unique()
>     tk_app(title)
>     for step in sequence:
>         assert getattr(pc.window, step + "_window")(title) is True
>         settle(0.3)
>     assert state_of(pc, title) == expected
>
>
> @pytest.mark.parametrize("function", ["minimize_window", "maximize_window", "restore_window", "focus_window",
>                                       "close_window"])
> def test_actions_on_a_missing_window(pc, function):
>     with pytest.raises(LookupError):
>         getattr(pc.window, function)("no such window " + unique())
>
>
> def test_move_and_resize_missing_window(pc):
>     with pytest.raises(LookupError):
>         pc.window.move_window("no such window " + unique(), 1, 1)
>     with pytest.raises(LookupError):
>         pc.window.resize_window("no such window " + unique(), 100, 100)
>
>
> # ----------------------------------------------------------------------- close
> def test_close_really_closes_and_second_close_fails(pc, tk_app):
>     title = unique()
>     proc = tk_app(title)
>     assert pc.window.close_window(title) is True
>     assert proc.wait(timeout=10) == 0
>     assert pc.window.find_window(title) is None
>     with pytest.raises(LookupError):
>         pc.window.close_window(title)
>
>
> def test_close_by_handle(pc, tk_app):
>     title = unique()
>     proc = tk_app(title)
>     pc.window.close_window(pc.window.find_window(title)["hwnd"])
>     assert proc.wait(timeout=10) == 0
>
>
> def test_close_a_minimized_window(pc, tk_app):
>     title = unique()
>     proc = tk_app(title)
>     pc.window.minimize_window(title); settle()
>     pc.window.close_window(title)
>     assert proc.wait(timeout=10) == 0
>
>
> def test_close_only_closes_the_matching_window(pc, tk_app):
>     a, b = unique("KeepMe"), unique("CloseMe")
>     pa = tk_app(a); pb = tk_app(b)
>     pc.window.close_window(b)
>     assert pb.wait(timeout=10) == 0
>     assert pa.poll() is None and pc.window.find_window(a)
>
>
> # ------------------------------------------------------------------- move/resize
> @pytest.mark.parametrize("x,y", [(10, 10), (0, 0), (300, 200), (700, 50), (-100, 50), (100.7, 80.2)])
> def test_move(pc, tk_app, x, y):
>     title = unique()
>     tk_app(title)
>     assert pc.window.move_window(title, x, y) is True
>     settle(0.3)
>     w = pc.window.find_window(title)
>     assert (w["x"], w["y"]) == (int(x), int(y))
>
>
> def test_move_far_off_screen_is_allowed(pc, tk_app):
>     title = unique()
>     tk_app(title)
>     pc.window.move_window(title, 9000, 9000)
>     settle(0.3)
>     assert pc.window.find_window(title)["x"] > 3000
>
>
> @pytest.mark.parametrize("w,h", [(640, 480), (300, 200), (900, 700), (500.9, 400.2)])
> def test_resize(pc, tk_app, w, h):
>     title = unique()
>     tk_app(title)
>     assert pc.window.resize_window(title, w, h) is True
>     settle(0.3)
>     got = pc.window.find_window(title)
>     assert (got["width"], got["height"]) == (int(w), int(h))
>
>
> def test_resize_to_tiny_and_huge_do_not_crash(pc, tk_app):
>     title = unique()
>     tk_app(title)
>     assert pc.window.resize_window(title, 1, 1) is True
>     assert pc.window.resize_window(title, 20000, 20000) is True
>     assert pc.window.find_window(title)["width"] >= 1
>
>
> @pytest.mark.parametrize("w,h", [(0, 100), (100, 0), (-5, 100), (100, -5)])
> def test_resize_zero_or_negative(pc, tk_app, w, h):
>     title = unique()
>     tk_app(title)
>     with pytest.raises(ValueError):
>         pc.window.resize_window(title, w, h)
>
>
> @pytest.mark.parametrize("bad", ["10", None, True, [1]])
> def test_move_resize_wrong_types(pc, tk_app, bad):
>     title = unique()
>     tk_app(title)
>     with pytest.raises(TypeError):
>         pc.window.move_window(title, bad, 10)
>     with pytest.raises(TypeError):
>         pc.window.move_window(title, 10, bad)
>     with pytest.raises(TypeError):
>         pc.window.resize_window(title, bad, 100)
>
>
> @pytest.mark.parametrize("state", ["minimize", "maximize"])
> def test_move_and_resize_restore_a_minimized_or_maximized_window_first(pc, tk_app, state):
>     title = unique()
>     tk_app(title)
>     getattr(pc.window, state + "_window")(title); settle()
>     pc.window.move_window(title, 120, 130); settle(0.3)
>     assert pc.window.find_window(title)["state"] == "normal"
>     getattr(pc.window, state + "_window")(title); settle()
>     pc.window.resize_window(title, 500, 400); settle(0.3)
>     got = pc.window.find_window(title)
>     assert got["state"] == "normal" and (got["width"], got["height"]) == (500, 400)
>
>
> # ---------------------------------------------------------------- active window
> def test_get_active_window_shape(pc, tk_app):
>     title = unique()
>     tk_app(title)
>     pc.window.focus_window(title); settle()
>     w = pc.window.get_active_window()
>     assert w["title"] == title and w["hwnd"] == pc.window.find_window(title)["hwnd"]
>     assert set(w) == {"hwnd", "title", "pid", "process", "x", "y", "width", "height", "state"}
>
>
> # ----------------------------------------------------------------- wait_for_window
> def test_wait_returns_at_once_if_open(pc, tk_app):
>     title = unique()
>     tk_app(title)
>     start = time.time()
>     assert pc.window.wait_for_window(title, timeout=10)["title"] == title
>     assert time.time() - start < 2
>
>
> def test_wait_for_a_window_that_opens_later(pc):
>     title = unique("Late")
>     code = ("import time, tkinter as tk; time.sleep(1.5); r = tk.Tk(); r.title(%r); r.geometry('200x100+300+300'); r.mainloop()" % title)
>     proc = subprocess.Popen([sys.executable, "-c", code])
>     try:
>         start = time.time()
>         found = pc.window.wait_for_window(title, timeout=15)
>         assert found and 1.0 < time.time() - start < 12
>     finally:
>         proc.kill()
>
>
> def test_wait_times_out_with_none(pc):
>     start = time.time()
>     assert pc.window.wait_for_window("never opens " + unique(), timeout=1.0, interval=0.1) is None
>     assert 0.9 <= time.time() - start < 3
>
>
> def test_wait_zero_timeout_checks_once(pc, tk_app):
>     title = unique()
>     tk_app(title)
>     assert pc.window.wait_for_window(title, timeout=0) is not None
>     assert pc.window.wait_for_window("zzz " + unique(), timeout=0) is None
>
>
> def test_wait_exact_option_and_bad_timeout(pc, tk_app):
>     title = unique("Exact")
>     tk_app(title)
>     assert pc.window.wait_for_window(title, timeout=2, exact=True)
>     assert pc.window.wait_for_window(title[:-1], timeout=0.3, exact=True) is None
>     with pytest.raises(ValueError):
>         pc.window.wait_for_window(title, timeout=-1)
>
>
> def test_wait_for_window_empty_title(pc):
>     with pytest.raises(ValueError):
>         pc.window.wait_for_window("", timeout=0.2)
> ```

See also: [[02 - Overview/Tests overview]] · [[02 - Overview/How to run]] · [[00 - MAIN INFO]]
