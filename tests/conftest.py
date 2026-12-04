"""Shared helpers for all tests. Run everything with:  python -B -m pytest"""
import os
import subprocess
import sys

import pytest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
sys.dont_write_bytecode = True

import pc_control  # noqa: E402


@pytest.fixture(scope="session")
def pc():
    return pc_control


@pytest.fixture
def opened(monkeypatch):
    """Replaces the real browser opener. Returns the list of addresses that were 'opened'."""
    import webbrowser
    urls = []
    monkeypatch.setattr(webbrowser, "open", lambda url, *a, **k: urls.append(url) or True)
    return urls


@pytest.fixture
def tk_app(pc):
    """Start a small empty window in its own process. Usage: tk_app('UNIQUE TITLE')."""
    procs = []

    def make(title, geometry="300x200+60+60", wait=10):
        code = "import tkinter as tk; r = tk.Tk(); r.title(%r); r.geometry(%r); r.mainloop()" % (title, geometry)
        proc = subprocess.Popen([sys.executable, "-c", code])
        procs.append(proc)
        assert pc.window.wait_for_window(title, timeout=wait), "the test window did not open"
        return proc

    yield make
    for proc in procs:
        if proc.poll() is None:
            proc.kill()


# ---------------------------------------------------------------- test lab
import ctypes  # noqa: E402
import time  # noqa: E402
import types  # noqa: E402


class Spy:
    """Stands in for a module's `user32`: records the calls to the event functions and
    does NOT forward them (so nothing real is pressed), everything else goes to the real one."""

    def __init__(self, record=("keybd_event", "mouse_event", "LockWorkStation")):
        self.calls = []
        self._real = ctypes.windll.user32
        self._record = record

    def __getattr__(self, name):
        if name in self._record:
            return lambda *args: self.calls.append((name,) + args)
        return getattr(self._real, name)


def key_is_down(vk):
    return bool(ctypes.windll.user32.GetAsyncKeyState(vk) & 0x8000)


@pytest.fixture(scope="session")
def _lab_window(pc):
    """ONE real window for the whole test run (Tk cannot reliably be started again and again)."""
    import tkinter as tk
    pc.screen.get_screen_size()  # makes this process DPI-aware BEFORE the window is created
    root = tk.Tk()
    title = "PCLAB_%d" % os.getpid()
    root.title(title)
    root.geometry("520x420+80+60")
    root.attributes("-topmost", True)
    entry = tk.Entry(root, width=50)
    entry.pack()
    text = tk.Text(root, height=6, width=50)
    text.pack()
    canvas = tk.Canvas(root, width=400, height=160, bg="white")
    canvas.pack()
    events = []
    for seq in ("<ButtonPress-1>", "<ButtonRelease-1>", "<ButtonPress-2>", "<ButtonRelease-2>",
                "<ButtonPress-3>", "<ButtonRelease-3>", "<Double-Button-1>", "<MouseWheel>", "<B1-Motion>"):
        canvas.bind(seq, lambda e, s=seq: events.append((s, e.x, e.y, getattr(e, "delta", 0))))

    def pump(seconds=0.3):
        end = time.time() + seconds
        while time.time() < end:
            root.update()
            time.sleep(0.01)

    def centre(widget):
        widget.update_idletasks()
        return widget.winfo_rootx() + widget.winfo_width() // 2, widget.winfo_rooty() + widget.winfo_height() // 2

    def focus(widget):
        """Bring the test window to the front and verify it - retry, because anything else
        on the PC (a notification, you touching the mouse) can steal the focus."""
        for attempt in range(8):
            root.deiconify()
            root.lift()
            root.attributes("-topmost", True)
            pump(0.3)
            try:
                pc.window.focus_window(title)
            except LookupError:
                pump(0.5)
                continue
            pump(0.2)
            widget.focus_force()
            pump(0.2)
            active = pc.window.get_active_window()
            if active and active["title"] == title:
                return
        raise RuntimeError("could not bring the test window to the front - something keeps taking the focus")

    def names():
        return [e[0] for e in events]

    def run(function, *args, **kwargs):
        """Run `function` in a worker thread while this window keeps processing events."""
        import threading
        box = {}

        def work():
            try:
                box["result"] = function(*args, **kwargs)
            except BaseException as error:
                box["error"] = error

        thread = threading.Thread(target=work)
        thread.start()
        while thread.is_alive():
            root.update()
            time.sleep(0.005)
        if "error" in box:
            raise box["error"]
        return box.get("result")

    yield types.SimpleNamespace(root=root, title=title, entry=entry, text=text, canvas=canvas,
                                events=events, pump=pump, centre=centre, focus=focus, names=names, run=run)
    root.destroy()


@pytest.fixture
def lab(_lab_window):
    """The shared test window, reset to empty before each test."""
    w = _lab_window
    w.entry.delete(0, "end")
    w.text.delete("1.0", "end")
    w.events.clear()
    w.canvas.delete("all")
    w.focus(w.text)
    w.events.clear()
    yield w
    w.pump(0.1)
    for vk in (0x01, 0x02, 0x04, 0x10, 0x11, 0x12):
        stuck = key_is_down(vk)
        if stuck:  # release it so the next test is not affected, then report
            ctypes.windll.user32.keybd_event(vk, 0, 2, 0)
            ctypes.windll.user32.mouse_event({0x01: 4, 0x02: 0x10, 0x04: 0x40}.get(vk, 0), 0, 0, 0, 0)
        assert not stuck, "key or button %#x was left pressed by a test" % vk


@pytest.fixture
def clipboard_guard(pc):
    saved = pc.clipboard.get_clipboard()
    yield
    pc.clipboard.set_clipboard(saved)
