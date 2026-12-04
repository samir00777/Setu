"""resize_window.py - set the width and height of a window (in pixels).

Standalone file. Run it with:  python resize_window.py
resize_window("notepad", 800, 600)  -> True. A maximized or minimized window is restored first.
"""
import ctypes
import time
from ctypes import wintypes

user32 = ctypes.windll.user32
kernel32 = ctypes.windll.kernel32
dwmapi = ctypes.windll.dwmapi
try:
    ctypes.windll.shcore.SetProcessDpiAwareness(2)  # real pixels on high-DPI screens
except Exception:
    pass

WNDENUMPROC = ctypes.WINFUNCTYPE(ctypes.c_bool, wintypes.HWND, wintypes.LPARAM)
user32.EnumWindows.argtypes = [WNDENUMPROC, wintypes.LPARAM]
user32.GetWindowTextW.argtypes = [wintypes.HWND, wintypes.LPWSTR, ctypes.c_int]
user32.GetWindowTextLengthW.argtypes = [wintypes.HWND]
user32.IsWindowVisible.argtypes = [wintypes.HWND]
user32.IsIconic.argtypes = [wintypes.HWND]
user32.IsZoomed.argtypes = [wintypes.HWND]
user32.IsWindow.argtypes = [wintypes.HWND]
user32.GetWindowRect.argtypes = [wintypes.HWND, ctypes.POINTER(wintypes.RECT)]
user32.GetWindowThreadProcessId.argtypes = [wintypes.HWND, ctypes.POINTER(wintypes.DWORD)]
user32.GetForegroundWindow.restype = wintypes.HWND
user32.ShowWindow.argtypes = [wintypes.HWND, ctypes.c_int]
user32.SetForegroundWindow.argtypes = [wintypes.HWND]
user32.BringWindowToTop.argtypes = [wintypes.HWND]
user32.SetWindowPos.argtypes = [wintypes.HWND, wintypes.HWND, ctypes.c_int, ctypes.c_int,
                                ctypes.c_int, ctypes.c_int, ctypes.c_uint]
user32.PostMessageW.argtypes = [wintypes.HWND, ctypes.c_uint, wintypes.WPARAM, wintypes.LPARAM]
dwmapi.DwmGetWindowAttribute.argtypes = [wintypes.HWND, wintypes.DWORD, ctypes.c_void_p, wintypes.DWORD]
kernel32.OpenProcess.restype = wintypes.HANDLE
kernel32.OpenProcess.argtypes = [wintypes.DWORD, wintypes.BOOL, wintypes.DWORD]
kernel32.QueryFullProcessImageNameW.argtypes = [wintypes.HANDLE, wintypes.DWORD, wintypes.LPWSTR,
                                                ctypes.POINTER(wintypes.DWORD)]
kernel32.CloseHandle.argtypes = [wintypes.HANDLE]


def process_name(pid):
    """Name of the program that owns a process id, e.g. 'chrome.exe'."""
    handle = kernel32.OpenProcess(0x1000, False, pid)
    if not handle:
        return ""
    try:
        buf = ctypes.create_unicode_buffer(520)
        size = wintypes.DWORD(520)
        if kernel32.QueryFullProcessImageNameW(handle, 0, buf, ctypes.byref(size)):
            return buf.value.split("\\")[-1]
        return ""
    finally:
        kernel32.CloseHandle(handle)


def window_info(hwnd):
    """Describe one window: handle, title, process, position, size, state."""
    length = user32.GetWindowTextLengthW(hwnd)
    buf = ctypes.create_unicode_buffer(length + 1)
    user32.GetWindowTextW(hwnd, buf, length + 1)
    rect = wintypes.RECT()
    user32.GetWindowRect(hwnd, ctypes.byref(rect))
    pid = wintypes.DWORD()
    user32.GetWindowThreadProcessId(hwnd, ctypes.byref(pid))
    if user32.IsIconic(hwnd):
        state = "minimized"
    elif user32.IsZoomed(hwnd):
        state = "maximized"
    else:
        state = "normal"
    return {
        "hwnd": hwnd, "title": buf.value, "pid": pid.value, "process": process_name(pid.value),
        "x": rect.left, "y": rect.top, "width": rect.right - rect.left,
        "height": rect.bottom - rect.top, "state": state,
    }


def list_windows(include_hidden=False):
    """Return every open window that has a title (visible ones only by default)."""
    found = []

    def callback(hwnd, lparam):
        if user32.GetWindowTextLengthW(hwnd) == 0:
            return True
        if not include_hidden:
            if not user32.IsWindowVisible(hwnd):
                return True
            cloaked = ctypes.c_int(0)  # hidden "ghost" windows of Store apps
            dwmapi.DwmGetWindowAttribute(hwnd, 14, ctypes.byref(cloaked), 4)
            if cloaked.value:
                return True
        found.append(window_info(hwnd))
        return True

    user32.EnumWindows(WNDENUMPROC(callback), 0)
    return found


def find_window(target, exact=False, include_hidden=False):
    """Find a window. `target` is part of its title (any case) or a window handle number.
    Returns the window info dict, or None if there is no such window."""
    if isinstance(target, bool) or not isinstance(target, (int, str)):
        raise TypeError("target must be a window title or a handle number, got %r" % (target,))
    if isinstance(target, int):
        return window_info(target) if user32.IsWindow(target) else None
    if not target.strip():
        raise ValueError("window title is empty")
    wanted = target.strip().lower()
    for w in list_windows(include_hidden):
        title = w["title"].lower()
        if (title == wanted) if exact else (wanted in title):
            return w
    return None


def get_hwnd(target):
    w = find_window(target)
    if w is None:
        raise LookupError("no window matches %r" % (target,))
    return w["hwnd"]


def resize_window(target, width, height):
    for name, value in (("width", width), ("height", height)):
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise TypeError("%s must be a number, got %r" % (name, value))
        if value <= 0:
            raise ValueError("%s must be above 0, got %r" % (name, value))
    hwnd = get_hwnd(target)
    if user32.IsIconic(hwnd) or user32.IsZoomed(hwnd):
        user32.ShowWindow(hwnd, 9)
    # 0x0002 = keep position, 0x0004 = keep stacking order
    return bool(user32.SetWindowPos(hwnd, None, 0, 0, int(width), int(height), 0x0002 | 0x0004))


if __name__ == "__main__":
    print(resize_window("notepad", 800, 600))
