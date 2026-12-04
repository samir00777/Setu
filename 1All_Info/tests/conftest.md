---
title: "conftest.py"
aliases:
  - "conftest.py"
  - "conftest"
type: "test-file"
path: "tests/conftest.py"
source: "C:\\Users\\samir\\OneDrive\\Desktop\\BBT\\Voice-Controlled PC Assistant\\tests\\conftest.py"
lines: 176
tests: 0
covers: "shared tools"
concepts:
  - "[[06 - Concepts/subprocess]]"
  - "[[06 - Concepts/Power commands]]"
  - "[[06 - Concepts/Mouse events]]"
  - "[[06 - Concepts/Keyboard events]]"
  - "[[06 - Concepts/threading]]"
  - "[[06 - Concepts/webbrowser]]"
  - "[[06 - Concepts/pytest]]"
  - "[[06 - Concepts/Fakes spies monkeypatch]]"
  - "[[06 - Concepts/tkinter]]"
  - "[[06 - Concepts/Windows API]]"
  - "[[06 - Concepts/ctypes]]"
  - "[[06 - Concepts/os module and paths]]"
  - "[[06 - Concepts/time - pausing and polling]]"
tags:
  - "voice-pc-assistant"
  - "tests"
---
# conftest.py

> The shared test toolkit. Fixtures: `pc` (the connecting file), `opened` (replaces webbrowser.open so tests never open a real browser and record the addresses), `tk_app` (starts small real windows in their own process), `lab` (one real window with a text box and a canvas that records every mouse event it receives, brought to the front with retries) and `clipboard_guard` (restores your clipboard). `Spy` stands in for the Windows API and records the exact events that would be sent without sending them; `key_is_down` checks that no key or mouse button is left pressed.

The shared toolkit used by every test file. It has no tests of its own.

## What it covers
The shared test toolkit. Fixtures: `pc` (the connecting file), `opened` (replaces webbrowser.open so tests never open a real browser and record the addresses), `tk_app` (starts small real windows in their own process), `lab` (one real window with a text box and a canvas that records every mouse event it receives, brought to the front with retries) and `clipboard_guard` (restores your clipboard). `Spy` stands in for the Windows API and records the exact events that would be sent without sending them; `key_is_down` checks that no key or mouse button is left pressed.

## Fixtures and helpers
| Name | What it is |
|---|---|
| `pc` | - |
| `opened` | Replaces the real browser opener. Returns the list of addresses that were 'opened'. |
| `tk_app` | Start a small empty window in its own process. Usage: tk_app('UNIQUE TITLE'). |
| `_lab_window` | ONE real window for the whole test run (Tk cannot reliably be started again and again). |
| `lab` | The shared test window, reset to empty before each test. |
| `clipboard_guard` | - |

<!-- concepts:start -->
## Concepts explained

> [!info] What this section is
> It explains, in plain language, every tool, library and Windows idea this file relies on. For each one you get **what it is**, then **exactly how this file uses it**, with the real lines of code. Longer versions with examples and common mistakes are in the concept notes (folder `06 - Concepts`).

**In this file:** [[06 - Concepts/subprocess|subprocess]] · [[06 - Concepts/Power commands|Power commands: lock, sleep, shutdown, restart]] · [[06 - Concepts/Mouse events|Mouse events (mouse_event)]] · [[06 - Concepts/Keyboard events|Keyboard events (keybd_event and virtual-key codes)]] · [[06 - Concepts/threading|threading]] · [[06 - Concepts/webbrowser|webbrowser]] · [[06 - Concepts/pytest|pytest (the test framework)]] · [[06 - Concepts/Fakes spies monkeypatch|Fakes, spies and monkeypatching]] · [[06 - Concepts/tkinter|tkinter (the test windows)]] · [[06 - Concepts/Windows API|The Windows API (user32, kernel32, gdi32 ...)]] · [[06 - Concepts/ctypes|ctypes (calling Windows from Python)]] · [[06 - Concepts/os module and paths|os and os.path (files and folders)]] · [[06 - Concepts/time - pausing and polling|time: pausing and polling]]

### 1. subprocess

**What it is.** `subprocess` is the Python module for starting another program from your own program. Python launches the other program as a separate *process*, can wait for it to finish, and can collect what it printed (its *standard output*), what it complained about (its *standard error*) and a number saying how it ended (its *exit code*). It is how a Python file can use tools that Python itself does not have, such as Windows PowerShell or `shutdown.exe`.

**How this file uses it.** The `tk_app` fixture starts a small test window in its **own process**: `subprocess.Popen([sys.executable, "-c", code])`, where `sys.executable` is the running Python and `code` is a few lines that open a window. After the test the fixture kills any process that is still alive.

**The call on line 36, explained** (`subprocess.Popen`):

| Part of the command | Meaning |
|---|---|
| `subprocess.Popen` | starts the program and does **not** wait for it |

*Full explanation with example and common mistakes: [[06 - Concepts/subprocess|subprocess]].*

### 2. Power commands: lock, sleep, shutdown, restart

**What it is.** Four different Windows mechanisms are used. **Lock:** `user32.LockWorkStation()`. **Sleep:** `powrprof.SetSuspendState(0, 0, 0)` (the first 0 means sleep; a 1 would hibernate). **Shutdown and restart:** the program `shutdown.exe`, started with `subprocess`: `shutdown /s /t 60` (shut down in 60 seconds), `shutdown /r /t 60` (restart), and `shutdown /a` (abort a scheduled shutdown).

**How this file uses it.** The `Spy` class lists `LockWorkStation` among the calls it records instead of performing, so a test can never really lock the PC.

**In the code:**

```python
# line 57
    def __init__(self, record=("keybd_event", "mouse_event", "LockWorkStation")):
```

*Full explanation with example and common mistakes: [[06 - Concepts/Power commands|Power commands]].*

### 3. Mouse events (mouse_event)

**What it is.** `mouse_event` tells Windows that something happened with the mouse: a button went down, a button went up, or the wheel turned. Windows delivers it to the window under the cursor exactly like a real mouse, so the target program cannot tell the difference. A click is two events (down, then up); a drag is down, movement, up; a scroll is one wheel event. The cursor itself is moved separately with `SetCursorPos`.

**How this file uses it.** The shared test window (`lab`) records every mouse event it receives (`<ButtonPress-1>`, `<MouseWheel>`, ...). After each test, a cleanup step checks that no mouse button is still pressed and, if one is, releases it with `mouse_event` so one failing test cannot disturb the next.

**In the code:**

```python
# line 57
    def __init__(self, record=("keybd_event", "mouse_event", "LockWorkStation")):

# line 168
            ctypes.windll.user32.mouse_event({0x01: 4, 0x02: 0x10, 0x04: 0x40}.get(vk, 0), 0, 0, 0, 0)
```

*Full explanation with example and common mistakes: [[06 - Concepts/Mouse events|Mouse events]].*

### 4. Keyboard events (keybd_event and virtual-key codes)

**What it is.** `keybd_event(vk, scan, flags, extra)` tells Windows that a keyboard key went down or up. The key is named by a **virtual-key code** - a number such as `0x0D` for Enter, `0x1B` for Esc or `0x74` for F5. Letters use the code of the capital letter (`A` is `0x41`), digits use their ASCII code. Windows delivers the event to the window that has the keyboard focus, so the target program sees a real key press.

**How this file uses it.** `key_is_down(vk)` asks `GetAsyncKeyState` whether a key is physically down. After every test, the shared `lab` fixture checks that Shift, Ctrl and Alt were not left pressed and releases them if they were. The `Spy` class records `keybd_event` calls without sending them.

**In the code:**

```python
# line 57
    def __init__(self, record=("keybd_event", "mouse_event", "LockWorkStation")):

# line 167
            ctypes.windll.user32.keybd_event(vk, 0, 2, 0)
```

*Full explanation with example and common mistakes: [[06 - Concepts/Keyboard events|Keyboard events]].*

### 5. threading

**What it is.** A *thread* is a second line of execution inside the same program. `threading` lets one part of the program wait or listen while the rest keeps working. This project uses it in two places: the **kill switch** listens for a global hotkey in the background, and the **action log** uses a **lock** so that several threads writing at once do not mix their lines.

**How this file uses it.** The shared window's `run(function, ...)` helper runs an assistant action in a worker thread while the main thread keeps pumping the window's events, like a real program would.

**In the code:**

```python
# line 138
        thread = threading.Thread(target=work)
```

*Full explanation with example and common mistakes: [[06 - Concepts/threading|threading]].*

### 6. webbrowser

**What it is.** `webbrowser.open(url)` asks Windows to open an address in your **default browser**, in a new tab or window, and returns `True` if it could. The program gets no control over the page afterwards - it only opens it. That is why `open_url` and `open_default_browser` are the simple, last-step way to show a website, while the `browser` folder (Playwright) is used when the assistant must click and type on the page.

**How this file uses it.** The `opened` fixture replaces `webbrowser.open` with a function that records the address, so no test ever opens a real browser.

*Full explanation with example and common mistakes: [[06 - Concepts/webbrowser|webbrowser]].*

### 7. pytest (the test framework)

**What it is.** pytest finds every function whose name starts with `test_` and runs it; a test passes if it finishes without a failed `assert` or an unexpected error. Around that simple idea it offers **fixtures** (prepared things a test can ask for by name), **parametrize** (run one test with many inputs), **monkeypatch** (temporarily replace something), `tmp_path` (a fresh temporary folder) and **marks** (labels such as `real`).

**How this file uses it.** Defines the shared fixtures with `@pytest.fixture`: `pc` (session scope), `opened`, `tk_app`, `_lab_window` (session scope) and `lab` (reset before each test), and `clipboard_guard`. Because the file is named `conftest.py`, pytest loads it automatically for every test file.

**In the code:**

```python
# line 15
@pytest.fixture(scope="session")

# line 20
@pytest.fixture

# line 21
def opened(monkeypatch):

# line 25
    monkeypatch.setattr(webbrowser, "open", lambda url, *a, **k: urls.append(url) or True)
```

*Full explanation with example and common mistakes: [[06 - Concepts/pytest|pytest]].*

### 8. Fakes, spies and monkeypatching

**What it is.** Some actions are too dangerous or disturbing to run for real in a test (lock the PC, shut down, switch Wi-Fi off, press keys in someone else's window). A *test double* is a stand-in that records what *would* have happened. A **spy** (`Spy` in `conftest.py`) replaces the Windows API object and records each `keybd_event` or `mouse_event` call instead of sending it. A **fake** (`FakeEndpoint`, `FakeUser32`) imitates a small part of something. **Monkeypatching** (`monkeypatch.setattr`) temporarily replaces a function or object for one test.

**How this file uses it.** Defines the `Spy` class: it stands in for a module's `user32` object, **records** each call to `keybd_event`, `mouse_event` or `LockWorkStation` as a tuple and does **not** forward it; every other attribute goes to the real `user32`. Tests put it in place and read `spy.calls`.

**In the code:**

```python
# line 25
    monkeypatch.setattr(webbrowser, "open", lambda url, *a, **k: urls.append(url) or True)

# line 53
class Spy:
```

*Full explanation with example and common mistakes: [[06 - Concepts/Fakes spies monkeypatch|Fakes spies monkeypatch]].*

### 9. tkinter (the test windows)

**What it is.** `tkinter` is Python's built-in toolkit for simple windows. The tests use it to create a **real window** with a text box and a drawing area (`Canvas`) that records every mouse event it receives. That lets a test prove that `pc.mouse.click(...)` really produced a press and a release at the right spot, or that `pc.keyboard.type_text(...)` really typed the text.

**How this file uses it.** The `_lab_window` fixture creates **one** `tkinter` window for the whole test run (a text `Entry`, a `Text` area and a `Canvas` whose mouse events are recorded). It brings the window to the front with retries and checks that it really has the focus, because anything else on the PC can steal it. A `pump()` function calls `root.update()` in a loop instead of `mainloop()`.

**In the code:**

```python
# line 35
        code = "import tkinter as tk; r = tk.Tk(); r.title(%r); r.geometry(%r); r.mainloop()" % (title, geometry)

# line 75
    import tkinter as tk

# line 77
    root = tk.Tk()

# line 82
    entry = tk.Entry(root, width=50)
```

*Full explanation with example and common mistakes: [[06 - Concepts/tkinter|tkinter]].*

### 10. The Windows API (user32, kernel32, gdi32 ...)

**What it is.** The *Windows API* (also called Win32) is the set of thousands of functions Windows offers to programs: open windows, read keys, draw pixels, query processes, change power state. They live in system libraries. This project calls only the handful it needs, always through `ctypes`, and every call is explained in the table of each file.

**How this file uses it.** This file calls the Windows functions listed below (libraries: `user32`). Each call goes through `ctypes`; the table says what every function does.

| Windows function | Library | What it does |
|---|---|---|
| `GetAsyncKeyState` | user32 | Reads whether a key or mouse button is physically down right now (used by tests to check nothing is left pressed). |
| `keybd_event` | user32 | Sends a keyboard event: arguments are the virtual-key code, a scan code (0), flags (0x0001 extended key, 0x0002 key up) and extra info (0). |
| `mouse_event` | user32 | Sends a mouse event: button down/up or wheel turn. The first argument is the flag (0x0002 left down, 0x0004 left up, 0x0800 wheel ...). |

*Full explanation with example and common mistakes: [[06 - Concepts/Windows API|Windows API]].*

### 11. ctypes (calling Windows from Python)

**What it is.** `ctypes` lets Python call functions that live in Windows' own system libraries (DLL files such as `user32.dll`) without installing anything. `ctypes.windll.user32` loads `user32.dll`; after that `user32.SetCursorPos(100, 200)` is an ordinary-looking Python call that moves the real cursor. This is how the mouse, keyboard, window, clipboard and screen files work.

**How this file uses it.** The file loads `user32` with `ctypes.windll` and calls its functions like Python functions.

**In the code:**

```python
# line 59
        self._real = ctypes.windll.user32

# line 69
    return bool(ctypes.windll.user32.GetAsyncKeyState(vk) & 0x8000)

# line 167
            ctypes.windll.user32.keybd_event(vk, 0, 2, 0)

# line 168
            ctypes.windll.user32.mouse_event({0x01: 4, 0x02: 0x10, 0x04: 0x40}.get(vk, 0), 0, 0, 0, 0)
```

*Full explanation with example and common mistakes: [[06 - Concepts/ctypes|ctypes]].*

### 12. os and os.path (files and folders)

**What it is.** The `os` module talks to the operating system about files, folders and processes. `os.path` builds and checks file paths. The project uses it to create folders, walk through a folder tree, open a file with its default program, test whether a path exists, expand `~` to your user folder, and remove temporary files.

**How this file uses it.** Functions used in this file: `os.getpid`, `os.path.abspath`, `os.path.dirname`.

| Function | What it does |
|---|---|
| `os.getpid` | The id of the current process. |
| `os.path.abspath` | Turns a path into a full absolute path. |
| `os.path.dirname` | The folder part of a path. |

**In the code:**

```python
# line 8
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# line 78
    title = "PCLAB_%d" % os.getpid()
```

*Full explanation with example and common mistakes: [[06 - Concepts/os module and paths|os module and paths]].*

### 13. time: pausing and polling

**What it is.** `time.sleep(seconds)` pauses the program, and `time.time()` reads the clock. Together they make two patterns used all over this project: a **short pause** so another program has time to react (for example 0.05 s after moving the cursor), and **polling** - checking something again and again until it is true or a deadline passes (for example waiting for a window to open).

**How this file uses it.** This file uses `time.sleep(...)` pauses so the other program has time to react or so a waiting loop does not use the whole processor; `time.time()` reads the clock to compute a deadline (`end = time.time() + timeout`).

**In the code:**

```python
# line 94
        end = time.time() + seconds

# line 95
        while time.time() < end:

# line 97
            time.sleep(0.01)

# line 142
            time.sleep(0.005)
```

*Full explanation with example and common mistakes: [[06 - Concepts/time - pausing and polling|time - pausing and polling]].*

<!-- concepts:end -->

> [!example]- Full code of conftest.py (176 lines)
> ```python
> """Shared helpers for all tests. Run everything with:  python -B -m pytest"""
> import os
> import subprocess
> import sys
>
> import pytest
>
> ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
> sys.path.insert(0, ROOT)
> sys.dont_write_bytecode = True
>
> import pc_control  # noqa: E402
>
>
> @pytest.fixture(scope="session")
> def pc():
>     return pc_control
>
>
> @pytest.fixture
> def opened(monkeypatch):
>     """Replaces the real browser opener. Returns the list of addresses that were 'opened'."""
>     import webbrowser
>     urls = []
>     monkeypatch.setattr(webbrowser, "open", lambda url, *a, **k: urls.append(url) or True)
>     return urls
>
>
> @pytest.fixture
> def tk_app(pc):
>     """Start a small empty window in its own process. Usage: tk_app('UNIQUE TITLE')."""
>     procs = []
>
>     def make(title, geometry="300x200+60+60", wait=10):
>         code = "import tkinter as tk; r = tk.Tk(); r.title(%r); r.geometry(%r); r.mainloop()" % (title, geometry)
>         proc = subprocess.Popen([sys.executable, "-c", code])
>         procs.append(proc)
>         assert pc.window.wait_for_window(title, timeout=wait), "the test window did not open"
>         return proc
>
>     yield make
>     for proc in procs:
>         if proc.poll() is None:
>             proc.kill()
>
>
> # ---------------------------------------------------------------- test lab
> import ctypes  # noqa: E402
> import time  # noqa: E402
> import types  # noqa: E402
>
>
> class Spy:
>     """Stands in for a module's `user32`: records the calls to the event functions and
>     does NOT forward them (so nothing real is pressed), everything else goes to the real one."""
>
>     def __init__(self, record=("keybd_event", "mouse_event", "LockWorkStation")):
>         self.calls = []
>         self._real = ctypes.windll.user32
>         self._record = record
>
>     def __getattr__(self, name):
>         if name in self._record:
>             return lambda *args: self.calls.append((name,) + args)
>         return getattr(self._real, name)
>
>
> def key_is_down(vk):
>     return bool(ctypes.windll.user32.GetAsyncKeyState(vk) & 0x8000)
>
>
> @pytest.fixture(scope="session")
> def _lab_window(pc):
>     """ONE real window for the whole test run (Tk cannot reliably be started again and again)."""
>     import tkinter as tk
>     pc.screen.get_screen_size()  # makes this process DPI-aware BEFORE the window is created
>     root = tk.Tk()
>     title = "PCLAB_%d" % os.getpid()
>     root.title(title)
>     root.geometry("520x420+80+60")
>     root.attributes("-topmost", True)
>     entry = tk.Entry(root, width=50)
>     entry.pack()
>     text = tk.Text(root, height=6, width=50)
>     text.pack()
>     canvas = tk.Canvas(root, width=400, height=160, bg="white")
>     canvas.pack()
>     events = []
>     for seq in ("<ButtonPress-1>", "<ButtonRelease-1>", "<ButtonPress-2>", "<ButtonRelease-2>",
>                 "<ButtonPress-3>", "<ButtonRelease-3>", "<Double-Button-1>", "<MouseWheel>", "<B1-Motion>"):
>         canvas.bind(seq, lambda e, s=seq: events.append((s, e.x, e.y, getattr(e, "delta", 0))))
>
>     def pump(seconds=0.3):
>         end = time.time() + seconds
>         while time.time() < end:
>             root.update()
>             time.sleep(0.01)
>
>     def centre(widget):
>         widget.update_idletasks()
>         return widget.winfo_rootx() + widget.winfo_width() // 2, widget.winfo_rooty() + widget.winfo_height() // 2
>
>     def focus(widget):
>         """Bring the test window to the front and verify it - retry, because anything else
>         on the PC (a notification, you touching the mouse) can steal the focus."""
>         for attempt in range(8):
>             root.deiconify()
>             root.lift()
>             root.attributes("-topmost", True)
>             pump(0.3)
>             try:
>                 pc.window.focus_window(title)
>             except LookupError:
>                 pump(0.5)
>                 continue
>             pump(0.2)
>             widget.focus_force()
>             pump(0.2)
>             active = pc.window.get_active_window()
>             if active and active["title"] == title:
>                 return
>         raise RuntimeError("could not bring the test window to the front - something keeps taking the focus")
>
>     def names():
>         return [e[0] for e in events]
>
>     def run(function, *args, **kwargs):
>         """Run `function` in a worker thread while this window keeps processing events."""
>         import threading
>         box = {}
>
>         def work():
>             try:
>                 box["result"] = function(*args, **kwargs)
>             except BaseException as error:
>                 box["error"] = error
>
>         thread = threading.Thread(target=work)
>         thread.start()
>         while thread.is_alive():
>             root.update()
>             time.sleep(0.005)
>         if "error" in box:
>             raise box["error"]
>         return box.get("result")
>
>     yield types.SimpleNamespace(root=root, title=title, entry=entry, text=text, canvas=canvas,
>                                 events=events, pump=pump, centre=centre, focus=focus, names=names, run=run)
>     root.destroy()
>
>
> @pytest.fixture
> def lab(_lab_window):
>     """The shared test window, reset to empty before each test."""
>     w = _lab_window
>     w.entry.delete(0, "end")
>     w.text.delete("1.0", "end")
>     w.events.clear()
>     w.canvas.delete("all")
>     w.focus(w.text)
>     w.events.clear()
>     yield w
>     w.pump(0.1)
>     for vk in (0x01, 0x02, 0x04, 0x10, 0x11, 0x12):
>         stuck = key_is_down(vk)
>         if stuck:  # release it so the next test is not affected, then report
>             ctypes.windll.user32.keybd_event(vk, 0, 2, 0)
>             ctypes.windll.user32.mouse_event({0x01: 4, 0x02: 0x10, 0x04: 0x40}.get(vk, 0), 0, 0, 0, 0)
>         assert not stuck, "key or button %#x was left pressed by a test" % vk
>
>
> @pytest.fixture
> def clipboard_guard(pc):
>     saved = pc.clipboard.get_clipboard()
>     yield
>     pc.clipboard.set_clipboard(saved)
> ```

See also: [[02 - Overview/Tests overview]] · [[02 - Overview/How to run]] · [[00 - MAIN INFO]]
