"""Mouse: move, click, double/right/middle click, drag, scroll, hold/release - normal and error cases."""
import time

import pytest

from conftest import Spy, key_is_down

BAD_NUMBERS = [None, "100", "abc", [1], True, float("nan")]


# --------------------------------------------------------------------- move
@pytest.mark.parametrize("x,y", [(0, 0), (1, 1), (100, 100), (500, 400), (960, 540), (1919, 1079)])
def test_move_instant(pc, x, y):
    pc.mouse.move(x, y)
    assert pc.mouse.get_position() == (x, y)


def test_move_float_coordinates_are_truncated(pc):
    pc.mouse.move(100.9, 200.2)
    assert pc.mouse.get_position() == (100, 200)


def test_move_smooth_reaches_target_and_takes_time(pc):
    pc.mouse.move(50, 50)
    start = time.time()
    pc.mouse.move(700, 500, duration=0.5)
    assert pc.mouse.get_position() == (700, 500)
    assert 0.4 <= time.time() - start < 1.5


def test_move_smooth_zero_distance(pc):
    pc.mouse.move(300, 300)
    pc.mouse.move(300, 300, duration=0.2)
    assert pc.mouse.get_position() == (300, 300)


def test_move_outside_screen_is_clamped_not_an_error(pc):
    for x, y in ((-5000, -5000), (99999, 99999), (-1, 500)):
        pc.mouse.move(x, y)
        px, py = pc.mouse.get_position()
        width, height = pc.screen.get_screen_size()["virtual"][2:]
        assert -width <= px < width * 2 and -height <= py < height * 2


@pytest.mark.parametrize("bad", BAD_NUMBERS)
def test_move_rejects_non_numbers(pc, bad):
    with pytest.raises(TypeError):
        pc.mouse.move(bad, 10)
    with pytest.raises(TypeError):
        pc.mouse.move(10, bad)
    with pytest.raises(TypeError):
        pc.mouse.move(10, 10, duration=bad)


def test_move_negative_duration(pc):
    with pytest.raises(ValueError):
        pc.mouse.move(10, 10, duration=-1)


# --------------------------------------------------------------------- click
def at_canvas_centre(lab, pc):
    x, y = lab.centre(lab.canvas)
    lab.focus(lab.canvas)
    return x, y


def test_left_click_at_coordinates(pc, lab):
    x, y = at_canvas_centre(lab, pc)
    pc.mouse.click(x, y)
    lab.pump()
    assert lab.names() == ["<ButtonPress-1>", "<ButtonRelease-1>"]
    assert abs(lab.events[0][1] - 200) <= 3 and abs(lab.events[0][2] - 80) <= 3
    assert pc.mouse.get_position() == (x, y)


def test_click_without_coordinates_uses_current_position(pc, lab):
    x, y = at_canvas_centre(lab, pc)
    pc.mouse.move(x + 20, y + 10)
    pc.mouse.click()
    lab.pump()
    assert lab.names() == ["<ButtonPress-1>", "<ButtonRelease-1>"]
    assert abs(lab.events[0][1] - 220) <= 3


def test_double_click(pc, lab):
    x, y = at_canvas_centre(lab, pc)
    pc.mouse.double_click(x, y)
    lab.pump()
    assert lab.names().count("<ButtonRelease-1>") == 2 and "<Double-Button-1>" in lab.names()


def test_right_click(pc, lab):
    x, y = at_canvas_centre(lab, pc)
    pc.mouse.right_click(x, y)
    lab.pump()
    assert lab.names() == ["<ButtonPress-3>", "<ButtonRelease-3>"]


def test_middle_click(pc, lab):
    x, y = at_canvas_centre(lab, pc)
    pc.mouse.middle_click(x, y)
    lab.pump()
    assert lab.names() == ["<ButtonPress-2>", "<ButtonRelease-2>"]


@pytest.mark.parametrize("count", [1, 2, 3, 5])
def test_click_repeat_count(pc, lab, count):
    x, y = at_canvas_centre(lab, pc)
    pc.mouse.click(x, y, clicks=count, interval=0.01)
    lab.pump()
    assert lab.names().count("<ButtonRelease-1>") == count


@pytest.mark.parametrize("button", ["left", "right", "middle"])
def test_click_each_button_with_spy(pc, button):
    mod = pc._module("mouse", "click")
    spy, real = Spy(), mod.user32
    mod.user32 = spy
    try:
        pc.mouse.click(10, 10, button=button)
    finally:
        mod.user32 = real
    flags = [c[1] for c in spy.calls if c[0] == "mouse_event"]
    assert flags == [mod.DOWN[button], mod.UP[button]]


@pytest.mark.parametrize("bad", ["", "LEFT", "Left", "centre", None, 1, "x1"])
def test_click_bad_button(pc, bad):
    with pytest.raises(ValueError):
        pc.mouse.click(10, 10, button=bad)


@pytest.mark.parametrize("bad", [0, -1, 2.5, True, "2", None])
def test_click_bad_count(pc, bad):
    with pytest.raises(ValueError):
        pc.mouse.click(10, 10, clicks=bad)


def test_click_needs_both_coordinates_or_neither(pc):
    with pytest.raises(ValueError):
        pc.mouse.click(x=10)
    with pytest.raises(ValueError):
        pc.mouse.click(y=10)


@pytest.mark.parametrize("bad", ["10", [1], True, float("nan")])
def test_click_bad_coordinates(pc, bad):
    with pytest.raises(TypeError):
        pc.mouse.click(bad, 10)


def test_failed_click_does_not_press_anything(pc):
    mod = pc._module("mouse", "click")
    spy, real = Spy(), mod.user32
    mod.user32 = spy
    try:
        with pytest.raises(ValueError):
            pc.mouse.click(5, 5, button="nope")
    finally:
        mod.user32 = real
    assert spy.calls == []


# ------------------------------------------------------------- hold / release
def test_hold_then_release(pc, lab):
    x, y = at_canvas_centre(lab, pc)
    pc.mouse.hold("left", x, y)
    lab.pump(0.2)
    assert key_is_down(0x01) and lab.names() == ["<ButtonPress-1>"]
    pc.mouse.release("left")
    lab.pump(0.2)
    assert not key_is_down(0x01) and lab.names() == ["<ButtonPress-1>", "<ButtonRelease-1>"]


def test_release_without_hold_is_harmless(pc):
    pc.mouse.release("left")
    pc.mouse.release("right")
    assert not key_is_down(0x01) and not key_is_down(0x02)


def test_hold_release_validation(pc):
    for call in (pc.mouse.hold, pc.mouse.release):
        with pytest.raises(ValueError):
            call("nope")
        with pytest.raises(ValueError):
            call("left", 10, None)
        with pytest.raises(TypeError):
            call("left", "a", 5)


# ---------------------------------------------------------------------- drag
def test_drag_presses_moves_releases(pc, lab):
    x, y = at_canvas_centre(lab, pc)
    pc.mouse.drag(x - 100, y, x + 100, y + 30, duration=0.3)
    lab.pump()
    names = lab.names()
    assert names[0] == "<ButtonPress-1>" and names[-1] == "<ButtonRelease-1>"
    assert names.count("<B1-Motion>") >= 1  # Windows merges queued mouse moves, so we only see the last ones
    assert pc.mouse.get_position() == (x + 100, y + 30)
    last = [e for e in lab.events if e[0] == "<B1-Motion>"][-1]
    assert abs(last[1] - 300) <= 4 and abs(last[2] - 110) <= 4


def test_drag_zero_length_and_zero_duration(pc, lab):
    x, y = at_canvas_centre(lab, pc)
    pc.mouse.drag(x, y, x, y, duration=0)
    pc.mouse.drag(x, y, x + 50, y, duration=0)
    lab.pump()
    assert lab.names().count("<ButtonRelease-1>") == 2


def test_drag_with_right_button(pc, lab):
    x, y = at_canvas_centre(lab, pc)
    pc.mouse.drag(x, y, x + 40, y, duration=0.1, button="right")
    lab.pump()
    assert "<ButtonPress-3>" in lab.names() and "<ButtonRelease-3>" in lab.names()


def test_drag_always_releases_even_when_it_fails_midway(pc, lab, monkeypatch):
    x, y = at_canvas_centre(lab, pc)
    mod = pc._module("mouse", "drag")
    calls = {"n": 0}
    real_sleep = time.sleep

    def exploding_sleep(seconds):
        calls["n"] += 1
        if calls["n"] == 4:
            raise RuntimeError("something went wrong in the middle of the drag")
        real_sleep(seconds)

    monkeypatch.setattr(mod.time, "sleep", exploding_sleep)
    with pytest.raises(RuntimeError):
        pc.mouse.drag(x - 50, y, x + 50, y, duration=0.5)
    monkeypatch.setattr(mod.time, "sleep", real_sleep)
    lab.pump(0.2)
    assert not key_is_down(0x01), "left button was left pressed after a failed drag"


@pytest.mark.parametrize("bad", BAD_NUMBERS)
def test_drag_bad_coordinates(pc, bad):
    with pytest.raises(TypeError):
        pc.mouse.drag(bad, 1, 2, 3)
    with pytest.raises(TypeError):
        pc.mouse.drag(1, 2, 3, bad)


def test_drag_bad_duration_and_button(pc):
    with pytest.raises(ValueError):
        pc.mouse.drag(1, 2, 3, 4, duration=-1)
    with pytest.raises(ValueError):
        pc.mouse.drag(1, 2, 3, 4, button="nope")
    assert not key_is_down(0x01)  # a refused drag never pressed anything


# -------------------------------------------------------------------- scroll
def wheel_deltas(lab):
    return [e[3] for e in lab.events if e[0] == "<MouseWheel>"]


def test_scroll_up_and_down_notches(pc, lab):
    x, y = at_canvas_centre(lab, pc)
    pc.mouse.scroll(2, x=x, y=y)
    lab.pump(0.3)
    pc.mouse.scroll(-3, x=x, y=y)
    lab.pump(0.3)
    assert wheel_deltas(lab) == [240, -360]


def test_scroll_helpers_default_three_notches(pc, lab):
    x, y = at_canvas_centre(lab, pc)
    for call, amount in ((pc.mouse.scroll_up, 3), (pc.mouse.scroll_down, 3),
                         (pc.mouse.scroll_up, -2), (pc.mouse.scroll_down, -2)):  # sign of the amount is ignored
        call(amount, x=x, y=y)
        lab.pump(0.3)
    assert wheel_deltas(lab) == [360, -360, 240, -240]
    lab.events.clear()
    pc.mouse.scroll_up(x=x, y=y)  # default amount
    lab.pump(0.3)
    assert wheel_deltas(lab) == [360]


def test_scroll_fraction_and_zero(pc):
    mod = pc._module("mouse", "scroll")
    spy, real = Spy(), mod.user32
    mod.user32 = spy
    try:
        pc.mouse.scroll(0.5)   # half a notch
        pc.mouse.scroll(0)     # nothing at all
    finally:
        mod.user32 = real
    assert spy.calls == [("mouse_event", 0x0800, 0, 0, 60, 0)]


@pytest.mark.parametrize("call,flag,delta", [
    ("scroll_left", 0x1000, (-3 * 120) & 0xFFFFFFFF), ("scroll_right", 0x1000, 360),
    ("scroll_up", 0x0800, 360), ("scroll_down", 0x0800, (-3 * 120) & 0xFFFFFFFF),
])
def test_scroll_direction_flags(pc, call, flag, delta):
    mod = pc._module("mouse", "scroll")
    spy, real = Spy(), mod.user32
    mod.user32 = spy
    try:
        getattr(pc.mouse, call)()
    finally:
        mod.user32 = real
    assert spy.calls == [("mouse_event", flag, 0, 0, delta, 0)]


def test_scroll_horizontal_argument(pc):
    mod = pc._module("mouse", "scroll")
    spy, real = Spy(), mod.user32
    mod.user32 = spy
    try:
        pc.mouse.scroll(-2, horizontal=True)
    finally:
        mod.user32 = real
    assert spy.calls == [("mouse_event", 0x1000, 0, 0, (-240) & 0xFFFFFFFF, 0)]


def test_scroll_limits_and_types(pc):
    with pytest.raises(ValueError):
        pc.mouse.scroll(1001)
    with pytest.raises(ValueError):
        pc.mouse.scroll(-5000)
    for bad in BAD_NUMBERS:
        with pytest.raises(TypeError):
            pc.mouse.scroll(bad)
    with pytest.raises(ValueError):
        pc.mouse.scroll(1, x=5)
    with pytest.raises(TypeError):
        pc.mouse.scroll(1, x="a", y=5)


def test_scroll_validation_happens_before_anything_moves(pc):
    pc.mouse.move(321, 123)
    with pytest.raises(ValueError):
        pc.mouse.scroll(5000, x=10, y=10)
    assert pc.mouse.get_position() == (321, 123)
