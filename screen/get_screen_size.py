"""get_screen_size.py - screen resolution and monitor layout.

Standalone file. Run it with:  python get_screen_size.py
Needs nothing except Python (Windows API through ctypes).
All positions are real screen pixels, (0, 0) = top-left of the main monitor.
A monitor left of or above the main one has negative x or y.
"""
import ctypes
from ctypes import wintypes

user32 = ctypes.windll.user32
try:
    ctypes.windll.shcore.SetProcessDpiAwareness(2)  # real pixels on high-DPI screens
except Exception:
    pass

MONITORENUMPROC = ctypes.WINFUNCTYPE(
    ctypes.c_int, ctypes.c_void_p, ctypes.c_void_p, ctypes.POINTER(wintypes.RECT), ctypes.c_void_p
)
user32.EnumDisplayMonitors.argtypes = [ctypes.c_void_p, ctypes.c_void_p, MONITORENUMPROC, ctypes.c_void_p]


def get_monitors():
    """List every monitor: [{'index', 'x', 'y', 'width', 'height', 'primary'}, ...]."""
    found = []

    def callback(hmonitor, hdc, rect, data):
        r = rect.contents
        found.append((r.left, r.top, r.right - r.left, r.bottom - r.top))
        return 1

    user32.EnumDisplayMonitors(None, None, MONITORENUMPROC(callback), None)
    return [
        {"index": i + 1, "x": x, "y": y, "width": w, "height": h, "primary": (x == 0 and y == 0)}
        for i, (x, y, w, h) in enumerate(found)
    ]


def get_screen_size():
    """Return the layout:
    {'width', 'height'}  -> main monitor size
    {'virtual'}          -> (x, y, width, height) of all monitors together
    {'monitors'}         -> list from get_monitors()
    """
    return {
        "width": user32.GetSystemMetrics(0),
        "height": user32.GetSystemMetrics(1),
        "virtual": (
            user32.GetSystemMetrics(76),
            user32.GetSystemMetrics(77),
            user32.GetSystemMetrics(78),
            user32.GetSystemMetrics(79),
        ),
        "monitors": get_monitors(),
    }


if __name__ == "__main__":
    info = get_screen_size()
    print("Main screen :", info["width"], "x", info["height"])
    print("All monitors:", info["virtual"])
    for m in info["monitors"]:
        print(" monitor", m["index"], m)
