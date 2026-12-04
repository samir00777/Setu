"""click_control.py - press a named button (or click any control) inside a window.

Standalone file. Run it with:  python click_control.py
Needs pywinauto (already installed: pip install pywinauto).
click_control("Calculator", "Seven")
click_control("WhatsApp", "Send", control_type="Button")
It presses the button through Windows itself, so the mouse does not move. If that
is not possible it clicks the middle of the control with the real mouse.
use_mouse=True forces a real mouse click.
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


def click_control(window_title, name, control_type=None, use_mouse=False):
    c = need_control(window_title, name, control_type)
    if not c.is_enabled():
        raise RuntimeError("control %r is disabled and cannot be clicked" % name)
    if not use_mouse:
        try:
            c.invoke()
            return True
        except Exception:
            pass
    c.click_input()
    return True


if __name__ == "__main__":
    click_control("Calculator", "Seven")
    print("pressed Seven")
