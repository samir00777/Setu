"""hold_release.py - hold down or release a mouse button.

Standalone file: needs nothing except Python. Run it with:  python hold_release.py
Buttons: "left", "right", "middle".
"""
import ctypes

user32 = ctypes.windll.user32
try:
    ctypes.windll.shcore.SetProcessDpiAwareness(2)  # real pixels on high-DPI screens
except Exception:
    pass

DOWN = {"left": 0x0002, "right": 0x0008, "middle": 0x0020}
UP = {"left": 0x0004, "right": 0x0010, "middle": 0x0040}


def check(button, x, y):
    if button not in DOWN:
        raise ValueError("button must be 'left', 'right' or 'middle', got %r" % (button,))
    if (x is None) != (y is None):
        raise ValueError("give both x and y, or neither")
    for name, value in (("x", x), ("y", y)):
        if value is not None and (isinstance(value, bool) or not isinstance(value, (int, float)) or value != value):
            raise TypeError("%s must be a number, got %r" % (name, value))


def hold(button="left", x=None, y=None):
    """Press a mouse button and keep it held down.
    If x and y are given, the cursor moves there first."""
    check(button, x, y)
    if x is not None:
        user32.SetCursorPos(int(x), int(y))
    user32.mouse_event(DOWN[button], 0, 0, 0, 0)


def release(button="left", x=None, y=None):
    """Release a mouse button that was held down.
    If x and y are given, the cursor moves there first."""
    check(button, x, y)
    if x is not None:
        user32.SetCursorPos(int(x), int(y))
    user32.mouse_event(UP[button], 0, 0, 0, 0)


if __name__ == "__main__":
    hold("left")
    release("left")
    print("hold + release done")
