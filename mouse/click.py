"""click.py - click, double click, right click and middle click.

Standalone file: needs nothing except Python. Run it with:  python click.py
Every function clicks at the current cursor position, or at (x, y) if given.
"""
import ctypes
import time

user32 = ctypes.windll.user32
try:
    ctypes.windll.shcore.SetProcessDpiAwareness(2)  # real pixels on high-DPI screens
except Exception:
    pass

DOWN = {"left": 0x0002, "right": 0x0008, "middle": 0x0020}
UP = {"left": 0x0004, "right": 0x0010, "middle": 0x0040}


def click(x=None, y=None, button="left", clicks=1, interval=0.05):
    """Click a mouse button `clicks` times (default: one left click)."""
    if button not in DOWN:
        raise ValueError("button must be 'left', 'right' or 'middle', got %r" % (button,))
    if (x is None) != (y is None):
        raise ValueError("give both x and y, or neither")
    for name, value in (("x", x), ("y", y)):
        if value is not None and (isinstance(value, bool) or not isinstance(value, (int, float)) or value != value):
            raise TypeError("%s must be a number, got %r" % (name, value))
    if isinstance(clicks, bool) or not isinstance(clicks, int) or clicks < 1:
        raise ValueError("clicks must be a whole number of 1 or more, got %r" % (clicks,))
    if x is not None:
        user32.SetCursorPos(int(x), int(y))
    for i in range(clicks):
        user32.mouse_event(DOWN[button], 0, 0, 0, 0)
        user32.mouse_event(UP[button], 0, 0, 0, 0)
        if i < clicks - 1:
            time.sleep(interval)


def double_click(x=None, y=None):
    click(x, y, clicks=2)


def right_click(x=None, y=None):
    click(x, y, button="right")


def middle_click(x=None, y=None):
    click(x, y, button="middle")


if __name__ == "__main__":
    click()
    print("clicked at the current position")
