"""kill.py - force-close a program by its process name.

Standalone file. Run it with:  python kill.py
Needs psutil (already installed: pip install psutil).
kill("notepad")  or  kill("notepad.exe")  -> number of processes ended
The name must match the program name exactly (not just part of it). UNSAVED WORK IS LOST.
For a polite close that lets the app ask "Save changes?", use window/close_window.py.
"""
import os

import psutil

PROTECTED = {"system", "smss.exe", "csrss.exe", "wininit.exe", "winlogon.exe", "services.exe",
             "lsass.exe", "svchost.exe", "explorer.exe", "dwm.exe", "fontdrvhost.exe"}


def kill(name, wait=3):
    if not isinstance(name, str) or not name.strip():
        raise ValueError("process name is empty")
    wanted = name.strip().lower()
    if not wanted.endswith(".exe"):
        wanted += ".exe"
    if wanted in PROTECTED or wanted[:-4] in PROTECTED:
        raise PermissionError("%s is a protected Windows process" % wanted)
    victims = [p for p in psutil.process_iter(["name"])
               if (p.info["name"] or "").lower() == wanted and p.pid != os.getpid()]
    for p in victims:
        try:
            p.terminate()
        except psutil.Error:
            pass
    gone, alive = psutil.wait_procs(victims, timeout=wait)
    for p in alive:
        try:
            p.kill()
        except psutil.Error:
            pass
    gone_later, still_alive = psutil.wait_procs(alive, timeout=wait)
    return len(gone) + len(gone_later)


if __name__ == "__main__":
    print("example: kill('notepad')")
