"""get_pixel_color.py - read the colour of one pixel on the screen.

Standalone file. Run it with:  python get_pixel_color.py
Needs nothing except Python (Windows API through ctypes).
"""
import ctypes
import time
from ctypes import wintypes

user32 = ctypes.windll.user32
gdi32 = ctypes.windll.gdi32
try:
    ctypes.windll.shcore.SetProcessDpiAwareness(2)  # real pixels on high-DPI screens
except Exception:
    pass

user32.GetDC.restype = ctypes.c_void_p
user32.GetDC.argtypes = [ctypes.c_void_p]
user32.ReleaseDC.argtypes = [ctypes.c_void_p, ctypes.c_void_p]
gdi32.GetPixel.restype = ctypes.c_uint
gdi32.GetPixel.argtypes = [ctypes.c_void_p, ctypes.c_int, ctypes.c_int]


def get_pixel_color(x, y):
    """Return the colour at screen position (x, y) as (red, green, blue), 0-255 each.
    Returns None if the point is outside the screen."""
    hdc = user32.GetDC(None)
    try:
        value = gdi32.GetPixel(hdc, int(x), int(y))
    finally:
        user32.ReleaseDC(None, hdc)
    if value == 0xFFFFFFFF:
        return None
    return (value & 0xFF, (value >> 8) & 0xFF, (value >> 16) & 0xFF)


def get_pixel_hex(x, y):
    """Same, as a hex string like '#1a2b3c'."""
    c = get_pixel_color(x, y)
    return None if c is None else "#%02x%02x%02x" % c


if __name__ == "__main__":
    print("Hover over something for 3 seconds...")
    time.sleep(3)
    pt = wintypes.POINT()
    user32.GetCursorPos(ctypes.byref(pt))
    print("Cursor at", (pt.x, pt.y), "colour:", get_pixel_color(pt.x, pt.y), get_pixel_hex(pt.x, pt.y))
