import ctypes
import time
from ctypes import wintypes

user32 = ctypes.windll.user32
user32.SetProcessDPIAware()   # get real pixel coordinates on scaled displays

# Find all monitors
monitors = []

MonitorEnumProc = ctypes.WINFUNCTYPE(
    ctypes.c_int, wintypes.HMONITOR, wintypes.HDC,
    ctypes.POINTER(wintypes.RECT), wintypes.LPARAM
)

def callback(hmonitor, hdc, rect, lparam):
    r = rect.contents
    monitors.append((r.left, r.top, r.right, r.bottom))
    return 1

user32.EnumDisplayMonitors(0, 0, MonitorEnumProc(callback), 0)

print("Displays found:", monitors)

if len(monitors) < 2:
    print("Only one display found, so moving between its own corners.")
    left, top, right, bottom = monitors[0]
    start = (left, top)
    end = (right - 1, bottom - 1)
else:
    # Display 1 top-left  ->  Display 2 bottom-right
    start = (monitors[0][0], monitors[0][1])
    end = (monitors[1][2] - 1, monitors[1][3] - 1)

# Jump to the start corner
user32.SetCursorPos(*start)
time.sleep(1)

# Smoothly glide to the end corner
steps = 100
for i in range(steps + 1):
    x = int(start[0] + (end[0] - start[0]) * i / steps)
    y = int(start[1] + (end[1] - start[1]) * i / steps)
    user32.SetCursorPos(x, y)
    time.sleep(0.01)

print("Done:", end)