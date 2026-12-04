---
title: "test_clipboard.py"
aliases:
  - "test_clipboard.py"
  - "test_clipboard"
type: "test-file"
path: "tests/test_clipboard.py"
source: "C:\\Users\\samir\\OneDrive\\Desktop\\BBT\\Voice-Controlled PC Assistant\\tests\\test_clipboard.py"
lines: 166
tests: 47
covers: "clipboard"
concepts:
  - "[[06 - Concepts/subprocess]]"
  - "[[06 - Concepts/Windows PowerShell]]"
  - "[[06 - Concepts/Windows clipboard]]"
  - "[[06 - Concepts/threading]]"
  - "[[06 - Concepts/pytest]]"
  - "[[06 - Concepts/Fakes spies monkeypatch]]"
  - "[[06 - Concepts/time - pausing and polling]]"
  - "[[06 - Concepts/try except finally]]"
tags:
  - "voice-pc-assistant"
  - "tests"
  - "folder/clipboard"
---
# test_clipboard.py

> Round trips of many texts (Hindi, emoji, one million characters), non-text clipboard content, a busy clipboard, concurrent writers, copy_selection and paste in a real window.

**47 tests.** Run just this file with `python -B -m pytest tests/test_clipboard.py`.

## What it covers
Round trips of many texts (Hindi, emoji, one million characters), non-text clipboard content, a busy clipboard, concurrent writers, copy_selection and paste in a real window.

## Test functions
A function with several cases (written as `parametrize`) runs once per case, so the number of cases can be larger than the number of functions.

| Test | Cases | Note |
|---|---|---|
| `test_set_then_get_roundtrip` | 17 |  |
| `test_set_overwrites_the_previous_content` | 1 |  |
| `test_get_returns_text_not_something_else_after_set_empty` | 1 |  |
| `test_set_rejects_non_text` | 7 |  |
| `test_set_rejects_null_characters` | 3 |  |
| `test_failed_set_keeps_the_old_clipboard` | 1 |  |
| `test_get_when_clipboard_holds_an_image_is_empty_text` | 1 | Put a picture (not text) on the clipboard through PowerShell, then read. |
| `test_busy_clipboard_is_waited_for_then_reported` | 1 | If another program holds the clipboard open the whole time, we give a clear error, not a hang. |
| `test_concurrent_writers_never_corrupt_the_clipboard` | 1 |  |
| `test_copy_selection_returns_the_selected_text` | 1 |  |
| `test_copy_selection_variants` | 5 |  |
| `test_copy_selection_with_nothing_selected_is_empty_and_quick` | 1 |  |
| `test_copy_selection_restore_option` | 1 |  |
| `test_paste_puts_clipboard_text_into_the_window` | 4 |  |
| `test_paste_with_empty_clipboard_adds_nothing` | 1 |  |
| `test_paste_twice` | 1 |  |

<!-- concepts:start -->
## Concepts explained

> [!info] What this section is
> It explains, in plain language, every tool, library and Windows idea this file relies on. For each one you get **what it is**, then **exactly how this file uses it**, with the real lines of code. Longer versions with examples and common mistakes are in the concept notes (folder `06 - Concepts`).

**In this file:** [[06 - Concepts/subprocess|subprocess]] · [[06 - Concepts/Windows PowerShell|Windows PowerShell]] · [[06 - Concepts/Windows clipboard|The Windows clipboard]] · [[06 - Concepts/threading|threading]] · [[06 - Concepts/pytest|pytest (the test framework)]] · [[06 - Concepts/Fakes spies monkeypatch|Fakes, spies and monkeypatching]] · [[06 - Concepts/time - pausing and polling|time: pausing and polling]] · [[06 - Concepts/try except finally|try / except / finally]]

### 1. subprocess

**What it is.** `subprocess` is the Python module for starting another program from your own program. Python launches the other program as a separate *process*, can wait for it to finish, and can collect what it printed (its *standard output*), what it complained about (its *standard error*) and a number saying how it ended (its *exit code*). It is how a Python file can use tools that Python itself does not have, such as Windows PowerShell or `shutdown.exe`.

**How this file uses it.** One test puts a *picture* (not text) on the clipboard by running a short PowerShell command with `subprocess.run`, then checks that `get_clipboard()` returns `''` for it.

**The call on line 56, explained** (`subprocess.run`):

| Part of the command | Meaning |
|---|---|
| `powershell` | the program to start: Windows PowerShell. |
| `-NoProfile` | do not load the user's PowerShell start-up script (faster, same on every PC). |
| `-Command` | the next argument is a PowerShell command to run. |
| `capture_output=True` | collect what the program prints (stdout) and its errors (stderr) in memory so Python can read them. |
| `timeout=30` | stop waiting after this many seconds and raise `subprocess.TimeoutExpired`. |

*Full explanation with example and common mistakes: [[06 - Concepts/subprocess|subprocess]].*

### 2. Windows PowerShell

**What it is.** Windows PowerShell is the command-line program (`powershell.exe`) that ships with Windows. Python cannot reach some Windows features directly - the list of Start menu apps, screen brightness, Wi-Fi and Bluetooth switches, the built-in text reader (OCR) - but PowerShell can, because it can call the Windows Management and Windows Runtime interfaces. So these files start PowerShell with `subprocess`, give it a small command or script, and read back the text it prints.

**How this file uses it.** A short PowerShell command creates a bitmap and puts it on the clipboard (`[Windows.Forms.Clipboard]::SetImage(...)`), to test the case *the clipboard holds a picture, not text*.

**In the code:**

```python
# line 56
    subprocess.run(["powershell", "-NoProfile", "-Command",
                    "Add-Type -AssemblyName System.Windows.Forms,System.Drawing; "
                    "$b = New-Object System.Drawing.Bitmap 20,20; [Windows.Forms.Clipboard]::SetImage($b)"],
                   capture_output=True, timeout=30)
```

*Full explanation with example and common mistakes: [[06 - Concepts/Windows PowerShell|Windows PowerShell]].*

### 3. The Windows clipboard

**What it is.** The clipboard is a place Windows keeps for copy and paste. Text is stored in the format **CF_UNICODETEXT** (number 13), which holds any language and emoji. To put text on it, a program must (1) open the clipboard, (2) empty it, (3) hand Windows a block of memory containing the text, (4) close it. To read, it opens the clipboard, locks the memory block Windows returns, reads the text and closes it again.

**How this file uses it.** Tests round trips of many texts (including a one-million-character text), a clipboard that holds a picture, a clipboard that stays busy (the Windows call is replaced by a fake that always fails), and several threads writing at once. The `clipboard_guard` fixture saves and restores your clipboard around each test.

**In the code:**

```python
# line 70
            if name == "OpenClipboard":
```

*Full explanation with example and common mistakes: [[06 - Concepts/Windows clipboard|Windows clipboard]].*

### 4. threading

**What it is.** A *thread* is a second line of execution inside the same program. `threading` lets one part of the program wait or listen while the rest keeps working. This project uses it in two places: the **kill switch** listens for a global hotkey in the background, and the **action log** uses a **lock** so that several threads writing at once do not mix their lines.

**How this file uses it.** Starts 3 threads that write to the clipboard 15 times each, to prove the clipboard is never corrupted; also uses the `lab.run` helper to copy a selection while the window stays alive.

**In the code:**

```python
# line 97
    threads = [threading.Thread(target=writer, args=(v,)) for v in values]
```

*Full explanation with example and common mistakes: [[06 - Concepts/threading|threading]].*

### 5. pytest (the test framework)

**What it is.** pytest finds every function whose name starts with `test_` and runs it; a test passes if it finishes without a failed `assert` or an unexpected error. Around that simple idea it offers **fixtures** (prepared things a test can ask for by name), **parametrize** (run one test with many inputs), **monkeypatch** (temporarily replace something), `tmp_path` (a fresh temporary folder) and **marks** (labels such as `real`).

**How this file uses it.** 47 tests: `clipboard_guard` saves and restores your clipboard around each test; `parametrize` for the many texts; the `lab` window is used for copy and paste.

**In the code:**

```python
# line 15
@pytest.mark.parametrize("text", TEXTS, ids=lambda t: "len%d" % len(t))

# line 32
@pytest.mark.parametrize("bad", [None, 5, 1.5, b"bytes", ["list"], {"a": 1}, True])

# line 34
    with pytest.raises(TypeError):

# line 38
@pytest.mark.parametrize("bad", ["a\x00b", "\x00", "text\x00"])
```

*Full explanation with example and common mistakes: [[06 - Concepts/pytest|pytest]].*

### 6. Fakes, spies and monkeypatching

**What it is.** Some actions are too dangerous or disturbing to run for real in a test (lock the PC, shut down, switch Wi-Fi off, press keys in someone else's window). A *test double* is a stand-in that records what *would* have happened. A **spy** (`Spy` in `conftest.py`) replaces the Windows API object and records each `keybd_event` or `mouse_event` call instead of sending it. A **fake** (`FakeEndpoint`, `FakeUser32`) imitates a small part of something. **Monkeypatching** (`monkeypatch.setattr`) temporarily replaces a function or object for one test.

**How this file uses it.** A fake `user32` whose `OpenClipboard` always fails proves that a busy clipboard is retried 20 times and then reported as `RuntimeError`.

*Full explanation with example and common mistakes: [[06 - Concepts/Fakes spies monkeypatch|Fakes spies monkeypatch]].*

### 7. time: pausing and polling

**What it is.** `time.sleep(seconds)` pauses the program, and `time.time()` reads the clock. Together they make two patterns used all over this project: a **short pause** so another program has time to react (for example 0.05 s after moving the cursor), and **polling** - checking something again and again until it is true or a deadline passes (for example waiting for a window to open).

**How this file uses it.** This file uses `time.sleep(...)` pauses so the other program has time to react or so a waiting loop does not use the whole processor; `time.time()` reads the clock to compute a deadline (`end = time.time() + timeout`).

**In the code:**

```python
# line 77
    mod.time.sleep, real_sleep = (lambda s: None), mod.time.sleep

# line 83
        mod.time.sleep = real_sleep

# line 130
    start = time.time()

# line 132
    assert time.time() - start < 4
```

*Full explanation with example and common mistakes: [[06 - Concepts/time - pausing and polling|time - pausing and polling]].*

### 8. try / except / finally

**What it is.** `try` runs code that might fail. `except` catches a failure, and `finally` is a block that runs **no matter what** - whether the code succeeded, failed or returned early. This project relies on `finally` for one important promise: *whatever you pressed, you let go*. A key, a mouse button, a clipboard, a temporary file or a browser connection is always released, even if an error happens in the middle.

**How this file uses it.** The `try ... finally` blocks below make sure something is always put back or cleaned up - a pressed key or button, a clipboard, a temporary file, a debugging session - even when an error happens in the middle.

```python
# line 78
    try:
        with pytest.raises(RuntimeError, match="clipboard"):
            pc.clipboard.set_clipboard("x")
    finally:
        mod.user32 = real
        mod.time.sleep = real_sleep
```

*Full explanation with example and common mistakes: [[06 - Concepts/try except finally|try except finally]].*

<!-- concepts:end -->

## What it tests
The functions in the clipboard folder - see [[03 - Folder overviews/Folder - clipboard|Folder - clipboard]].

> [!example]- Full code of test_clipboard.py (166 lines)
> ```python
> """Clipboard: get, set, copy selection, paste - normal and error cases."""
> import threading
> import time
>
> import pytest
>
> TEXTS = [
>     "hello", "", " ", "  leading and trailing  ", "line1\nline2", "line1\r\nline2", "tab\tseparated",
>     "\u0928\u092e\u0938\u094d\u0924\u0947 \u0926\u0941\u0928\u093f\u092f\u093e", "\U0001F600\U0001F44D emoji", "\u65e5\u672c\u8a9e", "caf\u00e9 \u00fc\u00f1",
>     "quotes \"double\" 'single'", "C:\\path\\to\\file.txt", "<tag attr=\"x\">&amp;</tag>", "%s %d {} {0}",
>     "x" * 10000, "y" * 1000000,
> ]
>
>
> @pytest.mark.parametrize("text", TEXTS, ids=lambda t: "len%d" % len(t))
> def test_set_then_get_roundtrip(pc, clipboard_guard, text):
>     pc.clipboard.set_clipboard(text)
>     assert pc.clipboard.get_clipboard() == text
>
>
> def test_set_overwrites_the_previous_content(pc, clipboard_guard):
>     pc.clipboard.set_clipboard("first")
>     pc.clipboard.set_clipboard("second")
>     assert pc.clipboard.get_clipboard() == "second"
>
>
> def test_get_returns_text_not_something_else_after_set_empty(pc, clipboard_guard):
>     pc.clipboard.set_clipboard("")
>     assert pc.clipboard.get_clipboard() == ""
>
>
> @pytest.mark.parametrize("bad", [None, 5, 1.5, b"bytes", ["list"], {"a": 1}, True])
> def test_set_rejects_non_text(pc, bad):
>     with pytest.raises(TypeError):
>         pc.clipboard.set_clipboard(bad)
>
>
> @pytest.mark.parametrize("bad", ["a\x00b", "\x00", "text\x00"])
> def test_set_rejects_null_characters(pc, bad):
>     with pytest.raises(ValueError):
>         pc.clipboard.set_clipboard(bad)
>
>
> def test_failed_set_keeps_the_old_clipboard(pc, clipboard_guard):
>     pc.clipboard.set_clipboard("keep me")
>     with pytest.raises(TypeError):
>         pc.clipboard.set_clipboard(None)
>     with pytest.raises(ValueError):
>         pc.clipboard.set_clipboard("a\x00b")
>     assert pc.clipboard.get_clipboard() == "keep me"
>
>
> def test_get_when_clipboard_holds_an_image_is_empty_text(pc, clipboard_guard):
>     """Put a picture (not text) on the clipboard through PowerShell, then read."""
>     import subprocess
>     subprocess.run(["powershell", "-NoProfile", "-Command",
>                     "Add-Type -AssemblyName System.Windows.Forms,System.Drawing; "
>                     "$b = New-Object System.Drawing.Bitmap 20,20; [Windows.Forms.Clipboard]::SetImage($b)"],
>                    capture_output=True, timeout=30)
>     assert pc.clipboard.get_clipboard() == ""
>
>
> def test_busy_clipboard_is_waited_for_then_reported(pc, clipboard_guard, monkeypatch):
>     """If another program holds the clipboard open the whole time, we give a clear error, not a hang."""
>     mod = pc._module("clipboard", "set_clipboard")
>     spy_calls = {"n": 0}
>
>     class Busy:
>         def __getattr__(self, name):
>             if name == "OpenClipboard":
>                 return lambda *a: spy_calls.update(n=spy_calls["n"] + 1) or 0
>             import ctypes
>             return getattr(ctypes.windll.user32, name)
>
>     real = mod.user32
>     mod.user32 = Busy()
>     mod.time.sleep, real_sleep = (lambda s: None), mod.time.sleep
>     try:
>         with pytest.raises(RuntimeError, match="clipboard"):
>             pc.clipboard.set_clipboard("x")
>     finally:
>         mod.user32 = real
>         mod.time.sleep = real_sleep
>     assert spy_calls["n"] == 20  # it tried 20 times first
>
>
> def test_concurrent_writers_never_corrupt_the_clipboard(pc, clipboard_guard):
>     errors, values = [], ["alpha" * 50, "beta" * 50, "gamma" * 50]
>
>     def writer(v):
>         try:
>             for _ in range(15):
>                 pc.clipboard.set_clipboard(v)
>         except Exception as error:
>             errors.append(error)
>
>     threads = [threading.Thread(target=writer, args=(v,)) for v in values]
>     [t.start() for t in threads]
>     [t.join() for t in threads]
>     assert not errors
>     assert pc.clipboard.get_clipboard() in values
>
>
> # ------------------------------------------------------------ copy_selection
> def select_all_in_text(lab, content):
>     lab.text.delete("1.0", "end")
>     lab.text.insert("1.0", content)
>     lab.focus(lab.text)
>     lab.text.tag_add("sel", "1.0", "end-1c")
>     lab.pump(0.2)
>
>
> def test_copy_selection_returns_the_selected_text(pc, lab, clipboard_guard):
>     select_all_in_text(lab, "picked text")
>     assert lab.run(pc.clipboard.copy_selection) == "picked text"
>
>
> @pytest.mark.parametrize("content", ["one", "two words", "\u0928\u092e\u0938\u094d\u0924\u0947", "line1\nline2", "\U0001F600"])
> def test_copy_selection_variants(pc, lab, clipboard_guard, content):
>     select_all_in_text(lab, content)
>     assert lab.run(pc.clipboard.copy_selection).replace("\r\n", "\n") == content
>
>
> def test_copy_selection_with_nothing_selected_is_empty_and_quick(pc, lab, clipboard_guard):
>     lab.text.delete("1.0", "end")
>     lab.text.insert("1.0", "not selected")
>     lab.text.tag_remove("sel", "1.0", "end")
>     lab.focus(lab.text)
>     pc.clipboard.set_clipboard("old clipboard")
>     start = time.time()
>     assert lab.run(pc.clipboard.copy_selection, timeout=0.5) == ""
>     assert time.time() - start < 4
>
>
> def test_copy_selection_restore_option(pc, lab, clipboard_guard):
>     select_all_in_text(lab, "selected")
>     pc.clipboard.set_clipboard("my old clipboard")
>     assert lab.run(pc.clipboard.copy_selection, restore=True) == "selected"
>     assert pc.clipboard.get_clipboard() == "my old clipboard"
>     assert lab.run(pc.clipboard.copy_selection) == "selected"  # without restore the clipboard now holds it
>     assert pc.clipboard.get_clipboard() == "selected"
>
>
> # --------------------------------------------------------------------- paste
> @pytest.mark.parametrize("content", ["pasted", "\u0928\u092e\u0938\u094d\u0924\u0947", "two\nlines", "\U0001F600 x"])
> def test_paste_puts_clipboard_text_into_the_window(pc, lab, clipboard_guard, content):
>     pc.clipboard.set_clipboard(content)
>     lab.focus(lab.text)
>     lab.run(pc.clipboard.paste)
>     lab.pump(0.3)
>     assert lab.text.get("1.0", "end-1c") == content
>
>
> def test_paste_with_empty_clipboard_adds_nothing(pc, lab, clipboard_guard):
>     pc.clipboard.set_clipboard("")
>     lab.focus(lab.text)
>     lab.run(pc.clipboard.paste)
>     assert lab.text.get("1.0", "end-1c") == ""
>
>
> def test_paste_twice(pc, lab, clipboard_guard):
>     pc.clipboard.set_clipboard("ab")
>     lab.focus(lab.text)
>     lab.run(pc.clipboard.paste)
>     lab.run(pc.clipboard.paste)
>     assert lab.text.get("1.0", "end-1c") == "abab"
> ```

See also: [[02 - Overview/Tests overview]] · [[02 - Overview/How to run]] · [[00 - MAIN INFO]]
