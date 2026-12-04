"""is_running.py - check whether an app is already running.

Standalone file. Run it with:  python is_running.py
Needs psutil (already installed: pip install psutil).
is_running("chrome")   -> True / False
running_processes("chrome")  -> [{'pid': 123, 'name': 'chrome.exe'}, ...]
It looks at program names AND at the titles of open windows, so Store apps are found too.
"""
import ctypes
from ctypes import wintypes

import psutil

user32 = ctypes.windll.user32
WNDENUMPROC = ctypes.WINFUNCTYPE(ctypes.c_bool, wintypes.HWND, wintypes.LPARAM)
user32.EnumWindows.argtypes = [WNDENUMPROC, wintypes.LPARAM]
user32.GetWindowTextW.argtypes = [wintypes.HWND, wintypes.LPWSTR, ctypes.c_int]
user32.IsWindowVisible.argtypes = [wintypes.HWND]


def normalize(text):
    return "".join(c for c in text.lower() if c.isalnum())


def without_exe(name):
    name = name.strip()
    return name[:-4] if name.lower().endswith(".exe") else name


def running_processes(name):
    if not isinstance(name, str):
        raise TypeError("app name must be text, got %r" % (name,))
    wanted = normalize(without_exe(name))
    out = []
    for p in psutil.process_iter(["pid", "name"]):
        pname = p.info["name"] or ""
        if wanted and wanted in normalize(pname.rsplit(".", 1)[0]):
            out.append({"pid": p.info["pid"], "name": pname})
    return out


def window_titles():
    titles = []

    def callback(hwnd, lparam):
        if user32.IsWindowVisible(hwnd):
            buf = ctypes.create_unicode_buffer(512)
            user32.GetWindowTextW(hwnd, buf, 512)
            if buf.value:
                titles.append(buf.value)
        return True

    user32.EnumWindows(WNDENUMPROC(callback), 0)
    return titles


def is_running(name):
    if not isinstance(name, str):
        raise TypeError("app name must be text, got %r" % (name,))
    if not normalize(name):
        return False
    if running_processes(name):
        return True
    wanted = normalize(without_exe(name))
    return any(wanted in normalize(t) for t in window_titles())


if __name__ == "__main__":
    for q in ("explorer", "zzzzzz", 'brave' , 'whatsapp', 'exel'):
        print(q, "->", is_running(q))
