"""kill_switch.py - a global hotkey that stops everything at once.

Standalone file. Run it with:  python kill_switch.py
Default hotkey: Ctrl+Alt+Esc (works even when another window is in front).

start_kill_switch()                    -> from now on pressing the hotkey STOPS the program
start_kill_switch(on_stop=my_function) -> call my_function instead of exiting
is_stopped()                           -> True after the hotkey was pressed
When it fires it also releases any held keys and mouse buttons.
"""
import ctypes
import os
import threading
import time
from ctypes import wintypes

user32 = ctypes.windll.user32
user32.RegisterHotKey.argtypes = [wintypes.HWND, ctypes.c_int, wintypes.UINT, wintypes.UINT]

MODIFIERS = {"alt": 0x0001, "ctrl": 0x0002, "shift": 0x0004, "win": 0x0008}
KEYS = {"esc": 0x1B, "escape": 0x1B, "pause": 0x13, "f12": 0x7B, "f11": 0x7A, "f10": 0x79}

_stopped = threading.Event()
_started = threading.Event()


def is_stopped():
    return _stopped.is_set()


def release_everything():
    """Let go of every modifier key and mouse button, in case something was held down."""
    for vk in (0x10, 0x11, 0x12, 0x5B):  # shift, ctrl, alt, win
        user32.keybd_event(vk, 0, 0x0002, 0)
    for up in (0x0004, 0x0010, 0x0040):  # left, right, middle button up
        user32.mouse_event(up, 0, 0, 0, 0)


def start_kill_switch(hotkey="ctrl+alt+esc", on_stop=None):
    """Start listening for the hotkey in the background. Returns once it is ready."""
    if _started.is_set():
        return  # already listening
    parts = [x.strip() for x in str(hotkey).lower().split("+")]
    if len(parts) < 2 or any(not x for x in parts):
        raise ValueError("hotkey must look like 'ctrl+alt+esc', got %r" % (hotkey,))
    modifiers = 0
    for p in parts[:-1]:
        if p not in MODIFIERS:
            raise ValueError("unknown modifier %r (use alt, ctrl, shift, win)" % p)
        modifiers |= MODIFIERS[p]
    vk = KEYS.get(parts[-1]) or (ord(parts[-1].upper()) if len(parts[-1]) == 1 else None)
    if vk is None:
        raise ValueError("unknown key %r in hotkey" % parts[-1])
    ready = threading.Event()
    problem = []

    def listen():
        if not user32.RegisterHotKey(None, 1, modifiers | 0x4000, vk):  # 0x4000 = no auto-repeat
            problem.append("could not register %s (another program uses it?)" % hotkey)
            ready.set()
            return
        ready.set()
        msg = wintypes.MSG()
        while user32.GetMessageW(ctypes.byref(msg), None, 0, 0) != 0:
            if msg.message == 0x0312:  # WM_HOTKEY
                _stopped.set()
                release_everything()
                if on_stop:
                    on_stop()
                else:
                    os._exit(1)  # stop the whole program immediately

    threading.Thread(target=listen, daemon=True).start()
    ready.wait(5)
    if problem:
        raise RuntimeError(problem[0])
    _started.set()


if __name__ == "__main__":
    start_kill_switch()
    print("Kill switch active. Press Ctrl+Alt+Esc to stop this program. (It stops by itself after 30 s.)")
    for i in range(30):
        print("working...", i)
        time.sleep(1)
