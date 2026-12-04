"""Keyboard: type_text, paste_text, press, hotkey, hold/release, media keys - normal and error cases."""
import time

import pytest

from conftest import Spy, key_is_down


def typed(lab):
    return lab.text.get("1.0", "end-1c")


def run_in_lab(lab, function, *args, **kwargs):
    """Run a keyboard action in a worker thread while the test window keeps processing input
    (like a real program would), then return the action's result."""
    import threading
    box = {}

    def work():
        try:
            box["result"] = function(*args, **kwargs)
        except BaseException as error:  # reported to the test below
            box["error"] = error

    thread = threading.Thread(target=work)
    thread.start()
    while thread.is_alive():
        lab.root.update()
        time.sleep(0.005)
    lab.pump(0.3)
    if "error" in box:
        raise box["error"]
    return box.get("result")


# ------------------------------------------------------------------ type_text
@pytest.mark.parametrize("text", [
    "hello", "Hello, World! 123", "ABC xyz", "a b  c   d", "0123456789",
    "!@#$%^&*()_+-=[]{};:'\",.<>/?\\|`~", "UPPER lower MiXeD", "x" * 300,
])
def test_type_ascii(pc, lab, text):
    run_in_lab(lab, pc.keyboard.type_text, text, delay=0.003)
    assert typed(lab) == text


@pytest.mark.parametrize("text", ["नमस्ते", "😀", "é ü ñ", "abc नमस्ते def", "日本語", "👍 ok 👍"])
def test_type_unicode_via_paste_fallback(pc, lab, clipboard_guard, text):
    run_in_lab(lab, pc.keyboard.type_text, text, delay=0.003)
    assert typed(lab) == text


def test_type_empty_string_does_nothing(pc, lab):
    run_in_lab(lab, pc.keyboard.type_text, "")
    assert typed(lab) == ""


def test_type_newline_and_tab(pc, lab):
    run_in_lab(lab, pc.keyboard.type_text, "a\nb\tc", delay=0.003)
    assert typed(lab) == "a\nb\tc"


@pytest.mark.parametrize("raw", ["a\r\nb", "a\rb", "a\nb"])
def test_all_line_endings_become_one_newline(pc, lab, raw):
    run_in_lab(lab, pc.keyboard.type_text, raw, delay=0.003)
    assert typed(lab) == "a\nb"


@pytest.mark.parametrize("bad", [None, 5, 1.5, b"abc", ["a"], True])
def test_type_rejects_non_text(pc, bad):
    with pytest.raises(TypeError):
        pc.keyboard.type_text(bad)


def test_type_into_a_different_target_keeps_state_clean(pc, lab):
    run_in_lab(lab, pc.keyboard.type_text, "Hello", delay=0.003)
    assert not key_is_down(0x10)  # shift released after the capital H


# ------------------------------------------------------------------ paste_text
@pytest.mark.parametrize("text", ["hello", "नमस्ते", "😀 emoji", "line1\nline2", "tab\there", " leading and trailing ", "x" * 10000])
def test_paste_text(pc, lab, clipboard_guard, text):
    run_in_lab(lab, pc.keyboard.paste_text, text)
    assert typed(lab) == text


def test_paste_empty_string(pc, lab, clipboard_guard):
    run_in_lab(lab, pc.keyboard.paste_text, "")
    assert typed(lab) == ""


@pytest.mark.parametrize("bad", [None, 5, b"x", ["a"]])
def test_paste_rejects_non_text(pc, bad):
    with pytest.raises(TypeError):
        pc.keyboard.paste_text(bad)


def test_paste_rejects_null_character(pc):
    with pytest.raises(ValueError):
        pc.keyboard.paste_text("abc\x00def")


# ------------------------------------------------------------------ press
def test_press_letters_and_digits(pc, lab):
    for k in ("a", "b", "7", "z"):
        run_in_lab(lab, pc.keyboard.press, k)
    assert typed(lab) == "ab7z"


def test_press_repeat(pc, lab):
    run_in_lab(lab, pc.keyboard.press, "x", times=4)
    assert typed(lab) == "xxxx"


def test_press_zero_times_does_nothing(pc, lab):
    run_in_lab(lab, pc.keyboard.press, "x", times=0)
    assert typed(lab) == ""


@pytest.mark.parametrize("key", ["enter", "ENTER", "Enter"])
def test_press_key_names_ignore_case(pc, lab, key):
    run_in_lab(lab, pc.keyboard.press, "a")
    run_in_lab(lab, pc.keyboard.press, key)
    run_in_lab(lab, pc.keyboard.press, "b")
    assert typed(lab) == "a\nb"


def test_press_space_backspace_arrows_home_end_delete_tab(pc, lab):
    k = pc.keyboard.press
    run_in_lab(lab, k, "a"); run_in_lab(lab, k, "space"); run_in_lab(lab, k, "b"); run_in_lab(lab, k, "c")
    assert typed(lab) == "a bc"
    run_in_lab(lab, k, "backspace")
    assert typed(lab) == "a b"
    run_in_lab(lab, k, "left", times=3)   # cursor before 'a'
    run_in_lab(lab, k, "delete")          # removes 'a'
    assert typed(lab) == " b"
    run_in_lab(lab, k, "end"); run_in_lab(lab, k, "x")
    run_in_lab(lab, k, "home"); run_in_lab(lab, k, "y")
    assert typed(lab) == "y bx"
    run_in_lab(lab, k, "tab")
    assert typed(lab) == "y\t bx"


@pytest.mark.parametrize("name", ["f1", "f5", "f12", "esc", "capslock", "numlock", "printscreen", "win", "menu",
                                  "pageup", "pagedown", "insert", "up", "down", "right", "shift", "ctrl", "alt"])
def test_every_documented_key_name_is_known(pc, name):
    mod = pc._module("keyboard", "press_key")
    assert isinstance(mod.key_code(name), int) and 0 < mod.key_code(name) < 256


@pytest.mark.parametrize("bad", ["", "ab", "notakey", "ctrl+c", "f13", "  "])
def test_press_unknown_key(pc, bad):
    with pytest.raises(ValueError):
        pc.keyboard.press(bad)


@pytest.mark.parametrize("bad", [None, 5, ["a"], b"a", True])
def test_press_key_must_be_text(pc, bad):
    with pytest.raises(TypeError):
        pc.keyboard.press(bad)


@pytest.mark.parametrize("bad", [-1, 1.5, "2", None, True])
def test_press_bad_times(pc, bad):
    with pytest.raises(ValueError):
        pc.keyboard.press("a", times=bad)


@pytest.mark.parametrize("ch", ["न", "😀", "日"])
def test_press_character_without_a_key_is_refused_not_mapped_to_a_wrong_key(pc, ch):
    """Before the fix this silently pressed virtual key 0xFF."""
    with pytest.raises(ValueError):
        pc.keyboard.press(ch)


def test_bad_press_presses_nothing(pc):
    mod = pc._module("keyboard", "press_key")
    spy, real = Spy(), mod.user32
    mod.user32 = spy
    try:
        with pytest.raises(ValueError):
            pc.keyboard.press("notakey")
    finally:
        mod.user32 = real
    assert spy.calls == []


# ------------------------------------------------------------------ hotkey
def test_hotkey_select_all_then_type_replaces(pc, lab):
    run_in_lab(lab, pc.keyboard.type_text, "old text", delay=0.003)
    run_in_lab(lab, pc.keyboard.hotkey, "ctrl", "a")
    run_in_lab(lab, pc.keyboard.type_text, "new", delay=0.003)
    assert typed(lab) == "new"
    assert not key_is_down(0x11)


def test_hotkey_copy_and_paste(pc, lab, clipboard_guard):
    run_in_lab(lab, pc.keyboard.type_text, "copy me", delay=0.003)
    run_in_lab(lab, pc.keyboard.hotkey, "ctrl", "a")
    run_in_lab(lab, pc.keyboard.hotkey, "ctrl", "c")
    run_in_lab(lab, pc.keyboard.press, "end")
    run_in_lab(lab, pc.keyboard.hotkey, "ctrl", "v")
    assert pc.clipboard.get_clipboard().strip() == "copy me"  # a Tk selection can carry a trailing newline
    assert "copy me" in typed(lab)  # (Tk replaces the still-selected text when pasting)


def test_hotkey_single_key_and_three_keys(pc):
    mod = pc._module("keyboard", "hotkey")
    spy, real = Spy(), mod.user32
    mod.user32 = spy
    try:
        pc.keyboard.hotkey("ctrl", "shift", "esc")
    finally:
        mod.user32 = real
    keys = [(c[1], bool(c[3] & 2)) for c in spy.calls]
    assert keys == [(0x11, False), (0x10, False), (0x1B, False), (0x1B, True), (0x10, True), (0x11, True)]


def test_hotkey_with_no_keys(pc):
    with pytest.raises(ValueError):
        pc.keyboard.hotkey()


def test_hotkey_with_unknown_key_presses_nothing_at_all(pc):
    mod = pc._module("keyboard", "hotkey")
    spy, real = Spy(), mod.user32
    mod.user32 = spy
    try:
        with pytest.raises(ValueError):
            pc.keyboard.hotkey("ctrl", "notakey")
    finally:
        mod.user32 = real
    assert spy.calls == []  # ctrl was NOT left pressed


def test_hotkey_releases_everything_if_it_fails_midway(pc):
    mod = pc._module("keyboard", "hotkey")
    spy, real = Spy(), mod.user32
    mod.user32 = spy
    boom = {"n": 0}
    real_event = mod.key_event

    def failing_event(vk, up=False):
        boom["n"] += 1
        if boom["n"] == 2:
            raise RuntimeError("keyboard went away")
        real_event(vk, up)

    mod.key_event = failing_event
    try:
        with pytest.raises(RuntimeError):
            pc.keyboard.hotkey("ctrl", "a")
    finally:
        mod.key_event = real_event
        mod.user32 = real
    releases = [c for c in spy.calls if c[3] & 2]
    assert len(releases) >= 1  # the key that WAS pressed is let go again


@pytest.mark.parametrize("bad", [None, 5, ["a"]])
def test_hotkey_keys_must_be_text(pc, bad):
    with pytest.raises(TypeError):
        pc.keyboard.hotkey("ctrl", bad)


# ------------------------------------------------------------ hold / release
def test_hold_shift_gives_capitals_then_release(pc, lab):
    pc.keyboard.hold_key("shift")
    assert key_is_down(0x10)
    run_in_lab(lab, pc.keyboard.press, "a")
    pc.keyboard.release_key("shift")
    assert not key_is_down(0x10)
    run_in_lab(lab, pc.keyboard.press, "a")
    assert typed(lab) == "Aa"


def test_release_a_key_that_is_not_held_is_harmless(pc, lab):
    pc.keyboard.release_key("shift")
    pc.keyboard.release_key("a")
    run_in_lab(lab, pc.keyboard.press, "q")
    assert typed(lab) == "q"


@pytest.mark.parametrize("fn", ["hold_key", "release_key"])
def test_hold_release_bad_keys(pc, fn):
    f = getattr(pc.keyboard, fn)
    for bad in ("", "nope", "ab"):
        with pytest.raises(ValueError):
            f(bad)
    for bad in (None, 3):
        with pytest.raises(TypeError):
            f(bad)


def test_hold_extended_key_uses_extended_flag(pc):
    mod = pc._module("keyboard", "hold_key")
    spy, real = Spy(), mod.user32
    mod.user32 = spy
    try:
        pc.keyboard.hold_key("left")
    finally:
        mod.user32 = real
    assert spy.calls == [("keybd_event", 0x25, 0, 0x0001, 0)]


# ----------------------------------------------------------------- media keys
@pytest.mark.parametrize("name,vk", [
    ("volume_up", 0xAF), ("volume_down", 0xAE), ("volume_mute", 0xAD), ("play_pause", 0xB3),
    ("next_track", 0xB0), ("prev_track", 0xB1), ("media_stop", 0xB2),
])
def test_media_keys_send_the_right_key(pc, name, vk):
    mod = pc._module("keyboard", "media_keys")
    spy, real = Spy(), mod.user32
    mod.user32 = spy
    try:
        getattr(pc.keyboard, name)()
    finally:
        mod.user32 = real
    assert [(c[1], c[3]) for c in spy.calls] == [(vk, 0), (vk, 2)]


def test_media_key_repeat_counts(pc):
    mod = pc._module("keyboard", "media_keys")
    spy, real = Spy(), mod.user32
    mod.user32 = spy
    try:
        pc.keyboard.volume_up(3)
        pc.keyboard.volume_down(0)
    finally:
        mod.user32 = real
    assert len(spy.calls) == 6  # 3 presses = 6 events; 0 presses = none


# ------------------------------------------------------ extra type_text cases
@pytest.mark.parametrize("bad", ["a\x00b", "a\x1bb", "\x07", "a\x7fb"[:1] + "\x01"])
def test_type_rejects_control_characters_before_typing_anything(pc, bad):
    mod = pc._module("keyboard", "type_text")
    spy, real = Spy(), mod.user32
    mod.user32 = spy
    try:
        with pytest.raises(ValueError):
            pc.keyboard.type_text(bad)
    finally:
        mod.user32 = real
    assert spy.calls == []


def test_type_rejects_broken_surrogates(pc):
    with pytest.raises(ValueError):
        pc.keyboard.type_text("ok \ud83d broken")


def test_runs_of_unicode_are_pasted_together_not_one_by_one(pc):
    """'नमस्ते' must use ONE paste, not six (six pastes race against the clipboard)."""
    mod = pc._module("keyboard", "type_text")
    pastes = []
    real_paste = mod.paste_char
    mod.paste_char = lambda chars: pastes.append(chars)
    spy, real = Spy(), mod.user32
    mod.user32 = spy
    try:
        pc.keyboard.type_text("ab नमस्ते cd 日本語", delay=0)
    finally:
        mod.paste_char = real_paste
        mod.user32 = real
    assert pastes == ["नमस्ते", "日本語"]
