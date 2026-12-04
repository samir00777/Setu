"""Clipboard: get, set, copy selection, paste - normal and error cases."""
import threading
import time

import pytest

TEXTS = [
    "hello", "", " ", "  leading and trailing  ", "line1\nline2", "line1\r\nline2", "tab\tseparated",
    "\u0928\u092e\u0938\u094d\u0924\u0947 \u0926\u0941\u0928\u093f\u092f\u093e", "\U0001F600\U0001F44D emoji", "\u65e5\u672c\u8a9e", "caf\u00e9 \u00fc\u00f1",
    "quotes \"double\" 'single'", "C:\\path\\to\\file.txt", "<tag attr=\"x\">&amp;</tag>", "%s %d {} {0}",
    "x" * 10000, "y" * 1000000,
]


@pytest.mark.parametrize("text", TEXTS, ids=lambda t: "len%d" % len(t))
def test_set_then_get_roundtrip(pc, clipboard_guard, text):
    pc.clipboard.set_clipboard(text)
    assert pc.clipboard.get_clipboard() == text


def test_set_overwrites_the_previous_content(pc, clipboard_guard):
    pc.clipboard.set_clipboard("first")
    pc.clipboard.set_clipboard("second")
    assert pc.clipboard.get_clipboard() == "second"


def test_get_returns_text_not_something_else_after_set_empty(pc, clipboard_guard):
    pc.clipboard.set_clipboard("")
    assert pc.clipboard.get_clipboard() == ""


@pytest.mark.parametrize("bad", [None, 5, 1.5, b"bytes", ["list"], {"a": 1}, True])
def test_set_rejects_non_text(pc, bad):
    with pytest.raises(TypeError):
        pc.clipboard.set_clipboard(bad)


@pytest.mark.parametrize("bad", ["a\x00b", "\x00", "text\x00"])
def test_set_rejects_null_characters(pc, bad):
    with pytest.raises(ValueError):
        pc.clipboard.set_clipboard(bad)


def test_failed_set_keeps_the_old_clipboard(pc, clipboard_guard):
    pc.clipboard.set_clipboard("keep me")
    with pytest.raises(TypeError):
        pc.clipboard.set_clipboard(None)
    with pytest.raises(ValueError):
        pc.clipboard.set_clipboard("a\x00b")
    assert pc.clipboard.get_clipboard() == "keep me"


def test_get_when_clipboard_holds_an_image_is_empty_text(pc, clipboard_guard):
    """Put a picture (not text) on the clipboard through PowerShell, then read."""
    import subprocess
    subprocess.run(["powershell", "-NoProfile", "-Command",
                    "Add-Type -AssemblyName System.Windows.Forms,System.Drawing; "
                    "$b = New-Object System.Drawing.Bitmap 20,20; [Windows.Forms.Clipboard]::SetImage($b)"],
                   capture_output=True, timeout=30)
    assert pc.clipboard.get_clipboard() == ""


def test_busy_clipboard_is_waited_for_then_reported(pc, clipboard_guard, monkeypatch):
    """If another program holds the clipboard open the whole time, we give a clear error, not a hang."""
    mod = pc._module("clipboard", "set_clipboard")
    spy_calls = {"n": 0}

    class Busy:
        def __getattr__(self, name):
            if name == "OpenClipboard":
                return lambda *a: spy_calls.update(n=spy_calls["n"] + 1) or 0
            import ctypes
            return getattr(ctypes.windll.user32, name)

    real = mod.user32
    mod.user32 = Busy()
    mod.time.sleep, real_sleep = (lambda s: None), mod.time.sleep
    try:
        with pytest.raises(RuntimeError, match="clipboard"):
            pc.clipboard.set_clipboard("x")
    finally:
        mod.user32 = real
        mod.time.sleep = real_sleep
    assert spy_calls["n"] == 20  # it tried 20 times first


def test_concurrent_writers_never_corrupt_the_clipboard(pc, clipboard_guard):
    errors, values = [], ["alpha" * 50, "beta" * 50, "gamma" * 50]

    def writer(v):
        try:
            for _ in range(15):
                pc.clipboard.set_clipboard(v)
        except Exception as error:
            errors.append(error)

    threads = [threading.Thread(target=writer, args=(v,)) for v in values]
    [t.start() for t in threads]
    [t.join() for t in threads]
    assert not errors
    assert pc.clipboard.get_clipboard() in values


# ------------------------------------------------------------ copy_selection
def select_all_in_text(lab, content):
    lab.text.delete("1.0", "end")
    lab.text.insert("1.0", content)
    lab.focus(lab.text)
    lab.text.tag_add("sel", "1.0", "end-1c")
    lab.pump(0.2)


def test_copy_selection_returns_the_selected_text(pc, lab, clipboard_guard):
    select_all_in_text(lab, "picked text")
    assert lab.run(pc.clipboard.copy_selection) == "picked text"


@pytest.mark.parametrize("content", ["one", "two words", "\u0928\u092e\u0938\u094d\u0924\u0947", "line1\nline2", "\U0001F600"])
def test_copy_selection_variants(pc, lab, clipboard_guard, content):
    select_all_in_text(lab, content)
    assert lab.run(pc.clipboard.copy_selection).replace("\r\n", "\n") == content


def test_copy_selection_with_nothing_selected_is_empty_and_quick(pc, lab, clipboard_guard):
    lab.text.delete("1.0", "end")
    lab.text.insert("1.0", "not selected")
    lab.text.tag_remove("sel", "1.0", "end")
    lab.focus(lab.text)
    pc.clipboard.set_clipboard("old clipboard")
    start = time.time()
    assert lab.run(pc.clipboard.copy_selection, timeout=0.5) == ""
    assert time.time() - start < 4


def test_copy_selection_restore_option(pc, lab, clipboard_guard):
    select_all_in_text(lab, "selected")
    pc.clipboard.set_clipboard("my old clipboard")
    assert lab.run(pc.clipboard.copy_selection, restore=True) == "selected"
    assert pc.clipboard.get_clipboard() == "my old clipboard"
    assert lab.run(pc.clipboard.copy_selection) == "selected"  # without restore the clipboard now holds it
    assert pc.clipboard.get_clipboard() == "selected"


# --------------------------------------------------------------------- paste
@pytest.mark.parametrize("content", ["pasted", "\u0928\u092e\u0938\u094d\u0924\u0947", "two\nlines", "\U0001F600 x"])
def test_paste_puts_clipboard_text_into_the_window(pc, lab, clipboard_guard, content):
    pc.clipboard.set_clipboard(content)
    lab.focus(lab.text)
    lab.run(pc.clipboard.paste)
    lab.pump(0.3)
    assert lab.text.get("1.0", "end-1c") == content


def test_paste_with_empty_clipboard_adds_nothing(pc, lab, clipboard_guard):
    pc.clipboard.set_clipboard("")
    lab.focus(lab.text)
    lab.run(pc.clipboard.paste)
    assert lab.text.get("1.0", "end-1c") == ""


def test_paste_twice(pc, lab, clipboard_guard):
    pc.clipboard.set_clipboard("ab")
    lab.focus(lab.text)
    lab.run(pc.clipboard.paste)
    lab.run(pc.clipboard.paste)
    assert lab.text.get("1.0", "end-1c") == "abab"
