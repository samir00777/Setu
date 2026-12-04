"""screenshot.py - capture the full screen, one monitor, or a region.

Standalone file. Run it with:  python screenshot.py
Needs Pillow (already installed: pip install pillow).

screenshot()                          -> all monitors together
screenshot(monitor=1)                 -> monitor number 1 (1 = first)
screenshot(region=(x, y, width, height))  -> only that rectangle
screenshot(save_path="shot.png")      -> also save it to a file
Returns a Pillow image.
"""
import ctypes
from ctypes import wintypes

from PIL import ImageGrab

user32 = ctypes.windll.user32
try:
    ctypes.windll.shcore.SetProcessDpiAwareness(2)  # real pixels on high-DPI screens
except Exception:
    pass

MONITORENUMPROC = ctypes.WINFUNCTYPE(
    ctypes.c_int, ctypes.c_void_p, ctypes.c_void_p, ctypes.POINTER(wintypes.RECT), ctypes.c_void_p
)
user32.EnumDisplayMonitors.argtypes = [ctypes.c_void_p, ctypes.c_void_p, MONITORENUMPROC, ctypes.c_void_p]



def check_region(region):
    if region is None:
        return
    if (not isinstance(region, (tuple, list)) or len(region) != 4
            or not all(isinstance(v, (int, float)) and not isinstance(v, bool) for v in region)):
        raise TypeError("region must be (x, y, width, height), got %r" % (region,))
    if region[2] <= 0 or region[3] <= 0:
        raise ValueError("region width and height must be above 0, got %r" % (region,))


def monitor_rect(number):
    """(x, y, width, height) of monitor `number` (1 = first)."""
    found = []

    def callback(hmonitor, hdc, rect, data):
        r = rect.contents
        found.append((r.left, r.top, r.right - r.left, r.bottom - r.top))
        return 1

    user32.EnumDisplayMonitors(None, None, MONITORENUMPROC(callback), None)
    if not 1 <= number <= len(found):
        raise ValueError("monitor %d does not exist (found %d)" % (number, len(found)))
    return found[number - 1]


def screenshot(region=None, monitor=None, save_path=None):
    check_region(region)
    if region is None:
        if monitor is not None:
            region = monitor_rect(monitor)
        else:  # all monitors together
            region = (
                user32.GetSystemMetrics(76), user32.GetSystemMetrics(77),
                user32.GetSystemMetrics(78), user32.GetSystemMetrics(79),
            )
    x, y, w, h = region
    image = ImageGrab.grab(bbox=(x, y, x + w, y + h), all_screens=True).convert("RGB")
    if save_path:
        image.save(save_path)
    return image


if __name__ == "__main__":
    img = screenshot(save_path="screenshot_demo.png")
    print("saved screenshot_demo.png, size:", img.size)
