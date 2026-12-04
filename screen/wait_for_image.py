"""wait_for_image.py - wait until an icon or button picture appears on the screen.

Standalone file. Run it with:  python wait_for_image.py
Needs numpy, opencv-python and Pillow (all already installed).

wait_for_image("send_button.png", timeout=10)  -> (x, y) as soon as it appears, or None after 10 seconds
Options: region=(x, y, w, h), interval=0.5 (seconds between checks), threshold=0.8.
x, y are SCREEN pixels, ready for click(x, y).
"""
import ctypes
import time

import cv2
import numpy as np
from PIL import ImageGrab

user32 = ctypes.windll.user32
try:
    ctypes.windll.shcore.SetProcessDpiAwareness(2)  # real pixels on high-DPI screens
except Exception:
    pass



def check_region(region):
    if region is None:
        return
    if (not isinstance(region, (tuple, list)) or len(region) != 4
            or not all(isinstance(v, (int, float)) and not isinstance(v, bool) for v in region)):
        raise TypeError("region must be (x, y, width, height), got %r" % (region,))
    if region[2] <= 0 or region[3] <= 0:
        raise ValueError("region width and height must be above 0, got %r" % (region,))


def find_image(template_path, region=None, threshold=0.8):
    if isinstance(threshold, bool) or not isinstance(threshold, (int, float)) or not 0 <= threshold <= 1:
        raise ValueError("threshold must be between 0 and 1, got %r" % (threshold,))
    check_region(region)
    if region is None:
        region = (user32.GetSystemMetrics(76), user32.GetSystemMetrics(77),
                  user32.GetSystemMetrics(78), user32.GetSystemMetrics(79))
    rx, ry, rw, rh = region

    template = cv2.imdecode(np.fromfile(template_path, dtype=np.uint8), cv2.IMREAD_COLOR)
    if template is None:
        raise FileNotFoundError("cannot read image: %s" % template_path)

    shot = ImageGrab.grab(bbox=(rx, ry, rx + rw, ry + rh), all_screens=True).convert("RGB")
    screen = cv2.cvtColor(np.array(shot), cv2.COLOR_RGB2BGR)
    th, tw = template.shape[:2]
    if th > screen.shape[0] or tw > screen.shape[1]:
        return None

    scores = cv2.matchTemplate(screen, template, cv2.TM_CCOEFF_NORMED)
    _, best, _, (left, top) = cv2.minMaxLoc(scores)
    if best < threshold:
        return None
    return rx + left + tw // 2, ry + top + th // 2


def wait_for_image(template_path, timeout=10, interval=0.5, region=None, threshold=0.8):
    """Check the screen again and again until the picture shows up.
    Returns (x, y) of its centre, or None if `timeout` seconds pass first."""
    if timeout < 0:
        raise ValueError("timeout cannot be negative")
    end = time.time() + timeout
    while True:
        found = find_image(template_path, region, threshold)
        if found:
            return found
        if time.time() >= end:
            return None
        time.sleep(interval)


if __name__ == "__main__":
    import sys
    path = sys.argv[1] if len(sys.argv) > 1 else "template.png"
    print("waiting up to 10 seconds for", path)
    print("result:", wait_for_image(path, timeout=10))
