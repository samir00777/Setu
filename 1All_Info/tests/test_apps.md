---
title: "test_apps.py"
aliases:
  - "test_apps.py"
  - "test_apps"
type: "test-file"
path: "tests/test_apps.py"
source: "C:\\Users\\samir\\OneDrive\\Desktop\\BBT\\Voice-Controlled PC Assistant\\tests\\test_apps.py"
lines: 427
tests: 143
covers: "apps"
concepts:
  - "[[06 - Concepts/subprocess]]"
  - "[[06 - Concepts/Windows PowerShell]]"
  - "[[06 - Concepts/psutil]]"
  - "[[06 - Concepts/webbrowser]]"
  - "[[06 - Concepts/pytest]]"
  - "[[06 - Concepts/Fakes spies monkeypatch]]"
  - "[[06 - Concepts/os module and paths]]"
  - "[[06 - Concepts/time - pausing and polling]]"
  - "[[06 - Concepts/try except finally]]"
tags:
  - "voice-pc-assistant"
  - "tests"
  - "folder/apps"
---
# test_apps.py

> The real Start-menu index, fuzzy matching with typos and short names, ranking, launch commands, running checks, kill with protected processes and the own-process guard, and the open file/folder/url functions.

**143 tests.** Run just this file with `python -B -m pytest tests/test_apps.py`.

## What it covers
The real Start-menu index, fuzzy matching with typos and short names, ranking, launch commands, running checks, kill with protected processes and the own-process guard, and the open file/folder/url functions.

## Fixtures and helpers
| Name | What it is |
|---|---|
| `real_index` | - |
| `ping_process` | - |
| `startfile` | - |

## Test functions
A function with several cases (written as `parametrize`) runs once per case, so the number of cases can be larger than the number of functions.

| Test | Cases | Note |
|---|---|---|
| `test_scan_apps_real_index` | 1 |  |
| `test_scan_apps_parses_output` | 1 |  |
| `test_scan_apps_odd_output` | 7 |  |
| `test_scan_apps_failure_is_a_clear_runtime_error` | 3 |  |
| `test_find_app_exact_and_case_and_spacing` | 1 |  |
| `test_find_app_result_shape_and_input_not_changed` | 1 |  |
| `test_find_app_forgives_typos_and_partial_names` | 9 |  |
| `test_find_app_does_not_guess_wildly` | 6 |  |
| `test_find_app_very_short_names_never_match_by_substring` | 8 | 'a' used to match every app containing the letter a. |
| `test_find_app_short_app_name_needs_a_full_match` | 1 |  |
| `test_find_app_ranking_exact_beats_prefix_beats_contains` | 1 |  |
| `test_find_app_cutoff` | 1 |  |
| `test_find_app_nothing_to_search_for` | 9 |  |
| `test_find_app_wrong_type` | 6 |  |
| `test_find_app_with_empty_index_and_odd_names` | 1 |  |
| `test_find_app_huge_input` | 1 |  |
| `test_find_app_uses_the_real_index_when_none_given` | 1 |  |
| `test_launch_starts_the_found_app_with_the_right_command` | 1 |  |
| `test_launch_unknown_app_starts_nothing` | 1 |  |
| `test_launch_a_program_path` | 1 |  |
| `test_launch_wrong_type` | 3 |  |
| `test_launch_empty_name_is_not_found` | 1 |  |
| `test_launch_when_the_system_cannot_start_it` | 1 |  |
| `test_is_running_real_processes` | 1 |  |
| `test_running_processes_shape` | 1 |  |
| `test_is_running_nothing_to_look_for_is_false` | 5 | An empty name used to match every window title and answer True. |
| `test_is_running_wrong_type` | 4 |  |
| `test_is_running_finds_by_window_title_too` | 1 |  |
| `test_is_running_sees_a_process_start_and_stop` | 1 |  |
| `test_kill_by_name_variants` | 5 |  |
| `test_kill_several_copies_at_once` | 1 |  |
| `test_kill_nothing_running_returns_zero` | 1 |  |
| `test_kill_needs_the_exact_name_not_a_part` | 1 |  |
| `test_kill_empty_or_wrong_type` | 7 |  |
| `test_kill_protected_windows_processes_are_refused` | 11 |  |
| `test_kill_never_kills_its_own_process` | 1 |  |
| `test_kill_reports_only_what_was_really_ended` | 1 |  |
| `test_open_file` | 5 |  |
| `test_open_file_relative_path` | 1 |  |
| `test_open_file_errors` | 3 |  |
| `test_open_file_wrong_type` | 3 |  |
| `test_open_folder` | 1 |  |
| `test_open_folder_expands_home` | 1 |  |
| `test_open_folder_errors` | 2 |  |
| `test_open_url` | 7 |  |
| `test_open_url_empty_or_wrong_type` | 6 |  |
| `test_open_url_only_allows_web_addresses` | 5 |  |
| `test_open_url_when_no_browser_opens` | 1 |  |
| `test_abbreviations_are_not_guessed` | 1 | Known limit: 'vs code' is an abbreviation of 'Visual Studio Code'. Fuzzy matching must not |

<!-- concepts:start -->
## Concepts explained

> [!info] What this section is
> It explains, in plain language, every tool, library and Windows idea this file relies on. For each one you get **what it is**, then **exactly how this file uses it**, with the real lines of code. Longer versions with examples and common mistakes are in the concept notes (folder `06 - Concepts`).

**In this file:** [[06 - Concepts/subprocess|subprocess]] · [[06 - Concepts/Windows PowerShell|Windows PowerShell]] · [[06 - Concepts/psutil|psutil (processes and battery)]] · [[06 - Concepts/webbrowser|webbrowser]] · [[06 - Concepts/pytest|pytest (the test framework)]] · [[06 - Concepts/Fakes spies monkeypatch|Fakes, spies and monkeypatching]] · [[06 - Concepts/os module and paths|os and os.path (files and folders)]] · [[06 - Concepts/time - pausing and polling|time: pausing and polling]] · [[06 - Concepts/try except finally|try / except / finally]]

### 1. subprocess

**What it is.** `subprocess` is the Python module for starting another program from your own program. Python launches the other program as a separate *process*, can wait for it to finish, and can collect what it printed (its *standard output*), what it complained about (its *standard error*) and a number saying how it ended (its *exit code*). It is how a Python file can use tools that Python itself does not have, such as Windows PowerShell or `shutdown.exe`.

**How this file uses it.** Two uses. (1) Tests of `kill` start harmless long-running programs with `subprocess.Popen(["ping", "-n", "60", "127.0.0.1"])` and check they are ended. (2) Other tests replace `subprocess.run` with a fake (`fake_run`) so PowerShell is not really started and the Start menu parsing can be tested with exact text.

**The call on line 240, explained** (`subprocess.Popen`):

| Part of the command | Meaning |
|---|---|
| `ping` | the Windows `ping` program (used by the tests as a harmless long-running program). |
| `stdout=subprocess.DEVNULL` | where the program's normal output goes (`DEVNULL` means throw it away). |
| `subprocess.Popen` | starts the program and does **not** wait for it |

**The call on line 258, explained** (`subprocess.Popen`):

| Part of the command | Meaning |
|---|---|
| `ping` | the Windows `ping` program (used by the tests as a harmless long-running program). |
| `stdout=subprocess.DEVNULL` | where the program's normal output goes (`DEVNULL` means throw it away). |
| `subprocess.Popen` | starts the program and does **not** wait for it |

*Full explanation with example and common mistakes: [[06 - Concepts/subprocess|subprocess]].*

### 2. Windows PowerShell

**What it is.** Windows PowerShell is the command-line program (`powershell.exe`) that ships with Windows. Python cannot reach some Windows features directly - the list of Start menu apps, screen brightness, Wi-Fi and Bluetooth switches, the built-in text reader (OCR) - but PowerShell can, because it can call the Windows Management and Windows Runtime interfaces. So these files start PowerShell with `subprocess`, give it a small command or script, and read back the text it prints.

**How this file uses it.** Fake PowerShell output (`Name<TAB>AppID` lines as bytes) is fed to `scan_apps` to test the parsing, including broken UTF-8 and duplicate AppIDs.

**In the code:**

```python
# line 57
@pytest.mark.parametrize("error", [FileNotFoundError("no powershell"), subprocess.TimeoutExpired("powershell", 60), OSError("boom")])
```

*Full explanation with example and common mistakes: [[06 - Concepts/Windows PowerShell|Windows PowerShell]].*

### 3. psutil (processes and battery)

**What it is.** `psutil` reads information about running processes and the hardware. This project uses it to list processes by name (`process_iter`), end them (`terminate`, `kill`, `wait_procs`) and read the battery (`sensors_battery`). It gives the same answers on every system, so the code does not need Windows-specific calls for these jobs.

**How this file uses it.** Starts real `ping` processes to test `kill`, and replaces `psutil.process_iter` / `wait_procs` with fakes to test the *own process is never killed* and *access denied* cases.

**In the code:**

```python
# line 329
            raise psutil.AccessDenied(pid=self.pid)

# line 332
            raise psutil.AccessDenied(pid=self.pid)
```

*Full explanation with example and common mistakes: [[06 - Concepts/psutil|psutil]].*

### 4. webbrowser

**What it is.** `webbrowser.open(url)` asks Windows to open an address in your **default browser**, in a new tab or window, and returns `True` if it could. The program gets no control over the page afterwards - it only opens it. That is why `open_url` and `open_default_browser` are the simple, last-step way to show a website, while the `browser` folder (Playwright) is used when the assistant must click and type on the page.

**How this file uses it.** The tests of `open_url` use the shared `opened` fixture, which replaces `webbrowser.open` with a recorder, so the exact address can be checked (`https://` added, `file:` and `ftp:` refused). One test replaces it with a function that returns `False` to prove the `RuntimeError` when no browser opens.

*Full explanation with example and common mistakes: [[06 - Concepts/webbrowser|webbrowser]].*

### 5. pytest (the test framework)

**What it is.** pytest finds every function whose name starts with `test_` and runs it; a test passes if it finishes without a failed `assert` or an unexpected error. Around that simple idea it offers **fixtures** (prepared things a test can ask for by name), **parametrize** (run one test with many inputs), **monkeypatch** (temporarily replace something), `tmp_path` (a fresh temporary folder) and **marks** (labels such as `real`).

**How this file uses it.** 143 tests: heavy use of `monkeypatch` to fake PowerShell output, `psutil` and `os.startfile`; `tmp_path` for files; `pytest.skip` when another `ping` is already running.

**In the code:**

```python
# line 20
@pytest.fixture(scope="module")

# line 35
def test_scan_apps_parses_output(pc, monkeypatch):

# line 37
    monkeypatch.setattr(subprocess, "run", fake_run(out))

# line 42
@pytest.mark.parametrize("output,expected", [
```

*Full explanation with example and common mistakes: [[06 - Concepts/pytest|pytest]].*

### 6. Fakes, spies and monkeypatching

**What it is.** Some actions are too dangerous or disturbing to run for real in a test (lock the PC, shut down, switch Wi-Fi off, press keys in someone else's window). A *test double* is a stand-in that records what *would* have happened. A **spy** (`Spy` in `conftest.py`) replaces the Windows API object and records each `keybd_event` or `mouse_event` call instead of sending it. A **fake** (`FakeEndpoint`, `FakeUser32`) imitates a small part of something. **Monkeypatching** (`monkeypatch.setattr`) temporarily replaces a function or object for one test.

**How this file uses it.** `fake_run` replaces `subprocess.run`; a fake `psutil.process_iter` proves that the own process is never killed; a fake process object whose `terminate()` and `kill()` raise `AccessDenied` simulates a protected process.

**In the code:**

```python
# line 37
    monkeypatch.setattr(subprocess, "run", fake_run(out))

# line 49
    monkeypatch.setattr(subprocess, "run", fake_run(output))

# line 62
    monkeypatch.setattr(subprocess, "run", boom)

# line 160
    monkeypatch.setattr(subprocess, "Popen", lambda args, *a, **k: calls.append(args))
```

*Full explanation with example and common mistakes: [[06 - Concepts/Fakes spies monkeypatch|Fakes spies monkeypatch]].*

### 7. os and os.path (files and folders)

**What it is.** The `os` module talks to the operating system about files, folders and processes. `os.path` builds and checks file paths. The project uses it to create folders, walk through a folder tree, open a file with its default program, test whether a path exists, expand `~` to your user folder, and remove temporary files.

**How this file uses it.** Functions used in this file: `os.getpid`, `os.path.expanduser`.

| Function | What it does |
|---|---|
| `os.getpid` | The id of the current process. |
| `os.path.expanduser` | Replaces `~` with your user folder. |

**In the code:**

```python
# line 312
    mine = types.SimpleNamespace(pid=os.getpid(), info={"name": "python.exe"}, terminated=False, killed=False)

# line 381
    assert pc.apps.open_folder("~") == os.path.expanduser("~")
```

*Full explanation with example and common mistakes: [[06 - Concepts/os module and paths|os module and paths]].*

### 8. time: pausing and polling

**What it is.** `time.sleep(seconds)` pauses the program, and `time.time()` reads the clock. Together they make two patterns used all over this project: a **short pause** so another program has time to react (for example 0.05 s after moving the cursor), and **polling** - checking something again and again until it is true or a deadline passes (for example waiting for a window to open).

**How this file uses it.** This file uses `time.sleep(...)` pauses so the other program has time to react or so a waiting loop does not use the whole processor; `time.time()` reads the clock to compute a deadline (`end = time.time() + timeout`).

**In the code:**

```python
# line 233
    title = "Banana Split Test %d" % (time.time() * 1000 % 100000)

# line 242
        time.sleep(0.5)

# line 247
    time.sleep(0.3)

# line 259
        time.sleep(0.5)
```

*Full explanation with example and common mistakes: [[06 - Concepts/time - pausing and polling|time - pausing and polling]].*

### 9. try / except / finally

**What it is.** `try` runs code that might fail. `except` catches a failure, and `finally` is a block that runs **no matter what** - whether the code succeeded, failed or returned early. This project relies on `finally` for one important promise: *whatever you pressed, you let go*. A key, a mouse button, a clipboard, a temporary file or a browser connection is always released, even if an error happens in the middle.

**How this file uses it.** The `try ... finally` blocks below make sure something is always put back or cleaned up - a pressed key or button, a clipboard, a temporary file, a debugging session - even when an error happens in the middle.

```python
# line 241
    try:
        time.sleep(0.5)
        assert pc.apps.is_running("ping") is True
    finally:
        proc.kill()
        proc.wait()
```

*Full explanation with example and common mistakes: [[06 - Concepts/try except finally|try except finally]].*

<!-- concepts:end -->

## What it tests
The functions in the apps folder - see [[03 - Folder overviews/Folder - apps|Folder - apps]].

> [!example]- Full code of test_apps.py (427 lines)
> ```python
> """Apps: scan, find (fuzzy), launch, is_running, kill, open file/folder/url."""
> import os
> import subprocess
> import sys
> import time
> import types
>
> import pytest
>
>
> # ---------------------------------------------------------------------- helpers
> def fake_run(stdout=b"", code=0):
>     return lambda *a, **k: types.SimpleNamespace(stdout=stdout, stderr=b"", returncode=code)
>
>
> def make_apps(*names):
>     return [{"name": n, "app_id": "id-%d" % i} for i, n in enumerate(names)]
>
>
> @pytest.fixture(scope="module")
> def real_index(pc):
>     return pc.apps.scan_apps()
>
>
> # --------------------------------------------------------------------- scan_apps
> def test_scan_apps_real_index(real_index):
>     assert len(real_index) >= 20
>     assert all(set(a) == {"name", "app_id"} and a["name"] and a["app_id"] for a in real_index)
>     names = [a["name"].lower() for a in real_index]
>     assert names == sorted(names)  # sorted by name, case-insensitive
>     assert len({a["app_id"] for a in real_index}) == len(real_index)  # no duplicates
>     assert any(a["name"] == "Calculator" for a in real_index)
>
>
> def test_scan_apps_parses_output(pc, monkeypatch):
>     out = "Zeta\tid-z\r\nalpha\tid-a\r\n\u0928\u092e\u0938\u094d\u0924\u0947\tid-u\r\n".encode("utf-8")
>     monkeypatch.setattr(subprocess, "run", fake_run(out))
>     result = pc.apps.scan_apps()
>     assert [a["name"] for a in result] == ["alpha", "Zeta", "\u0928\u092e\u0938\u094d\u0924\u0947"]
>
>
> @pytest.mark.parametrize("output,expected", [
>     (b"", []), (b"\r\n\r\n", []), (b"no tab here\r\n", []), (b"Name\t\r\n", [{"name": "Name", "app_id": ""}]),
>     (b"A\tid\r\nB\tid\r\n", [{"name": "A", "app_id": "id"}]),            # same id twice: first one wins
>     (b"  Spaced  \t  id-1  \r\n", [{"name": "Spaced", "app_id": "id-1"}]),
>     (b"\xff\xfe broken bytes\t id\r\n", None),                            # invalid UTF-8 must not crash
> ])
> def test_scan_apps_odd_output(pc, monkeypatch, output, expected):
>     monkeypatch.setattr(subprocess, "run", fake_run(output))
>     result = pc.apps.scan_apps()
>     if expected is not None:
>         assert result == expected
>     else:
>         assert isinstance(result, list)
>
>
> @pytest.mark.parametrize("error", [FileNotFoundError("no powershell"), subprocess.TimeoutExpired("powershell", 60), OSError("boom")])
> def test_scan_apps_failure_is_a_clear_runtime_error(pc, monkeypatch, error):
>     def boom(*a, **k):
>         raise error
>
>     monkeypatch.setattr(subprocess, "run", boom)
>     with pytest.raises(RuntimeError, match="installed apps"):
>         pc.apps.scan_apps()
>
>
> # ---------------------------------------------------------------------- find_app
> def test_find_app_exact_and_case_and_spacing(pc, real_index):
>     sample = [a for a in real_index if len(a["name"]) >= 6 and a["name"].isascii()][:6]
>     assert sample
>     for app in sample:
>         for spoken in (app["name"], app["name"].lower(), app["name"].upper(), "  %s  " % app["name"], app["name"].replace(" ", "")):
>             found = pc.apps.find_app(spoken, apps=real_index)
>             assert found and found["name"] == app["name"], (spoken, found)
>             assert found["score"] >= 0.8
>
>
> def test_find_app_result_shape_and_input_not_changed(pc):
>     index = make_apps("Calculator", "Notepad")
>     found = pc.apps.find_app("notepad", apps=index)
>     assert set(found) == {"name", "app_id", "score"} and found["score"] == 1.0
>     assert index == make_apps("Calculator", "Notepad")  # the list we passed in is untouched
>
>
> @pytest.mark.parametrize("spoken,expected", [
>     ("calculater", "Calculator"), ("calcualtor", "Calculator"), ("notepd", "Notepad"), ("note pad", "Notepad"),
>     ("google chrom", "Google Chrome"), ("chrome", "Google Chrome"),
>     ("visual studio", "Visual Studio Code"), ("whats app", "WhatsApp"), ("what sapp", "WhatsApp"),
> ])
> def test_find_app_forgives_typos_and_partial_names(pc, spoken, expected):
>     index = make_apps("Calculator", "Notepad", "Google Chrome", "Visual Studio Code", "WhatsApp", "Paint", "Microsoft Edge")
>     found = pc.apps.find_app(spoken, apps=index)
>     assert found and found["name"] == expected, (spoken, found)
>
>
> @pytest.mark.parametrize("spoken", ["zzzzqq", "qwertyuiop", "xyzabc", "banana", "potato salad", "1234567"])
> def test_find_app_does_not_guess_wildly(pc, spoken):
>     index = make_apps("Calculator", "Notepad", "Google Chrome", "Visual Studio Code", "WhatsApp", "Paint", "Microsoft Edge")
>     assert pc.apps.find_app(spoken, apps=index) is None
>
>
> @pytest.mark.parametrize("short", ["a", "b", "x", "ab", "no", "c", "e", "1"])
> def test_find_app_very_short_names_never_match_by_substring(pc, short):
>     """'a' used to match every app containing the letter a."""
>     index = make_apps("Calculator", "Notepad", "Paint", "Camera", "Edge")
>     assert pc.apps.find_app(short, apps=index) is None
>
>
> def test_find_app_short_app_name_needs_a_full_match(pc):
>     index = make_apps("X", "R", "Paint")
>     assert pc.apps.find_app("x", apps=index)["name"] == "X"          # exact is fine
>     assert pc.apps.find_app("xylophone", apps=index) is None         # but 'X' is not a prefix of other words
>     assert pc.apps.find_app("recorder", apps=index) is None
>
>
> def test_find_app_ranking_exact_beats_prefix_beats_contains(pc):
>     index = make_apps("Word Processor Pro", "My Word", "Word", "Microsoft Word 2024")
>     assert pc.apps.find_app("word", apps=index)["name"] == "Word"
>     index.pop(2)
>     assert pc.apps.find_app("word", apps=index)["name"] in ("Word Processor Pro",)  # prefix beats contains
>     assert pc.apps.find_app("word", apps=index)["score"] == 0.9
>
>
> def test_find_app_cutoff(pc):
>     index = make_apps("Calculator")
>     assert pc.apps.find_app("calculater", apps=index, cutoff=0.99) is None
>     assert pc.apps.find_app("calculater", apps=index, cutoff=0.5)["name"] == "Calculator"
>     assert pc.apps.find_app("calculator", apps=index, cutoff=1.0)["name"] == "Calculator"
>
>
> @pytest.mark.parametrize("empty", ["", " ", "   ", "\t\n", "!!!", "---", "...", "@#$%", "\u2603"])
> def test_find_app_nothing_to_search_for(pc, empty):
>     assert pc.apps.find_app(empty, apps=make_apps("Calculator", "\u2603 Snowman")[:1]) is None
>
>
> @pytest.mark.parametrize("bad", [None, 5, 1.5, [], b"x", True])
> def test_find_app_wrong_type(pc, bad):
>     with pytest.raises(TypeError):
>         pc.apps.find_app(bad, apps=make_apps("Calculator"))
>
>
> def test_find_app_with_empty_index_and_odd_names(pc):
>     assert pc.apps.find_app("calculator", apps=[]) is None
>     index = make_apps("\u0928\u092e\u0938\u094d\u0924\u0947 App", "\U0001F600 Emoji", "  Spaced  Name  ")
>     assert pc.apps.find_app("\u0928\u092e\u0938\u094d\u0924\u0947 App", apps=index)["name"].startswith("\u0928")
>     assert pc.apps.find_app("spaced name", apps=index)["name"] == "  Spaced  Name  "
>
>
> def test_find_app_huge_input(pc):
>     assert pc.apps.find_app("a" * 20000, apps=make_apps("Calculator", "Notepad")) is None
>
>
> def test_find_app_uses_the_real_index_when_none_given(pc):
>     assert pc.apps.find_app("calculator")["name"] == "Calculator"
>
>
> # ------------------------------------------------------------------------ launch
> def test_launch_starts_the_found_app_with_the_right_command(pc, monkeypatch):
>     calls = []
>     monkeypatch.setattr(subprocess, "Popen", lambda args, *a, **k: calls.append(args))
>     monkeypatch.setattr(subprocess, "run", fake_run(b"Calculator\tMicrosoft.WindowsCalculator!App\r\n"))
>     result = pc.apps.launch("calculater")
>     assert result["name"] == "Calculator"
>     assert calls == [["explorer.exe", "shell:AppsFolder\\Microsoft.WindowsCalculator!App"]]
>
>
> def test_launch_unknown_app_starts_nothing(pc, monkeypatch):
>     calls = []
>     monkeypatch.setattr(subprocess, "Popen", lambda *a, **k: calls.append(a))
>     monkeypatch.setattr(subprocess, "run", fake_run(b"Calculator\tid\r\n"))
>     assert pc.apps.launch("zzzzqq") is None and calls == []
>
>
> def test_launch_a_program_path(pc, monkeypatch, tmp_path):
>     started = []
>     monkeypatch.setattr(os, "startfile", lambda p: started.append(p), raising=False)
>     exe = tmp_path / "tool.exe"
>     exe.write_text("x")
>     result = pc.apps.launch(str(exe))
>     assert started == [str(exe)] and result["name"] == str(exe)
>
>
> @pytest.mark.parametrize("bad", [None, 5, []])
> def test_launch_wrong_type(pc, bad):
>     with pytest.raises(TypeError):
>         pc.apps.launch(bad)
>
>
> def test_launch_empty_name_is_not_found(pc, monkeypatch):
>     monkeypatch.setattr(subprocess, "run", fake_run(b"Calculator\tid\r\n"))
>     assert pc.apps.launch("") is None and pc.apps.launch("   ") is None
>
>
> def test_launch_when_the_system_cannot_start_it(pc, monkeypatch):
>     def broken(*a, **k):
>         raise OSError("explorer is not available")
>
>     monkeypatch.setattr(subprocess, "Popen", broken)
>     monkeypatch.setattr(subprocess, "run", fake_run(b"Calculator\tid\r\n"))
>     with pytest.raises(OSError):
>         pc.apps.launch("calculator")
>
>
> # -------------------------------------------------------------------- is_running
> def test_is_running_real_processes(pc):
>     assert pc.apps.is_running("explorer") is True
>     assert pc.apps.is_running("EXPLORER") is True
>     assert pc.apps.is_running("explorer.exe") is True
>     assert pc.apps.is_running("zzzzqqqq") is False
>
>
> def test_running_processes_shape(pc):
>     procs = pc.apps.running_processes("explorer")
>     assert procs and all(set(p) == {"pid", "name"} and p["pid"] > 0 for p in procs)
>     assert pc.apps.running_processes("zzzzqqqq") == []
>
>
> @pytest.mark.parametrize("empty", ["", " ", "   ", "!!!", "\t"])
> def test_is_running_nothing_to_look_for_is_false(pc, empty):
>     """An empty name used to match every window title and answer True."""
>     assert pc.apps.is_running(empty) is False
>
>
> @pytest.mark.parametrize("bad", [None, 5, [], b"x"])
> def test_is_running_wrong_type(pc, bad):
>     with pytest.raises(TypeError):
>         pc.apps.is_running(bad)
>     with pytest.raises(TypeError):
>         pc.apps.running_processes(bad)
>
>
> def test_is_running_finds_by_window_title_too(pc, tk_app):
>     title = "Banana Split Test %d" % (time.time() * 1000 % 100000)
>     tk_app(title)
>     assert pc.apps.is_running(title) is True
>     assert pc.apps.is_running("banana split test") is True
>
>
> def test_is_running_sees_a_process_start_and_stop(pc):
>     proc = subprocess.Popen(["ping", "-n", "30", "127.0.0.1"], stdout=subprocess.DEVNULL)
>     try:
>         time.sleep(0.5)
>         assert pc.apps.is_running("ping") is True
>     finally:
>         proc.kill()
>         proc.wait()
>     time.sleep(0.3)
>     assert not pc.apps.running_processes("ping")
>
>
> # --------------------------------------------------------------------------- kill
> @pytest.fixture
> def ping_process():
>     procs = []
>
>     def start(count=1):
>         for _ in range(count):
>             procs.append(subprocess.Popen(["ping", "-n", "60", "127.0.0.1"], stdout=subprocess.DEVNULL))
>         time.sleep(0.5)
>         return procs
>
>     yield start
>     for p in procs:
>         if p.poll() is None:
>             p.kill()
>
>
> @pytest.mark.parametrize("spelling", ["ping", "PING", "Ping.exe", "ping.EXE", "  ping  "])
> def test_kill_by_name_variants(pc, ping_process, spelling):
>     if pc.apps.running_processes("ping"):
>         pytest.skip("another ping is already running on this PC")
>     procs = ping_process(1)
>     assert pc.apps.kill(spelling) == 1
>     assert procs[0].wait(timeout=5) is not None
>
>
> def test_kill_several_copies_at_once(pc, ping_process):
>     if pc.apps.running_processes("ping"):
>         pytest.skip("another ping is already running on this PC")
>     procs = ping_process(3)
>     assert pc.apps.kill("ping") == 3
>     assert all(p.wait(timeout=5) is not None for p in procs)
>
>
> def test_kill_nothing_running_returns_zero(pc):
>     assert pc.apps.kill("zzzzqqqq") == 0
>
>
> def test_kill_needs_the_exact_name_not_a_part(pc, ping_process):
>     if pc.apps.running_processes("ping"):
>         pytest.skip("another ping is already running on this PC")
>     procs = ping_process(1)
>     assert pc.apps.kill("pin") == 0 and pc.apps.kill("ping2") == 0
>     assert procs[0].poll() is None  # still alive
>
>
> @pytest.mark.parametrize("empty", ["", " ", "   ", "\t", None, 5, []])
> def test_kill_empty_or_wrong_type(pc, empty):
>     with pytest.raises(ValueError):
>         pc.apps.kill(empty)
>
>
> @pytest.mark.parametrize("name", ["explorer", "EXPLORER.EXE", "System", "svchost", "csrss", "winlogon.exe", "lsass", "dwm", "services", "wininit", "smss"])
> def test_kill_protected_windows_processes_are_refused(pc, name):
>     with pytest.raises(PermissionError):
>         pc.apps.kill(name)
>     assert pc.apps.is_running("explorer")  # and the desktop is still there
>
>
> def test_kill_never_kills_its_own_process(pc, monkeypatch):
>     import psutil
>     mine = types.SimpleNamespace(pid=os.getpid(), info={"name": "python.exe"}, terminated=False, killed=False)
>     mine.terminate = lambda: setattr(mine, "terminated", True)
>     mine.kill = lambda: setattr(mine, "killed", True)
>     monkeypatch.setattr(psutil, "process_iter", lambda attrs=None: [mine])
>     monkeypatch.setattr(psutil, "wait_procs", lambda procs, timeout=None: (list(procs), []))
>     assert pc.apps.kill("python") == 0
>     assert not mine.terminated and not mine.killed
>
>
> def test_kill_reports_only_what_was_really_ended(pc, monkeypatch):
>     import psutil
>
>     class Stubborn:
>         pid = 999999
>         info = {"name": "stubborn.exe"}
>
>         def terminate(self):
>             raise psutil.AccessDenied(pid=self.pid)
>
>         def kill(self):
>             raise psutil.AccessDenied(pid=self.pid)
>
>     s = Stubborn()
>     monkeypatch.setattr(psutil, "process_iter", lambda attrs=None: [s])
>     monkeypatch.setattr(psutil, "wait_procs", lambda procs, timeout=None: ([], list(procs)))
>     assert pc.apps.kill("stubborn") == 0  # access denied: nothing ended, and no crash
>
>
> # ------------------------------------------------------- open_file / folder / url
> @pytest.fixture
> def startfile(monkeypatch):
>     opened = []
>     monkeypatch.setattr(os, "startfile", lambda p: opened.append(p), raising=False)
>     return opened
>
>
> @pytest.mark.parametrize("name", ["plain.pdf", "with space.txt", "unicode_\u0928\u092e\u0938\u094d\u0924\u0947.txt", "UPPER.DOCX", "no_ext"])
> def test_open_file(pc, tmp_path, startfile, name):
>     f = tmp_path / name
>     f.write_text("x")
>     assert pc.apps.open_file(str(f)) == str(f)
>     assert startfile == [str(f)]
>
>
> def test_open_file_relative_path(pc, tmp_path, startfile, monkeypatch):
>     monkeypatch.chdir(tmp_path)
>     (tmp_path / "rel.txt").write_text("x")
>     assert pc.apps.open_file("rel.txt") == str(tmp_path / "rel.txt")
>
>
> @pytest.mark.parametrize("what", ["missing", "folder", "empty"])
> def test_open_file_errors(pc, tmp_path, startfile, what):
>     target = {"missing": str(tmp_path / "nope.txt"), "folder": str(tmp_path), "empty": ""}[what]
>     with pytest.raises(FileNotFoundError):
>         pc.apps.open_file(target)
>     assert startfile == []  # nothing was opened
>
>
> @pytest.mark.parametrize("bad", [None, 5, []])
> def test_open_file_wrong_type(pc, startfile, bad):
>     with pytest.raises(TypeError):
>         pc.apps.open_file(bad)
>
>
> def test_open_folder(pc, tmp_path, startfile):
>     assert pc.apps.open_folder(str(tmp_path)) == str(tmp_path) and startfile == [str(tmp_path)]
>
>
> def test_open_folder_expands_home(pc, startfile):
>     assert pc.apps.open_folder("~") == os.path.expanduser("~")
>
>
> @pytest.mark.parametrize("what", ["missing", "file"])
> def test_open_folder_errors(pc, tmp_path, startfile, what):
>     f = tmp_path / "f.txt"
>     f.write_text("x")
>     with pytest.raises(FileNotFoundError):
>         pc.apps.open_folder(str(tmp_path / "nope") if what == "missing" else str(f))
>     assert startfile == []
>
>
> @pytest.mark.parametrize("given,expected", [
>     ("youtube.com", "https://youtube.com"), ("  youtube.com  ", "https://youtube.com"),
>     ("http://example.com", "http://example.com"), ("HTTPS://Example.com/Path?q=1&b=2#top", "HTTPS://Example.com/Path?q=1&b=2#top"),
>     ("localhost:3000", "https://localhost:3000"), ("www.site.co.in/a b", "https://www.site.co.in/a b"),
>     ("\u0928\u092e\u0938\u094d\u0924\u0947.com", "https://\u0928\u092e\u0938\u094d\u0924\u0947.com"),
> ])
> def test_open_url(pc, opened, given, expected):
>     assert pc.apps.open_url(given) == expected and opened == [expected]
>
>
> @pytest.mark.parametrize("bad", ["", "  ", "\n", None, 5, []])
> def test_open_url_empty_or_wrong_type(pc, opened, bad):
>     with pytest.raises(ValueError):
>         pc.apps.open_url(bad)
>     assert opened == []
>
>
> @pytest.mark.parametrize("bad", ["file:///C:/Windows/System32/calc.exe", "ftp://x.com", "javascript://x", "ms-settings://display", "data://x"])
> def test_open_url_only_allows_web_addresses(pc, opened, bad):
>     with pytest.raises(ValueError):
>         pc.apps.open_url(bad)
>     assert opened == []
>
>
> def test_open_url_when_no_browser_opens(pc, monkeypatch):
>     import webbrowser
>     monkeypatch.setattr(webbrowser, "open", lambda *a, **k: False)
>     with pytest.raises(RuntimeError, match="browser"):
>         pc.apps.open_url("example.com")
>
>
> def test_abbreviations_are_not_guessed(pc):
>     """Known limit: 'vs code' is an abbreviation of 'Visual Studio Code'. Fuzzy matching must not
>     guess it - a future alias table (data/aliases.json) is the right place for such names."""
>     assert pc.apps.find_app("vs code", apps=make_apps("Visual Studio Code", "Paint")) is None
> ```

See also: [[02 - Overview/Tests overview]] · [[02 - Overview/How to run]] · [[00 - MAIN INFO]]
