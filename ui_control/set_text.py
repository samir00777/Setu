"""set_text.py - fill a textbox inside a window.

Standalone file. Run it with:  python set_text.py
Needs pywinauto (already installed: pip install pywinauto).
set_text("Settings", "Search", "bluetooth")
Replaces whatever was in the box. If the box cannot be filled directly, it clicks into
the box, clears it and types the text.
"""
from pywinauto.keyboard import send_keys
import time

from pywinauto import Desktop


def get_window(window_title):
    """The first open window whose title contains `window_title` (any case)."""
    if not isinstance(window_title, str) or not window_title.strip():
        raise ValueError("window title is empty")
    wanted = window_title.lower()
    for w in Desktop(backend="uia").windows():
        if wanted in (w.window_text() or "").lower():
            return w
    raise LookupError("no window matches %r" % window_title)


def find_control(window_title, name, control_type=None):
    """Find a button, textbox, checkbox... in a window by its name or automation id.
    An exact name wins over a partial one. Returns None if there is no such control."""
    if not isinstance(name, str) or not name.strip():
        raise ValueError("control name is empty")
    window = get_window(window_title)
    kwargs = {"control_type": control_type} if control_type else {}
    name = name.strip()
    wanted = name.lower()
    partial = None
    for c in window.descendants(**kwargs):
        info = c.element_info
        label = (info.name or "").lower()
        if label == wanted or info.automation_id == name:
            return c
        if partial is None and wanted in label:
            partial = c
    return partial


def need_control(window_title, name, control_type=None):
    c = find_control(window_title, name, control_type)
    if c is None:
        raise LookupError("no control %r in window %r" % (name, window_title))
    return c


def describe(c):
    info = c.element_info
    r = c.rectangle()
    return {
        "name": info.name or "", "control_type": info.control_type or "",
        "automation_id": info.automation_id or "", "enabled": bool(info.enabled),
        "x": r.left, "y": r.top, "width": r.width(), "height": r.height(),
    }


def escape_keys(text):
    return "".join("{%s}" % ch if ch in "+^%~(){}[]" else ch for ch in text).replace(" ", "{SPACE}")


def set_text(window_title, name, text, control_type=None):
    c = need_control(window_title, name, control_type)
    try:
        c.set_edit_text(text)
        return True
    except Exception:
        pass
    c.click_input()
    send_keys("^a{BACKSPACE}")
    send_keys(escape_keys(text), pause=0.01)
    return True


if __name__ == "__main__":
    print("example: set_text('Settings', 'Search', 'bluetooth')")
