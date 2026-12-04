"""screenshot_save.py - take a screenshot and save it as a PNG file.

Standalone file. Run it with:  python screenshot_save.py
Needs Pillow (already installed: pip install pillow).
screenshot_save()                    -> saves in Pictures/Screenshots with the date and time as name
screenshot_save("C:/Temp/a.png")     -> saves there
Returns the file path.
"""
import ctypes
import os
import time

from PIL import ImageGrab

user32 = ctypes.windll.user32
try:
    ctypes.windll.shcore.SetProcessDpiAwareness(2)  # real pixels on high-DPI screens
except Exception:
    pass


def screenshot_save(path=None):
    if path is None:
        folder = os.path.join(os.path.expanduser("~"), "Pictures", "Screenshots")
        os.makedirs(folder, exist_ok=True)
        base = time.strftime("screenshot_%Y%m%d_%H%M%S")
        path, n = os.path.join(folder, base + ".png"), 1
        while os.path.exists(path):  # two screenshots in one second get _1, _2, ...
            path = os.path.join(folder, "%s_%d.png" % (base, n))
            n += 1
    elif not isinstance(path, (str, os.PathLike)):
        raise TypeError("path must be text, got %r" % type(path).__name__)
    path = os.path.abspath(path)
    if os.path.isdir(path):
        raise IsADirectoryError("%s is a folder - give a file name such as shot.png" % path)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    x, y = user32.GetSystemMetrics(76), user32.GetSystemMetrics(77)
    w, h = user32.GetSystemMetrics(78), user32.GetSystemMetrics(79)
    ImageGrab.grab(bbox=(x, y, x + w, y + h), all_screens=True).convert("RGB").save(path)
    return path


if __name__ == "__main__":
    print(screenshot_save())
