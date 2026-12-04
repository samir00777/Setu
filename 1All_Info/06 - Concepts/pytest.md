---
title: "pytest (the test framework)"
aliases:
  - "pytest (the test framework)"
  - "pytest"
type: "concept"
kind: "Third-party library"
used-in-files: 14
tags:
  - "voice-pc-assistant"
  - "concept"
---
# pytest (the test framework)

> pytest finds every function whose name starts with `test_` and runs it; a test passes if it finishes without a failed `assert` or an unexpected error.

*Third-party library* · used by **14** files of this project · [[06 - Concepts/Concepts index|all concepts]] · Home: [[00 - MAIN INFO]]

## What it is
pytest finds every function whose name starts with `test_` and runs it; a test passes if it finishes without a failed `assert` or an unexpected error. Around that simple idea it offers **fixtures** (prepared things a test can ask for by name), **parametrize** (run one test with many inputs), **monkeypatch** (temporarily replace something), `tmp_path` (a fresh temporary folder) and **marks** (labels such as `real`).

**Fixture.** A function decorated with `@pytest.fixture` whose result is passed to any test that has a parameter with its name. The project's shared fixtures live in `tests/conftest.py`: `pc`, `opened`, `tk_app`, `lab`, `clipboard_guard`.

**Scope.** `scope="session"` or `"module"` creates the thing once and reuses it (the shared test window).

**`pytest.raises(ValueError)`** passes only if the code inside raises that error: this is how every error case is tested.

**`parametrize`.** `@pytest.mark.parametrize("x", [1, 2, 3])` runs the test three times. That is why the test tables show *cases*.

**Mark `real`.** Tests that touch real windows, apps or the browser carry `@pytest.mark.real`, and `pytest -m "not real"` skips them.

## A small example
```python
import pytest

def add(a, b):
    return a + b

@pytest.mark.parametrize("a,b,total", [(1, 2, 3), (0, 0, 0), (-1, 1, 0)])
def test_add(a, b, total):
    assert add(a, b) == total

def test_bad_input():
    with pytest.raises(TypeError):
        add("a", 1)
```

## Common mistakes and limits
- Tests that use the real desktop fail if you touch the mouse or keyboard while they run.

## How this project uses it
| File | How it uses it |
|---|---|
| [[tests/conftest\|conftest.py]] | Defines the shared fixtures with `@pytest.fixture`: `pc` (session scope), `opened`, `tk_app`, `_lab_window` (session scope) and `lab` (reset before each test), and `clipboard_guard`. |
| [[tests/test_apps\|test_apps.py]] | 143 tests: heavy use of `monkeypatch` to fake PowerShell output, `psutil` and `os.startfile`; `tmp_path` for files; `pytest.skip` when another `ping` is already running. |
| [[tests/test_browser\|test_browser.py]] | 76 tests: module-scoped fixtures start and stop one real browser; `@pytest.mark.real` (through `pytestmark`) marks the whole file; `pytest.raises` is used for the many error cases; the tests skip themselves if port 9222 is already in use. |
| [[tests/test_clipboard\|test_clipboard.py]] | 47 tests: `clipboard_guard` saves and restores your clipboard around each test; `parametrize` for the many texts; the `lab` window is used for copy and paste. |
| [[tests/test_control\|test_control.py]] | 97 tests: `monkeypatch` for fake input and fake `user32`; `tmp_path` for log files; the helper `fresh` (a new copy of each control file) and the fixtures `log` and `safe`; `pytest.raises` for the errors. |
| [[tests/test_files\|test_files.py]] | 97 tests: `tmp_path` (a fresh temporary folder for every test) holds every file the tests create; `parametrize` for odd names and texts; `pytest.raises` for the error cases. |
| [[tests/test_keyboard\|test_keyboard.py]] | 112 tests: `parametrize` for texts, key names and bad values; `pytest.raises` for every error; the `lab` window, the `Spy` and `clipboard_guard` fixtures from `conftest.py`. |
| [[tests/test_mouse\|test_mouse.py]] | 72 tests: `parametrize` for bad numbers and buttons, `pytest.raises` for every error case, `monkeypatch` to make the drag fail halfway, and the shared `lab` window and `Spy` from `conftest.py`. |
| [[tests/test_open_app\|test_open_app.py]] | 120 tests: `@pytest.mark.parametrize` runs the same test with many inputs (bad types, empty names, web addresses, name variants, special characters); `pytest.raises` checks every error; `monkeypatch` swaps the window and app functions for ... |
| [[tests/test_pc_control\|test_pc_control.py]] | 34 tests: project-wide rules checked with `ast`, the registry and `run()` with `monkeypatch`/`tmp_path`, and two `@pytest.mark.real` end-to-end chains. |
| [[tests/test_screen\|test_screen.py]] | 96 tests: `parametrize` over regions, thresholds and queries; `tmp_path` for saved screenshots and template images; `pytest.raises` for every error; the `lab` window draws the known picture. |
| [[tests/test_system\|test_system.py]] | 123 tests: `monkeypatch` very often, to replace `subprocess.run`, `ctypes`, `psutil` and the audio endpoint with fakes; `parametrize` for values and clamping; `tmp_path` for screenshots. |
| [[tests/test_ui_control\|test_ui_control.py]] | 56 tests: a module-scoped fixture starts one real Windows Forms window for all tests; a second fixture resets it before each test; `parametrize` and `pytest.raises` for the cases and errors. |
| [[tests/test_window\|test_window.py]] | 83 tests: `parametrize` over state sequences, titles and sizes; `pytest.raises` for errors; the `tk_app` fixture supplies the real windows. |

## Related concepts
[[06 - Concepts/Fakes spies monkeypatch|Fakes, spies and monkeypatching]] · [[06 - Concepts/tkinter|tkinter (the test windows)]] · [[06 - Concepts/Input validation|Input validation]]

## Where to learn more
pytest documentation: fixtures, parametrize, monkeypatch. (Search for that name; the official documentation is the reference.)
