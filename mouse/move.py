"""move.py - move the mouse cursor (instantly or smoothly).

Standalone file. Run it with:  python move.py
Needs nothing except Python (Windows API through ctypes).
Coordinates are screen pixels, (0, 0) = top-left of the main monitor.
A point outside the screen is pulled to the nearest screen edge by Windows.
"""
import ctypes
import time
from ctypes import wintypes

user32 = ctypes.windll.user32

# Make Windows report real pixels (not scaled) on high-DPI screens.
try:
    ctypes.windll.shcore.SetProcessDpiAwareness(2)
except Exception:
    pass


def get_position():
    """Return the current cursor position as (x, y)."""
    pt = wintypes.POINT()
    user32.GetCursorPos(ctypes.byref(pt))
    return pt.x, pt.y


def move(x, y, duration=0.0):
    """Move the cursor to (x, y).

    duration = 0   -> jump there instantly
    duration > 0   -> glide there smoothly over that many seconds
    """
    for name, value in (("x", x), ("y", y), ("duration", duration)):
        if isinstance(value, bool) or not isinstance(value, (int, float)) or value != value:
            raise TypeError("%s must be a number, got %r" % (name, value))
    if duration < 0:
        raise ValueError("duration cannot be negative")
    x, y = int(x), int(y)
    if duration == 0:
        user32.SetCursorPos(x, y)
        return

    start_x, start_y = get_position()
    steps = max(2, int(duration * 100))  # about 100 updates per second
    for i in range(1, steps + 1):
        t = i / steps
        t = t * t * (3 - 2 * t)  # ease in / ease out
        user32.SetCursorPos(
            round(start_x + (x - start_x) * t),
            round(start_y + (y - start_y) * t),
        )
        time.sleep(duration / steps)


if __name__ == "__main__":
    print("Start:", get_position())
    move(300, 300, duration=1)
    print("After smooth move:", get_position())
    move(600, 400)
    print("After instant move:", get_position())
