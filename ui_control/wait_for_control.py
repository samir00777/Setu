"""wait_for_control.py - wait until a control (button, textbox...) exists in a window.

Standalone file. Run it with:  python wait_for_control.py
Needs pywinauto (already installed: pip install pywinauto).
wait_for_control("Calculator", "Equals", timeout=10)  -> info dict, or None after 10 seconds
Options: interval=0.5, control_type="Button".
"""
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


def wait_for_control(window_title, name, timeout=10, interval=0.5, control_type=None):
    end = time.time() + timeout
    while True:
        try:
            c = find_control(window_title, name, control_type)
        except LookupError:  # the window is not open yet
            c = None
        if c is not None:
            return describe(c)
        if time.time() >= end:
            return None
        time.sleep(interval)


if __name__ == "__main__":
    print(wait_for_control("Calculator", "Equals", timeout=5))
