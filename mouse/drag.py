"""drag.py - press, drag and release the mouse from one point to another.

Standalone file: needs nothing except Python. Run it with:  python drag.py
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


def drag(x1, y1, x2, y2, duration=0.5, button="left"):
    """Press at (x1, y1), glide to (x2, y2), then release.
    The button is always released at the end, even if something goes wrong."""
    for name, value in (("x1", x1), ("y1", y1), ("x2", x2), ("y2", y2), ("duration", duration)):
        if isinstance(value, bool) or not isinstance(value, (int, float)) or value != value:
            raise TypeError("%s must be a number, got %r" % (name, value))
    if duration < 0:
        raise ValueError("duration cannot be negative")
    if button not in DOWN:
        raise ValueError("button must be 'left', 'right' or 'middle', got %r" % (button,))
    user32.SetCursorPos(int(x1), int(y1))
    time.sleep(0.05)
    user32.mouse_event(DOWN[button], 0, 0, 0, 0)
    try:
        time.sleep(0.05)
        steps = max(2, int(duration * 100))
        for i in range(1, steps + 1):
            t = i / steps
            t = t * t * (3 - 2 * t)  # ease in / ease out
            user32.SetCursorPos(round(x1 + (x2 - x1) * t), round(y1 + (y2 - y1) * t))
            time.sleep(duration / steps)
        time.sleep(0.05)
    finally:
        user32.mouse_event(UP[button], 0, 0, 0, 0)


if __name__ == "__main__":
    drag(300, 300, 600, 400, duration=1)
    print("drag done")
