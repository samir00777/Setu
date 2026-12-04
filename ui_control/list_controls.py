"""list_controls.py - list every button, textbox, menu, tab... inside a window.

Standalone file. Run it with:  python list_controls.py
Needs pywinauto (already installed: pip install pywinauto).
list_controls("Calculator")  -> [{'name', 'control_type', 'automation_id', 'enabled', 'x', 'y', 'width', 'height'}, ...]
Use the names it shows with click_control, set_text, get_text and the other files here.
Options: control_type="Button" (only that kind), max_controls=500.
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


def list_controls(window_title, control_type=None, max_controls=500):
    window = get_window(window_title)
    if max_controls <= 0:
        return []
    kwargs = {"control_type": control_type} if control_type else {}
    out = []
    for c in window.descendants(**kwargs):
        d = describe(c)
        if d["name"] or d["automation_id"]:
            out.append(d)
        if len(out) >= max_controls:
            break
    return out


if __name__ == "__main__":
    for d in list_controls("Calculator")[:25]:
        print("%-12s %-28s %s" % (d["control_type"], d["name"][:28], d["automation_id"]))
