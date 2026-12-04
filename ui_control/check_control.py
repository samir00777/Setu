"""check_control.py - tick a checkbox (or switch a toggle on).

Standalone file. Run it with:  python check_control.py
Needs pywinauto (already installed: pip install pywinauto).
check_control("Settings", "Dark mode")  -> True. Does nothing if it is already ticked.
is_checked("Settings", "Dark mode")     -> True / False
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


def toggle_state(c, name):
    """0 = off, 1 = on, 2 = in between. A clear error if the control is not a checkbox/switch."""
    try:
        return c.get_toggle_state()
    except Exception as error:
        if type(error).__name__ == "NoPatternInterfaceError":
            raise RuntimeError("control %r is not a checkbox or switch" % name) from None
        raise


def is_checked(window_title, name):
    return toggle_state(need_control(window_title, name), name) == 1


def check_control(window_title, name):
    c = need_control(window_title, name)
    if toggle_state(c, name) != 1:
        c.toggle()
    return toggle_state(c, name) == 1


if __name__ == "__main__":
    print("example: check_control('Settings', 'Dark mode')")
