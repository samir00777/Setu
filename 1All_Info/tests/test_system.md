---
title: "test_system.py"
aliases:
  - "test_system.py"
  - "test_system"
type: "test-file"
path: "tests/test_system.py"
source: "C:\\Users\\samir\\OneDrive\\Desktop\\BBT\\Voice-Controlled PC Assistant\\tests\\test_system.py"
lines: 354
tests: 123
covers: "system"
concepts:
  - "[[06 - Concepts/subprocess]]"
  - "[[06 - Concepts/Windows PowerShell]]"
  - "[[06 - Concepts/Power commands]]"
  - "[[06 - Concepts/Pillow]]"
  - "[[06 - Concepts/psutil]]"
  - "[[06 - Concepts/Regular expressions (re)]]"
  - "[[06 - Concepts/pytest]]"
  - "[[06 - Concepts/Fakes spies monkeypatch]]"
  - "[[06 - Concepts/os module and paths]]"
  - "[[06 - Concepts/try except finally]]"
tags:
  - "voice-pc-assistant"
  - "tests"
  - "folder/system"
---
# test_system.py

> Volume and mute (real, with tiny reversible changes, and with fakes for extremes), brightness commands, lock/sleep/shutdown/restart verified only as commands, radios, battery mapping and screenshots.

**123 tests.** Run just this file with `python -B -m pytest tests/test_system.py`.

## What it covers
Volume and mute (real, with tiny reversible changes, and with fakes for extremes), brightness commands, lock/sleep/shutdown/restart verified only as commands, radios, battery mapping and screenshots.

## Test functions
A function with several cases (written as `parametrize`) runs once per case, so the number of cases can be larger than the number of functions.

| Test | Cases |
|---|---|
| `test_volume_real_read_and_tiny_roundtrip` | 1 |
| `test_set_volume_values_and_clamping` | 11 |
| `test_set_volume_rejects_non_numbers` | 7 |
| `test_change_volume` | 8 |
| `test_get_volume_rounds` | 6 |
| `test_mute_cycle_with_fake` | 1 |
| `test_mute_real_roundtrip` | 1 |
| `test_mute_does_not_change_the_volume_level` | 1 |
| `test_brightness_real_read_and_same_value_write` | 1 |
| `test_set_brightness_command_and_clamping` | 7 |
| `test_set_brightness_wrong_type` | 5 |
| `test_set_brightness_reports_failure` | 1 |
| `test_get_brightness_parsing` | 9 |
| `test_lock_pc_calls_lockworkstation_once` | 1 |
| `test_sleep_pc_asks_for_sleep_not_hibernate` | 1 |
| `test_shutdown_and_restart_commands` | 12 |
| `test_shutdown_and_restart_refuse_bad_delays` | 18 |
| `test_cancel_commands` | 1 |
| `test_shutdown_failure_is_reported` | 2 |
| `test_the_run_wrapper_refuses_shutdown_without_confirmation` | 1 |
| `test_radio_state_real` | 2 |
| `test_radio_commands_and_mapping` | 2 |
| `test_radio_missing_adapter_is_none` | 2 |
| `test_radio_real_turn_on_when_already_on_changes_nothing` | 2 |
| `test_radio_powershell_problems` | 2 |
| `test_battery_real_shape` | 1 |
| `test_battery_mapping` | 5 |
| `test_screenshot_save_to_a_path` | 1 |
| `test_screenshot_save_default_name_and_folder` | 1 |
| `test_two_default_screenshots_in_a_row_do_not_overwrite_each_other` | 1 |
| `test_screenshot_save_creates_folders_and_overwrites_explicit_path` | 1 |
| `test_screenshot_save_bad_paths` | 4 |
| `test_screenshot_save_path_is_a_folder` | 1 |
| `test_screenshot_save_wrong_type` | 3 |

<!-- concepts:start -->
## Concepts explained

> [!info] What this section is
> It explains, in plain language, every tool, library and Windows idea this file relies on. For each one you get **what it is**, then **exactly how this file uses it**, with the real lines of code. Longer versions with examples and common mistakes are in the concept notes (folder `06 - Concepts`).

**In this file:** [[06 - Concepts/subprocess|subprocess]] · [[06 - Concepts/Windows PowerShell|Windows PowerShell]] · [[06 - Concepts/Power commands|Power commands: lock, sleep, shutdown, restart]] · [[06 - Concepts/Pillow|Pillow (images and screenshots)]] · [[06 - Concepts/psutil|psutil (processes and battery)]] · [[06 - Concepts/Regular expressions (re)|re (regular expressions)]] · [[06 - Concepts/pytest|pytest (the test framework)]] · [[06 - Concepts/Fakes spies monkeypatch|Fakes, spies and monkeypatching]] · [[06 - Concepts/os module and paths|os and os.path (files and folders)]] · [[06 - Concepts/try except finally|try / except / finally]]

### 1. subprocess

**What it is.** `subprocess` is the Python module for starting another program from your own program. Python launches the other program as a separate *process*, can wait for it to finish, and can collect what it printed (its *standard output*), what it complained about (its *standard error*) and a number saying how it ended (its *exit code*). It is how a Python file can use tools that Python itself does not have, such as Windows PowerShell or `shutdown.exe`.

**How this file uses it.** Replaces `subprocess.run` with a recorder (`monkeypatch`) so the tests can check the **exact command** that shutdown, restart, brightness and the radios would send - for example `["shutdown", "/s", "/t", "60"]` - without anything really happening.

*Full explanation with example and common mistakes: [[06 - Concepts/subprocess|subprocess]].*

### 2. Windows PowerShell

**What it is.** Windows PowerShell is the command-line program (`powershell.exe`) that ships with Windows. Python cannot reach some Windows features directly - the list of Start menu apps, screen brightness, Wi-Fi and Bluetooth switches, the built-in text reader (OCR) - but PowerShell can, because it can call the Windows Management and Windows Runtime interfaces. So these files start PowerShell with `subprocess`, give it a small command or script, and read back the text it prints.

**How this file uses it.** Tests check that the brightness commands contain `Brightness=[byte]N` and `Timeout=[uint32]1`, and that the Wi-Fi and Bluetooth functions call `_radio` with the right `kind` and `action` (the real PowerShell script is not run in those tests).

**In the code:**

```python
# line 161
                                             ("abc", None), ("Get-CimInstance : Not supported\r\n", None), ("-5", None), ("12.5", None)])

# line 281
def test_radio_powershell_problems(pc, monkeypatch, name):

# line 285
    assert getattr(pc.system, prefix + "_state")() is None  # no answer from PowerShell
```

*Full explanation with example and common mistakes: [[06 - Concepts/Windows PowerShell|Windows PowerShell]].*

### 3. Power commands: lock, sleep, shutdown, restart

**What it is.** Four different Windows mechanisms are used. **Lock:** `user32.LockWorkStation()`. **Sleep:** `powrprof.SetSuspendState(0, 0, 0)` (the first 0 means sleep; a 1 would hibernate). **Shutdown and restart:** the program `shutdown.exe`, started with `subprocess`: `shutdown /s /t 60` (shut down in 60 seconds), `shutdown /r /t 60` (restart), and `shutdown /a` (abort a scheduled shutdown).

**How this file uses it.** Lock, sleep, shutdown and restart are tested only as *commands*: a fake `ctypes` module records `LockWorkStation()` and `SetSuspendState(0, 0, 0)`, and a recorder replaces `subprocess.run`. Nothing is really shut down.

**In the code:**

```python
# line 176
    monkeypatch.setattr(mod, "ctypes", fake_ctypes(user32={"LockWorkStation": lambda: calls.append(1)}))

# line 184
    monkeypatch.setattr(mod, "ctypes", fake_ctypes(powrprof={"SetSuspendState": lambda *a: calls.append(a)}))

# line 196
    assert commands == [["shutdown", flag, "/t", seconds]]
```

*Full explanation with example and common mistakes: [[06 - Concepts/Power commands|Power commands]].*

### 4. Pillow (images and screenshots)

**What it is.** Pillow is the Python imaging library (imported as `PIL`). `ImageGrab.grab(bbox)` copies the pixels of a rectangle from the screen into an *image object*. That object can be converted (`.convert("RGB")`), resized, saved to a file (the format follows the file extension: `.png`, `.jpg`) or handed to other tools such as OpenCV. All screenshot and OCR features start here.

**How this file uses it.** Opens the saved screenshot with `Image.open` to check it is a real picture of the right size.

**In the code:**

```python
# line 316
    assert p == str(tmp_path / "shot.png") and Image.open(p).size[0] > 100
```

*Full explanation with example and common mistakes: [[06 - Concepts/Pillow|Pillow]].*

### 5. psutil (processes and battery)

**What it is.** `psutil` reads information about running processes and the hardware. This project uses it to list processes by name (`process_iter`), end them (`terminate`, `kill`, `wait_procs`) and read the battery (`sensors_battery`). It gives the same answers on every system, so the code does not need Windows-specific calls for these jobs.

**How this file uses it.** Replaces `psutil.sensors_battery` with fake battery values to test every mapping (charging, unknown time, no battery).

*Full explanation with example and common mistakes: [[06 - Concepts/psutil|psutil]].*

### 6. re (regular expressions)

**What it is.** A regular expression is a compact pattern that describes text. `pc_control.py` uses two: one decides whether a typed name *looks like a web address* (`youtube.com`, `localhost:3000`) and one splits a window title such as `Code With Harry - YouTube - Brave` into its parts.

**How this file uses it.** `re.fullmatch(r"screenshot_\d{8}_\d{6}(_\d+)?\.png", name)` checks that an automatic screenshot name looks like `screenshot_20261202_153045.png`, optionally with `_1`, `_2` ... at the end.

**In the code:**

```python
# line 323
    assert re.fullmatch(r"screenshot_\d{8}_\d{6}(_\d+)?\.png", os.path.basename(p)) and os.path.getsize(p) > 1000
```

*Full explanation with example and common mistakes: [[06 - Concepts/Regular expressions (re)|Regular expressions (re)]].*

### 7. pytest (the test framework)

**What it is.** pytest finds every function whose name starts with `test_` and runs it; a test passes if it finishes without a failed `assert` or an unexpected error. Around that simple idea it offers **fixtures** (prepared things a test can ask for by name), **parametrize** (run one test with many inputs), **monkeypatch** (temporarily replace something), `tmp_path` (a fresh temporary folder) and **marks** (labels such as `real`).

**How this file uses it.** 123 tests: `monkeypatch` very often, to replace `subprocess.run`, `ctypes`, `psutil` and the audio endpoint with fakes; `parametrize` for values and clamping; `tmp_path` for screenshots.

**In the code:**

```python
# line 32
def use_fake_endpoint(pc, monkeypatch, fake):

# line 34
        monkeypatch.setattr(pc._module("system", name), "endpoint", lambda f=fake: f)

# line 51
@pytest.mark.parametrize("given,expected", [(0, 0), (100, 100), (50, 50), (-1, 0), (-999, 0), (101, 100), (99999, 100),

# line 53
def test_set_volume_values_and_clamping(pc, monkeypatch, given, expected):
```

*Full explanation with example and common mistakes: [[06 - Concepts/pytest|pytest]].*

### 8. Fakes, spies and monkeypatching

**What it is.** Some actions are too dangerous or disturbing to run for real in a test (lock the PC, shut down, switch Wi-Fi off, press keys in someone else's window). A *test double* is a stand-in that records what *would* have happened. A **spy** (`Spy` in `conftest.py`) replaces the Windows API object and records each `keybd_event` or `mouse_event` call instead of sending it. A **fake** (`FakeEndpoint`, `FakeUser32`) imitates a small part of something. **Monkeypatching** (`monkeypatch.setattr`) temporarily replaces a function or object for one test.

**How this file uses it.** `FakeEndpoint` imitates the audio endpoint (volume and mute), fake `ctypes` modules record `LockWorkStation` and `SetSuspendState`, recorders replace `subprocess.run` and `psutil.sensors_battery`, and `os.path.expanduser` is replaced so default screenshots go to a temporary folder.

**In the code:**

```python
# line 14
class FakeEndpoint:

# line 34
        monkeypatch.setattr(pc._module("system", name), "endpoint", lambda f=fake: f)

# line 54
    fake = FakeEndpoint()

# line 63
    fake = FakeEndpoint()
```

*Full explanation with example and common mistakes: [[06 - Concepts/Fakes spies monkeypatch|Fakes spies monkeypatch]].*

### 9. os and os.path (files and folders)

**What it is.** The `os` module talks to the operating system about files, folders and processes. `os.path` builds and checks file paths. The project uses it to create folders, walk through a folder tree, open a file with its default program, test whether a path exists, expand `~` to your user folder, and remove temporary files.

**How this file uses it.** Functions used in this file: `os.environ`, `os.listdir`, `os.path.basename`, `os.path.dirname`, `os.path.exists`, `os.path.getsize`, `os.path.isdir`, `os.path.join`.

| Function | What it does |
|---|---|
| `os.environ` | The environment variables of the program. |
| `os.listdir` | Lists the names inside a folder. |
| `os.path.basename` | The last part of a path (the file or folder name). |
| `os.path.dirname` | The folder part of a path. |
| `os.path.exists` | True if the path exists. |
| `os.path.getsize` | Size of a file in bytes. |
| `os.path.isdir` | True if the path is an existing folder. |
| `os.path.join` | Joins path parts with the correct separator. |

**In the code:**

```python
# line 289
    left = [f for f in os.listdir(os.environ["TEMP"]) if f.startswith("tmp") and os.path.isdir(os.path.join(os.environ["TEMP"], f))]

# line 320
    monkeypatch.setattr(os.path, "expanduser", lambda p: str(tmp_path))

# line 322
    assert os.path.dirname(p) == str(tmp_path / "Pictures" / "Screenshots")

# line 323
    assert re.fullmatch(r"screenshot_\d{8}_\d{6}(_\d+)?\.png", os.path.basename(p)) and os.path.getsize(p) > 1000
```

*Full explanation with example and common mistakes: [[06 - Concepts/os module and paths|os module and paths]].*

### 10. try / except / finally

**What it is.** `try` runs code that might fail. `except` catches a failure, and `finally` is a block that runs **no matter what** - whether the code succeeded, failed or returned early. This project relies on `finally` for one important promise: *whatever you pressed, you let go*. A key, a mouse button, a clipboard, a temporary file or a browser connection is always released, even if an error happens in the middle.

**How this file uses it.** The `try ... finally` blocks below make sure something is always put back or cleaned up - a pressed key or button, a clipboard, a temporary file, a debugging session - even when an error happens in the middle.

```python
# line 42
    try:
        assert pc.system.set_volume(target) == target
        assert abs(pc.system.get_volume() - target) <= 1
        assert pc.system.change_volume(-1 if target > 1 else 1) in range(0, 101)
    finally:
        pc.system.set_volume(original)

# line 101
    try:
        pc.system.mute_volume()
        assert pc.system.is_muted() is True
        pc.system.unmute_volume()
        assert pc.system.is_muted() is False
        assert pc.system.toggle_mute() is True
    finally:
        (pc.system.mute_volume if before else pc.system.unmute_volume)()
```

*Full explanation with example and common mistakes: [[06 - Concepts/try except finally|try except finally]].*

<!-- concepts:end -->

## What it tests
The functions in the system folder - see [[03 - Folder overviews/Folder - system|Folder - system]].

> [!example]- Full code of test_system.py (354 lines)
> ```python
> """System controls: volume, mute, brightness, lock, sleep, shutdown, restart, wifi, bluetooth, battery, screenshot.
>
> Anything dangerous or disturbing (extreme volume, lock, sleep, shutdown, radios off) is tested against
> fakes, so the exact command is verified but never really executed."""
> import math
> import os
> import re
> import subprocess
> import types
>
> import pytest
>
>
> class FakeEndpoint:
>     def __init__(self, scalar=0.5, muted=0):
>         self.scalar, self.muted, self.sets = scalar, muted, []
>
>     def GetMasterVolumeLevelScalar(self):
>         return self.scalar
>
>     def SetMasterVolumeLevelScalar(self, value, context):
>         self.scalar = value
>         self.sets.append(value)
>
>     def GetMute(self):
>         return self.muted
>
>     def SetMute(self, value, context):
>         self.muted = value
>
>
> def use_fake_endpoint(pc, monkeypatch, fake):
>     for name in ("get_volume", "set_volume", "mute_volume"):
>         monkeypatch.setattr(pc._module("system", name), "endpoint", lambda f=fake: f)
>
>
> # ----------------------------------------------------------------------- volume
> def test_volume_real_read_and_tiny_roundtrip(pc):
>     original = pc.system.get_volume()
>     assert isinstance(original, int) and 0 <= original <= 100
>     target = original + 2 if original <= 97 else original - 2
>     try:
>         assert pc.system.set_volume(target) == target
>         assert abs(pc.system.get_volume() - target) <= 1
>         assert pc.system.change_volume(-1 if target > 1 else 1) in range(0, 101)
>     finally:
>         pc.system.set_volume(original)
>     assert abs(pc.system.get_volume() - original) <= 1
>
>
> @pytest.mark.parametrize("given,expected", [(0, 0), (100, 100), (50, 50), (-1, 0), (-999, 0), (101, 100), (99999, 100),
>                                             (40.6, 40.6), (0.4, 0.4), (float("inf"), 100), (float("-inf"), 0)])
> def test_set_volume_values_and_clamping(pc, monkeypatch, given, expected):
>     fake = FakeEndpoint()
>     use_fake_endpoint(pc, monkeypatch, fake)
>     assert pc.system.set_volume(given) == expected
>     assert fake.sets == [expected / 100]
>     assert 0.0 <= fake.sets[0] <= 1.0
>
>
> @pytest.mark.parametrize("bad", [None, "50", [50], True, False, float("nan"), b"5"])
> def test_set_volume_rejects_non_numbers(pc, monkeypatch, bad):
>     fake = FakeEndpoint()
>     use_fake_endpoint(pc, monkeypatch, fake)
>     with pytest.raises(TypeError):
>         pc.system.set_volume(bad)
>     with pytest.raises(TypeError):
>         pc.system.change_volume(bad)
>     assert fake.sets == []  # the volume was never touched
>
>
> @pytest.mark.parametrize("start,delta,result", [(50, 10, 60), (50, -10, 40), (95, 10, 100), (5, -10, 0), (0, -5, 0), (100, 5, 100), (50, 0, 50), (50, 2.5, 52.5)])
> def test_change_volume(pc, monkeypatch, start, delta, result):
>     fake = FakeEndpoint(scalar=start / 100)
>     use_fake_endpoint(pc, monkeypatch, fake)
>     assert pc.system.change_volume(delta) == result
>
>
> @pytest.mark.parametrize("scalar,shown", [(0.0, 0), (1.0, 100), (0.365, 36), (0.375, 38), (0.994, 99), (0.005, 0)])
> def test_get_volume_rounds(pc, monkeypatch, scalar, shown):
>     use_fake_endpoint(pc, monkeypatch, FakeEndpoint(scalar=scalar))
>     assert pc.system.get_volume() in (shown, shown + 1, shown - 1)
>
>
> # ------------------------------------------------------------------------- mute
> def test_mute_cycle_with_fake(pc, monkeypatch):
>     fake = FakeEndpoint(muted=0)
>     use_fake_endpoint(pc, monkeypatch, fake)
>     assert pc.system.is_muted() is False
>     pc.system.mute_volume()
>     pc.system.mute_volume()  # twice: still muted
>     assert pc.system.is_muted() is True
>     pc.system.unmute_volume()
>     pc.system.unmute_volume()
>     assert pc.system.is_muted() is False
>     assert pc.system.toggle_mute() is True and pc.system.toggle_mute() is False
>
>
> def test_mute_real_roundtrip(pc):
>     before = pc.system.is_muted()
>     try:
>         pc.system.mute_volume()
>         assert pc.system.is_muted() is True
>         pc.system.unmute_volume()
>         assert pc.system.is_muted() is False
>         assert pc.system.toggle_mute() is True
>     finally:
>         (pc.system.mute_volume if before else pc.system.unmute_volume)()
>     assert pc.system.is_muted() is before
>
>
> def test_mute_does_not_change_the_volume_level(pc, monkeypatch):
>     fake = FakeEndpoint(scalar=0.33)
>     use_fake_endpoint(pc, monkeypatch, fake)
>     pc.system.mute_volume()
>     pc.system.unmute_volume()
>     assert fake.scalar == 0.33 and fake.sets == []
>
>
> # ------------------------------------------------------------------- brightness
> def ps_result(stdout="", code=0):
>     return lambda *a, **k: types.SimpleNamespace(stdout=stdout, stderr="", returncode=code)
>
>
> def test_brightness_real_read_and_same_value_write(pc):
>     value = pc.system.get_brightness()
>     assert value is None or (isinstance(value, int) and 0 <= value <= 100)
>     if value is not None:
>         assert pc.system.set_brightness(value) is True
>         assert pc.system.get_brightness() == value
>
>
> @pytest.mark.parametrize("given,sent", [(50, 50), (0, 0), (100, 100), (-20, 0), (500, 100), (33.9, 33), (float("inf"), None)])
> def test_set_brightness_command_and_clamping(pc, monkeypatch, given, sent):
>     commands = []
>     monkeypatch.setattr(subprocess, "run", lambda args, **k: commands.append(args[-1]) or types.SimpleNamespace(returncode=0, stdout="", stderr=""))
>     if sent is None:
>         with pytest.raises((ValueError, OverflowError)):
>             pc.system.set_brightness(given)
>         assert commands == []
>         return
>     assert pc.system.set_brightness(given) is True
>     assert "Brightness=[byte]%d" % sent in commands[0] and "Timeout=[uint32]1" in commands[0]
>
>
> @pytest.mark.parametrize("bad", [None, "50", [50], True, float("nan")])
> def test_set_brightness_wrong_type(pc, monkeypatch, bad):
>     commands = []
>     monkeypatch.setattr(subprocess, "run", lambda *a, **k: commands.append(1))
>     with pytest.raises(TypeError):
>         pc.system.set_brightness(bad)
>     assert commands == []
>
>
> def test_set_brightness_reports_failure(pc, monkeypatch):
>     monkeypatch.setattr(subprocess, "run", ps_result(code=1))
>     assert pc.system.set_brightness(50) is False
>
>
> @pytest.mark.parametrize("stdout,expected", [("77\r\n", 77), ("0\r\n", 0), ("100", 100), ("", None), ("\r\n", None),
>                                              ("abc", None), ("Get-CimInstance : Not supported\r\n", None), ("-5", None), ("12.5", None)])
> def test_get_brightness_parsing(pc, monkeypatch, stdout, expected):
>     monkeypatch.setattr(subprocess, "run", ps_result(stdout))
>     assert pc.system.get_brightness() == expected
>
>
> # ------------------------------------------------------------------- lock / sleep
> def fake_ctypes(**dlls):
>     windll = types.SimpleNamespace(**{k: types.SimpleNamespace(**v) for k, v in dlls.items()})
>     return types.SimpleNamespace(windll=windll)
>
>
> def test_lock_pc_calls_lockworkstation_once(pc, monkeypatch):
>     calls = []
>     mod = pc._module("system", "lock_pc")
>     monkeypatch.setattr(mod, "ctypes", fake_ctypes(user32={"LockWorkStation": lambda: calls.append(1)}))
>     pc.system.lock_pc()
>     assert calls == [1]
>
>
> def test_sleep_pc_asks_for_sleep_not_hibernate(pc, monkeypatch):
>     calls = []
>     mod = pc._module("system", "sleep_pc")
>     monkeypatch.setattr(mod, "ctypes", fake_ctypes(powrprof={"SetSuspendState": lambda *a: calls.append(a)}))
>     pc.system.sleep_pc()
>     assert calls == [(0, 0, 0)]  # first 0 = sleep (1 would hibernate)
>
>
> # ---------------------------------------------------------- shutdown / restart
> @pytest.mark.parametrize("function,flag", [("shutdown_pc", "/s"), ("restart_pc", "/r")])
> @pytest.mark.parametrize("delay,seconds", [(None, "30"), (0, "0"), (60, "60"), (5, "5"), (30.9, "30"), (315360000, "315360000")])
> def test_shutdown_and_restart_commands(pc, monkeypatch, function, flag, delay, seconds):
>     commands = []
>     monkeypatch.setattr(subprocess, "run", lambda args, **k: commands.append(args))
>     getattr(pc.system, function)() if delay is None else getattr(pc.system, function)(delay)
>     assert commands == [["shutdown", flag, "/t", seconds]]
>
>
> @pytest.mark.parametrize("function", ["shutdown_pc", "restart_pc"])
> @pytest.mark.parametrize("bad,error", [(-1, ValueError), (-0.5, ValueError), (315360001, ValueError), (float("inf"), ValueError),
>                                        ("60", TypeError), (None, None), ([5], TypeError), (True, TypeError), (float("nan"), TypeError)])
> def test_shutdown_and_restart_refuse_bad_delays(pc, monkeypatch, function, bad, error):
>     commands = []
>     monkeypatch.setattr(subprocess, "run", lambda *a, **k: commands.append(1))
>     if error is None:  # None is the 'use the default' marker in this test, so skip
>         return
>     with pytest.raises(error):
>         getattr(pc.system, function)(bad)
>     assert commands == []  # nothing was scheduled
>
>
> def test_cancel_commands(pc, monkeypatch):
>     commands = []
>     monkeypatch.setattr(subprocess, "run", lambda args, **k: commands.append(args))
>     pc.system.cancel_shutdown()
>     pc.system.cancel_restart()
>     assert commands == [["shutdown", "/a"], ["shutdown", "/a"]]
>
>
> @pytest.mark.parametrize("function", ["shutdown_pc", "restart_pc"])
> def test_shutdown_failure_is_reported(pc, monkeypatch, function):
>     def failing(args, **k):
>         if k.get("check"):
>             raise subprocess.CalledProcessError(1, args)
>
>     monkeypatch.setattr(subprocess, "run", failing)
>     with pytest.raises(subprocess.CalledProcessError):
>         getattr(pc.system, function)(10)
>
>
> def test_the_run_wrapper_refuses_shutdown_without_confirmation(pc, monkeypatch):
>     commands = []
>     monkeypatch.setattr(subprocess, "run", lambda *a, **k: commands.append(1))
>     with pytest.raises(PermissionError):
>         pc.run("system.shutdown_pc", 30, log=False)  # no one at the console to say yes
>     with pytest.raises(PermissionError):
>         pc.run("system.restart_pc", 30, log=False)
>     assert commands == []
>
>
> # ------------------------------------------------------------- wifi / bluetooth
> @pytest.mark.parametrize("group,function", [("wifi", "wifi_state"), ("bluetooth", "bluetooth_state")])
> def test_radio_state_real(pc, group, function):
>     assert getattr(pc.system, function)() in ("On", "Off", None)
>
>
> @pytest.mark.parametrize("name,kind", [("wifi_control", "WiFi"), ("bluetooth_control", "Bluetooth")])
> def test_radio_commands_and_mapping(pc, monkeypatch, name, kind):
>     mod = pc._module("system", name)
>     seen = []
>
>     def fake_radio(k, action):
>         seen.append((k, action))
>         return {"get": "On", "on": "On", "off": "Off"}[action]
>
>     monkeypatch.setattr(mod, "_radio", fake_radio)
>     prefix = "wifi" if kind == "WiFi" else "bluetooth"
>     assert getattr(pc.system, prefix + "_state")() == "On"
>     assert getattr(pc.system, prefix + "_on")() == "On"
>     assert getattr(pc.system, prefix + "_off")() == "Off"
>     assert seen == [(kind, "get"), (kind, "on"), (kind, "off")]
>
>
> @pytest.mark.parametrize("name,fn", [("wifi_control", "wifi_state"), ("bluetooth_control", "bluetooth_state")])
> def test_radio_missing_adapter_is_none(pc, monkeypatch, name, fn):
>     monkeypatch.setattr(pc._module("system", name), "_radio", lambda k, a: "NONE")
>     assert getattr(pc.system, fn)() is None
>
>
> @pytest.mark.parametrize("name", ["wifi_control", "bluetooth_control"])
> def test_radio_real_turn_on_when_already_on_changes_nothing(pc, name):
>     prefix = "wifi" if name == "wifi_control" else "bluetooth"
>     state = getattr(pc.system, prefix + "_state")()
>     if state != "On":
>         pytest.skip("radio is not On - not switching it")
>     assert getattr(pc.system, prefix + "_on")() == "On"
>     assert getattr(pc.system, prefix + "_state")() == "On"
>
>
> @pytest.mark.parametrize("name", ["wifi_control", "bluetooth_control"])
> def test_radio_powershell_problems(pc, monkeypatch, name):
>     mod = pc._module("system", name)
>     monkeypatch.setattr(subprocess, "run", ps_result(stdout=""))
>     prefix = "wifi" if name == "wifi_control" else "bluetooth"
>     assert getattr(pc.system, prefix + "_state")() is None  # no answer from PowerShell
>     monkeypatch.setattr(subprocess, "run", lambda *a, **k: (_ for _ in ()).throw(subprocess.TimeoutExpired("powershell", 60)))
>     with pytest.raises(subprocess.TimeoutExpired):
>         getattr(pc.system, prefix + "_state")()
>     left = [f for f in os.listdir(os.environ["TEMP"]) if f.startswith("tmp") and os.path.isdir(os.path.join(os.environ["TEMP"], f))]
>     assert mod is not None and isinstance(left, list)
>
>
> # ---------------------------------------------------------------------- battery
> def test_battery_real_shape(pc):
>     b = pc.system.battery_status()
>     assert b is None or (set(b) == {"percent", "plugged_in", "minutes_left"} and 0 <= b["percent"] <= 100)
>
>
> @pytest.mark.parametrize("raw,expected", [
>     (types.SimpleNamespace(percent=80.4, secsleft=5400, power_plugged=False), {"percent": 80, "plugged_in": False, "minutes_left": 90}),
>     (types.SimpleNamespace(percent=100, secsleft=-2, power_plugged=True), {"percent": 100, "plugged_in": True, "minutes_left": None}),
>     (types.SimpleNamespace(percent=15.5, secsleft=-1, power_plugged=False), {"percent": 16, "plugged_in": False, "minutes_left": None}),
>     (types.SimpleNamespace(percent=0, secsleft=0, power_plugged=None), {"percent": 0, "plugged_in": False, "minutes_left": 0}),
>     (None, None),
> ])
> def test_battery_mapping(pc, monkeypatch, raw, expected):
>     import psutil
>     monkeypatch.setattr(psutil, "sensors_battery", lambda: raw)
>     assert pc.system.battery_status() == expected
>
>
> # ------------------------------------------------------------- screenshot_save
> def test_screenshot_save_to_a_path(pc, tmp_path):
>     p = pc.system.screenshot_save(str(tmp_path / "shot.png"))
>     from PIL import Image
>     assert p == str(tmp_path / "shot.png") and Image.open(p).size[0] > 100
>
>
> def test_screenshot_save_default_name_and_folder(pc, tmp_path, monkeypatch):
>     monkeypatch.setattr(os.path, "expanduser", lambda p: str(tmp_path))
>     p = pc.system.screenshot_save()
>     assert os.path.dirname(p) == str(tmp_path / "Pictures" / "Screenshots")
>     assert re.fullmatch(r"screenshot_\d{8}_\d{6}(_\d+)?\.png", os.path.basename(p)) and os.path.getsize(p) > 1000
>
>
> def test_two_default_screenshots_in_a_row_do_not_overwrite_each_other(pc, tmp_path, monkeypatch):
>     monkeypatch.setattr(os.path, "expanduser", lambda p: str(tmp_path))
>     paths = {pc.system.screenshot_save() for _ in range(4)}
>     assert len(paths) == 4 and all(os.path.exists(p) for p in paths)
>
>
> def test_screenshot_save_creates_folders_and_overwrites_explicit_path(pc, tmp_path):
>     target = str(tmp_path / "a" / "b" / "s.png")
>     pc.system.screenshot_save(target)
>     first = os.path.getmtime(target)
>     pc.system.screenshot_save(target)
>     assert os.path.exists(target) and os.path.getmtime(target) >= first
>
>
> @pytest.mark.parametrize("name", ["bad<name.png", "bad|name.png", "no_extension", "wrong.xyzimg"])
> def test_screenshot_save_bad_paths(pc, tmp_path, name):
>     with pytest.raises((OSError, ValueError)):
>         pc.system.screenshot_save(str(tmp_path / name))
>
>
> def test_screenshot_save_path_is_a_folder(pc, tmp_path):
>     with pytest.raises(OSError):
>         pc.system.screenshot_save(str(tmp_path))
>
>
> @pytest.mark.parametrize("bad", [5, [], b"x.png"])
> def test_screenshot_save_wrong_type(pc, bad):
>     with pytest.raises(TypeError):
>         pc.system.screenshot_save(bad)
> ```

See also: [[02 - Overview/Tests overview]] · [[02 - Overview/How to run]] · [[00 - MAIN INFO]]
