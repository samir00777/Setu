---
title: "test_mouse.py"
aliases:
  - "test_mouse.py"
  - "test_mouse"
type: "test-file"
path: "tests/test_mouse.py"
source: "C:\\Users\\samir\\OneDrive\\Desktop\\BBT\\Voice-Controlled PC Assistant\\tests\\test_mouse.py"
lines: 338
tests: 72
covers: "mouse"
concepts:
  - "[[06 - Concepts/Mouse events]]"
  - "[[06 - Concepts/pytest]]"
  - "[[06 - Concepts/Fakes spies monkeypatch]]"
  - "[[06 - Concepts/time - pausing and polling]]"
  - "[[06 - Concepts/try except finally]]"
tags:
  - "voice-pc-assistant"
  - "tests"
  - "folder/mouse"
---
# test_mouse.py

> Real events received by a test window (press, release, double, right, middle, wheel deltas, drag motion), exact event codes through the Spy, a drag that fails halfway and must still release, and every bad argument.

**72 tests.** Run just this file with `python -B -m pytest tests/test_mouse.py`.

## What it covers
Real events received by a test window (press, release, double, right, middle, wheel deltas, drag motion), exact event codes through the Spy, a drag that fails halfway and must still release, and every bad argument.

## Test functions
A function with several cases (written as `parametrize`) runs once per case, so the number of cases can be larger than the number of functions.

| Test | Cases |
|---|---|
| `test_move_instant` | 6 |
| `test_move_float_coordinates_are_truncated` | 1 |
| `test_move_smooth_reaches_target_and_takes_time` | 1 |
| `test_move_smooth_zero_distance` | 1 |
| `test_move_outside_screen_is_clamped_not_an_error` | 1 |
| `test_move_rejects_non_numbers` | 6 |
| `test_move_negative_duration` | 1 |
| `test_left_click_at_coordinates` | 1 |
| `test_click_without_coordinates_uses_current_position` | 1 |
| `test_double_click` | 1 |
| `test_right_click` | 1 |
| `test_middle_click` | 1 |
| `test_click_repeat_count` | 4 |
| `test_click_each_button_with_spy` | 3 |
| `test_click_bad_button` | 7 |
| `test_click_bad_count` | 6 |
| `test_click_needs_both_coordinates_or_neither` | 1 |
| `test_click_bad_coordinates` | 4 |
| `test_failed_click_does_not_press_anything` | 1 |
| `test_hold_then_release` | 1 |
| `test_release_without_hold_is_harmless` | 1 |
| `test_hold_release_validation` | 1 |
| `test_drag_presses_moves_releases` | 1 |
| `test_drag_zero_length_and_zero_duration` | 1 |
| `test_drag_with_right_button` | 1 |
| `test_drag_always_releases_even_when_it_fails_midway` | 1 |
| `test_drag_bad_coordinates` | 6 |
| `test_drag_bad_duration_and_button` | 1 |
| `test_scroll_up_and_down_notches` | 1 |
| `test_scroll_helpers_default_three_notches` | 1 |
| `test_scroll_fraction_and_zero` | 1 |
| `test_scroll_direction_flags` | 4 |
| `test_scroll_horizontal_argument` | 1 |
| `test_scroll_limits_and_types` | 1 |
| `test_scroll_validation_happens_before_anything_moves` | 1 |

<!-- concepts:start -->
## Concepts explained

> [!info] What this section is
> It explains, in plain language, every tool, library and Windows idea this file relies on. For each one you get **what it is**, then **exactly how this file uses it**, with the real lines of code. Longer versions with examples and common mistakes are in the concept notes (folder `06 - Concepts`).

**In this file:** [[06 - Concepts/Mouse events|Mouse events (mouse_event)]] · [[06 - Concepts/pytest|pytest (the test framework)]] · [[06 - Concepts/Fakes spies monkeypatch|Fakes, spies and monkeypatching]] · [[06 - Concepts/time - pausing and polling|time: pausing and polling]] · [[06 - Concepts/try except finally|try / except / finally]]

### 1. Mouse events (mouse_event)

**What it is.** `mouse_event` tells Windows that something happened with the mouse: a button went down, a button went up, or the wheel turned. Windows delivers it to the window under the cursor exactly like a real mouse, so the target program cannot tell the difference. A click is two events (down, then up); a drag is down, movement, up; a scroll is one wheel event. The cursor itself is moved separately with `SetCursorPos`.

**How this file uses it.** Two ways of checking events: a real window that receives them, and a `Spy` that records the exact `mouse_event` calls (flags and wheel values) without sending them.

**In the code:**

```python
# line 123
    flags = [c[1] for c in spy.calls if c[0] == "mouse_event"]

# line 291
    assert spy.calls == [("mouse_event", 0x0800, 0, 0, 60, 0)]

# line 306
    assert spy.calls == [("mouse_event", flag, 0, 0, delta, 0)]

# line 317
    assert spy.calls == [("mouse_event", 0x1000, 0, 0, (-240) & 0xFFFFFFFF, 0)]
```

*Full explanation with example and common mistakes: [[06 - Concepts/Mouse events|Mouse events]].*

### 2. pytest (the test framework)

**What it is.** pytest finds every function whose name starts with `test_` and runs it; a test passes if it finishes without a failed `assert` or an unexpected error. Around that simple idea it offers **fixtures** (prepared things a test can ask for by name), **parametrize** (run one test with many inputs), **monkeypatch** (temporarily replace something), `tmp_path` (a fresh temporary folder) and **marks** (labels such as `real`).

**How this file uses it.** 72 tests: `parametrize` for bad numbers and buttons, `pytest.raises` for every error case, `monkeypatch` to make the drag fail halfway, and the shared `lab` window and `Spy` from `conftest.py`.

**In the code:**

```python
# line 12
@pytest.mark.parametrize("x,y", [(0, 0), (1, 1), (100, 100), (500, 400), (960, 540), (1919, 1079)])

# line 45
@pytest.mark.parametrize("bad", BAD_NUMBERS)

# line 47
    with pytest.raises(TypeError):

# line 49
    with pytest.raises(TypeError):
```

*Full explanation with example and common mistakes: [[06 - Concepts/pytest|pytest]].*

### 3. Fakes, spies and monkeypatching

**What it is.** Some actions are too dangerous or disturbing to run for real in a test (lock the PC, shut down, switch Wi-Fi off, press keys in someone else's window). A *test double* is a stand-in that records what *would* have happened. A **spy** (`Spy` in `conftest.py`) replaces the Windows API object and records each `keybd_event` or `mouse_event` call instead of sending it. A **fake** (`FakeEndpoint`, `FakeUser32`) imitates a small part of something. **Monkeypatching** (`monkeypatch.setattr`) temporarily replaces a function or object for one test.

**How this file uses it.** The `Spy` records the exact `mouse_event` flags and wheel values (`[("mouse_event", 0x0800, 0, 0, 60, 0)]`), proving what *would* be sent - including that a refused click sends nothing.

**In the code:**

```python
# line 6
from conftest import Spy, key_is_down

# line 117
    spy, real = Spy(), mod.user32

# line 154
    spy, real = Spy(), mod.user32

# line 231
    monkeypatch.setattr(mod.time, "sleep", exploding_sleep)
```

*Full explanation with example and common mistakes: [[06 - Concepts/Fakes spies monkeypatch|Fakes spies monkeypatch]].*

### 4. time: pausing and polling

**What it is.** `time.sleep(seconds)` pauses the program, and `time.time()` reads the clock. Together they make two patterns used all over this project: a **short pause** so another program has time to react (for example 0.05 s after moving the cursor), and **polling** - checking something again and again until it is true or a deadline passes (for example waiting for a window to open).

**How this file uses it.** This file uses `time.sleep(...)` pauses so the other program has time to react or so a waiting loop does not use the whole processor; `time.time()` reads the clock to compute a deadline (`end = time.time() + timeout`).

**In the code:**

```python
# line 25
    start = time.time()

# line 28
    assert 0.4 <= time.time() - start < 1.5

# line 223
    real_sleep = time.sleep
```

*Full explanation with example and common mistakes: [[06 - Concepts/time - pausing and polling|time - pausing and polling]].*

### 5. try / except / finally

**What it is.** `try` runs code that might fail. `except` catches a failure, and `finally` is a block that runs **no matter what** - whether the code succeeded, failed or returned early. This project relies on `finally` for one important promise: *whatever you pressed, you let go*. A key, a mouse button, a clipboard, a temporary file or a browser connection is always released, even if an error happens in the middle.

**How this file uses it.** The `try ... finally` blocks below make sure something is always put back or cleaned up - a pressed key or button, a clipboard, a temporary file, a debugging session - even when an error happens in the middle.

```python
# line 119
    try:
        pc.mouse.click(10, 10, button=button)
    finally:
        mod.user32 = real

# line 156
    try:
        with pytest.raises(ValueError):
            pc.mouse.click(5, 5, button="nope")
    finally:
        mod.user32 = real
```

*Full explanation with example and common mistakes: [[06 - Concepts/try except finally|try except finally]].*

<!-- concepts:end -->

## What it tests
The functions in the mouse folder - see [[03 - Folder overviews/Folder - mouse|Folder - mouse]].

> [!example]- Full code of test_mouse.py (338 lines)
> ```python
> """Mouse: move, click, double/right/middle click, drag, scroll, hold/release - normal and error cases."""
> import time
>
> import pytest
>
> from conftest import Spy, key_is_down
>
> BAD_NUMBERS = [None, "100", "abc", [1], True, float("nan")]
>
>
> # --------------------------------------------------------------------- move
> @pytest.mark.parametrize("x,y", [(0, 0), (1, 1), (100, 100), (500, 400), (960, 540), (1919, 1079)])
> def test_move_instant(pc, x, y):
>     pc.mouse.move(x, y)
>     assert pc.mouse.get_position() == (x, y)
>
>
> def test_move_float_coordinates_are_truncated(pc):
>     pc.mouse.move(100.9, 200.2)
>     assert pc.mouse.get_position() == (100, 200)
>
>
> def test_move_smooth_reaches_target_and_takes_time(pc):
>     pc.mouse.move(50, 50)
>     start = time.time()
>     pc.mouse.move(700, 500, duration=0.5)
>     assert pc.mouse.get_position() == (700, 500)
>     assert 0.4 <= time.time() - start < 1.5
>
>
> def test_move_smooth_zero_distance(pc):
>     pc.mouse.move(300, 300)
>     pc.mouse.move(300, 300, duration=0.2)
>     assert pc.mouse.get_position() == (300, 300)
>
>
> def test_move_outside_screen_is_clamped_not_an_error(pc):
>     for x, y in ((-5000, -5000), (99999, 99999), (-1, 500)):
>         pc.mouse.move(x, y)
>         px, py = pc.mouse.get_position()
>         width, height = pc.screen.get_screen_size()["virtual"][2:]
>         assert -width <= px < width * 2 and -height <= py < height * 2
>
>
> @pytest.mark.parametrize("bad", BAD_NUMBERS)
> def test_move_rejects_non_numbers(pc, bad):
>     with pytest.raises(TypeError):
>         pc.mouse.move(bad, 10)
>     with pytest.raises(TypeError):
>         pc.mouse.move(10, bad)
>     with pytest.raises(TypeError):
>         pc.mouse.move(10, 10, duration=bad)
>
>
> def test_move_negative_duration(pc):
>     with pytest.raises(ValueError):
>         pc.mouse.move(10, 10, duration=-1)
>
>
> # --------------------------------------------------------------------- click
> def at_canvas_centre(lab, pc):
>     x, y = lab.centre(lab.canvas)
>     lab.focus(lab.canvas)
>     return x, y
>
>
> def test_left_click_at_coordinates(pc, lab):
>     x, y = at_canvas_centre(lab, pc)
>     pc.mouse.click(x, y)
>     lab.pump()
>     assert lab.names() == ["<ButtonPress-1>", "<ButtonRelease-1>"]
>     assert abs(lab.events[0][1] - 200) <= 3 and abs(lab.events[0][2] - 80) <= 3
>     assert pc.mouse.get_position() == (x, y)
>
>
> def test_click_without_coordinates_uses_current_position(pc, lab):
>     x, y = at_canvas_centre(lab, pc)
>     pc.mouse.move(x + 20, y + 10)
>     pc.mouse.click()
>     lab.pump()
>     assert lab.names() == ["<ButtonPress-1>", "<ButtonRelease-1>"]
>     assert abs(lab.events[0][1] - 220) <= 3
>
>
> def test_double_click(pc, lab):
>     x, y = at_canvas_centre(lab, pc)
>     pc.mouse.double_click(x, y)
>     lab.pump()
>     assert lab.names().count("<ButtonRelease-1>") == 2 and "<Double-Button-1>" in lab.names()
>
>
> def test_right_click(pc, lab):
>     x, y = at_canvas_centre(lab, pc)
>     pc.mouse.right_click(x, y)
>     lab.pump()
>     assert lab.names() == ["<ButtonPress-3>", "<ButtonRelease-3>"]
>
>
> def test_middle_click(pc, lab):
>     x, y = at_canvas_centre(lab, pc)
>     pc.mouse.middle_click(x, y)
>     lab.pump()
>     assert lab.names() == ["<ButtonPress-2>", "<ButtonRelease-2>"]
>
>
> @pytest.mark.parametrize("count", [1, 2, 3, 5])
> def test_click_repeat_count(pc, lab, count):
>     x, y = at_canvas_centre(lab, pc)
>     pc.mouse.click(x, y, clicks=count, interval=0.01)
>     lab.pump()
>     assert lab.names().count("<ButtonRelease-1>") == count
>
>
> @pytest.mark.parametrize("button", ["left", "right", "middle"])
> def test_click_each_button_with_spy(pc, button):
>     mod = pc._module("mouse", "click")
>     spy, real = Spy(), mod.user32
>     mod.user32 = spy
>     try:
>         pc.mouse.click(10, 10, button=button)
>     finally:
>         mod.user32 = real
>     flags = [c[1] for c in spy.calls if c[0] == "mouse_event"]
>     assert flags == [mod.DOWN[button], mod.UP[button]]
>
>
> @pytest.mark.parametrize("bad", ["", "LEFT", "Left", "centre", None, 1, "x1"])
> def test_click_bad_button(pc, bad):
>     with pytest.raises(ValueError):
>         pc.mouse.click(10, 10, button=bad)
>
>
> @pytest.mark.parametrize("bad", [0, -1, 2.5, True, "2", None])
> def test_click_bad_count(pc, bad):
>     with pytest.raises(ValueError):
>         pc.mouse.click(10, 10, clicks=bad)
>
>
> def test_click_needs_both_coordinates_or_neither(pc):
>     with pytest.raises(ValueError):
>         pc.mouse.click(x=10)
>     with pytest.raises(ValueError):
>         pc.mouse.click(y=10)
>
>
> @pytest.mark.parametrize("bad", ["10", [1], True, float("nan")])
> def test_click_bad_coordinates(pc, bad):
>     with pytest.raises(TypeError):
>         pc.mouse.click(bad, 10)
>
>
> def test_failed_click_does_not_press_anything(pc):
>     mod = pc._module("mouse", "click")
>     spy, real = Spy(), mod.user32
>     mod.user32 = spy
>     try:
>         with pytest.raises(ValueError):
>             pc.mouse.click(5, 5, button="nope")
>     finally:
>         mod.user32 = real
>     assert spy.calls == []
>
>
> # ------------------------------------------------------------- hold / release
> def test_hold_then_release(pc, lab):
>     x, y = at_canvas_centre(lab, pc)
>     pc.mouse.hold("left", x, y)
>     lab.pump(0.2)
>     assert key_is_down(0x01) and lab.names() == ["<ButtonPress-1>"]
>     pc.mouse.release("left")
>     lab.pump(0.2)
>     assert not key_is_down(0x01) and lab.names() == ["<ButtonPress-1>", "<ButtonRelease-1>"]
>
>
> def test_release_without_hold_is_harmless(pc):
>     pc.mouse.release("left")
>     pc.mouse.release("right")
>     assert not key_is_down(0x01) and not key_is_down(0x02)
>
>
> def test_hold_release_validation(pc):
>     for call in (pc.mouse.hold, pc.mouse.release):
>         with pytest.raises(ValueError):
>             call("nope")
>         with pytest.raises(ValueError):
>             call("left", 10, None)
>         with pytest.raises(TypeError):
>             call("left", "a", 5)
>
>
> # ---------------------------------------------------------------------- drag
> def test_drag_presses_moves_releases(pc, lab):
>     x, y = at_canvas_centre(lab, pc)
>     pc.mouse.drag(x - 100, y, x + 100, y + 30, duration=0.3)
>     lab.pump()
>     names = lab.names()
>     assert names[0] == "<ButtonPress-1>" and names[-1] == "<ButtonRelease-1>"
>     assert names.count("<B1-Motion>") >= 1  # Windows merges queued mouse moves, so we only see the last ones
>     assert pc.mouse.get_position() == (x + 100, y + 30)
>     last = [e for e in lab.events if e[0] == "<B1-Motion>"][-1]
>     assert abs(last[1] - 300) <= 4 and abs(last[2] - 110) <= 4
>
>
> def test_drag_zero_length_and_zero_duration(pc, lab):
>     x, y = at_canvas_centre(lab, pc)
>     pc.mouse.drag(x, y, x, y, duration=0)
>     pc.mouse.drag(x, y, x + 50, y, duration=0)
>     lab.pump()
>     assert lab.names().count("<ButtonRelease-1>") == 2
>
>
> def test_drag_with_right_button(pc, lab):
>     x, y = at_canvas_centre(lab, pc)
>     pc.mouse.drag(x, y, x + 40, y, duration=0.1, button="right")
>     lab.pump()
>     assert "<ButtonPress-3>" in lab.names() and "<ButtonRelease-3>" in lab.names()
>
>
> def test_drag_always_releases_even_when_it_fails_midway(pc, lab, monkeypatch):
>     x, y = at_canvas_centre(lab, pc)
>     mod = pc._module("mouse", "drag")
>     calls = {"n": 0}
>     real_sleep = time.sleep
>
>     def exploding_sleep(seconds):
>         calls["n"] += 1
>         if calls["n"] == 4:
>             raise RuntimeError("something went wrong in the middle of the drag")
>         real_sleep(seconds)
>
>     monkeypatch.setattr(mod.time, "sleep", exploding_sleep)
>     with pytest.raises(RuntimeError):
>         pc.mouse.drag(x - 50, y, x + 50, y, duration=0.5)
>     monkeypatch.setattr(mod.time, "sleep", real_sleep)
>     lab.pump(0.2)
>     assert not key_is_down(0x01), "left button was left pressed after a failed drag"
>
>
> @pytest.mark.parametrize("bad", BAD_NUMBERS)
> def test_drag_bad_coordinates(pc, bad):
>     with pytest.raises(TypeError):
>         pc.mouse.drag(bad, 1, 2, 3)
>     with pytest.raises(TypeError):
>         pc.mouse.drag(1, 2, 3, bad)
>
>
> def test_drag_bad_duration_and_button(pc):
>     with pytest.raises(ValueError):
>         pc.mouse.drag(1, 2, 3, 4, duration=-1)
>     with pytest.raises(ValueError):
>         pc.mouse.drag(1, 2, 3, 4, button="nope")
>     assert not key_is_down(0x01)  # a refused drag never pressed anything
>
>
> # -------------------------------------------------------------------- scroll
> def wheel_deltas(lab):
>     return [e[3] for e in lab.events if e[0] == "<MouseWheel>"]
>
>
> def test_scroll_up_and_down_notches(pc, lab):
>     x, y = at_canvas_centre(lab, pc)
>     pc.mouse.scroll(2, x=x, y=y)
>     lab.pump(0.3)
>     pc.mouse.scroll(-3, x=x, y=y)
>     lab.pump(0.3)
>     assert wheel_deltas(lab) == [240, -360]
>
>
> def test_scroll_helpers_default_three_notches(pc, lab):
>     x, y = at_canvas_centre(lab, pc)
>     for call, amount in ((pc.mouse.scroll_up, 3), (pc.mouse.scroll_down, 3),
>                          (pc.mouse.scroll_up, -2), (pc.mouse.scroll_down, -2)):  # sign of the amount is ignored
>         call(amount, x=x, y=y)
>         lab.pump(0.3)
>     assert wheel_deltas(lab) == [360, -360, 240, -240]
>     lab.events.clear()
>     pc.mouse.scroll_up(x=x, y=y)  # default amount
>     lab.pump(0.3)
>     assert wheel_deltas(lab) == [360]
>
>
> def test_scroll_fraction_and_zero(pc):
>     mod = pc._module("mouse", "scroll")
>     spy, real = Spy(), mod.user32
>     mod.user32 = spy
>     try:
>         pc.mouse.scroll(0.5)   # half a notch
>         pc.mouse.scroll(0)     # nothing at all
>     finally:
>         mod.user32 = real
>     assert spy.calls == [("mouse_event", 0x0800, 0, 0, 60, 0)]
>
>
> @pytest.mark.parametrize("call,flag,delta", [
>     ("scroll_left", 0x1000, (-3 * 120) & 0xFFFFFFFF), ("scroll_right", 0x1000, 360),
>     ("scroll_up", 0x0800, 360), ("scroll_down", 0x0800, (-3 * 120) & 0xFFFFFFFF),
> ])
> def test_scroll_direction_flags(pc, call, flag, delta):
>     mod = pc._module("mouse", "scroll")
>     spy, real = Spy(), mod.user32
>     mod.user32 = spy
>     try:
>         getattr(pc.mouse, call)()
>     finally:
>         mod.user32 = real
>     assert spy.calls == [("mouse_event", flag, 0, 0, delta, 0)]
>
>
> def test_scroll_horizontal_argument(pc):
>     mod = pc._module("mouse", "scroll")
>     spy, real = Spy(), mod.user32
>     mod.user32 = spy
>     try:
>         pc.mouse.scroll(-2, horizontal=True)
>     finally:
>         mod.user32 = real
>     assert spy.calls == [("mouse_event", 0x1000, 0, 0, (-240) & 0xFFFFFFFF, 0)]
>
>
> def test_scroll_limits_and_types(pc):
>     with pytest.raises(ValueError):
>         pc.mouse.scroll(1001)
>     with pytest.raises(ValueError):
>         pc.mouse.scroll(-5000)
>     for bad in BAD_NUMBERS:
>         with pytest.raises(TypeError):
>             pc.mouse.scroll(bad)
>     with pytest.raises(ValueError):
>         pc.mouse.scroll(1, x=5)
>     with pytest.raises(TypeError):
>         pc.mouse.scroll(1, x="a", y=5)
>
>
> def test_scroll_validation_happens_before_anything_moves(pc):
>     pc.mouse.move(321, 123)
>     with pytest.raises(ValueError):
>         pc.mouse.scroll(5000, x=10, y=10)
>     assert pc.mouse.get_position() == (321, 123)
> ```

See also: [[02 - Overview/Tests overview]] · [[02 - Overview/How to run]] · [[00 - MAIN INFO]]
