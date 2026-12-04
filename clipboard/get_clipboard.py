"""get_clipboard.py - read the text currently on the clipboard.

Standalone file. Run it with:  python get_clipboard.py
Needs nothing except Python (Windows API through ctypes).
"""
import ctypes
import time

user32 = ctypes.windll.user32
kernel32 = ctypes.windll.kernel32

kernel32.GlobalAlloc.restype = ctypes.c_void_p
kernel32.GlobalAlloc.argtypes = [ctypes.c_uint, ctypes.c_size_t]
kernel32.GlobalLock.restype = ctypes.c_void_p
kernel32.GlobalLock.argtypes = [ctypes.c_void_p]
kernel32.GlobalUnlock.argtypes = [ctypes.c_void_p]
user32.OpenClipboard.argtypes = [ctypes.c_void_p]
user32.GetClipboardData.restype = ctypes.c_void_p
user32.GetClipboardData.argtypes = [ctypes.c_uint]
user32.SetClipboardData.argtypes = [ctypes.c_uint, ctypes.c_void_p]
CF_UNICODETEXT = 13


def open_clipboard():
    for _ in range(20):  # the clipboard can be busy for a moment
        if user32.OpenClipboard(None):
            return
        time.sleep(0.05)
    raise RuntimeError("could not open the clipboard")


def get_clipboard():
    """Return the text on the clipboard ('' if it holds no text)."""
    open_clipboard()
    try:
        if not user32.IsClipboardFormatAvailable(CF_UNICODETEXT):
            return ""
        handle = user32.GetClipboardData(CF_UNICODETEXT)
        if not handle:
            return ""
        ptr = kernel32.GlobalLock(handle)
        try:
            return ctypes.wstring_at(ptr)
        finally:
            kernel32.GlobalUnlock(handle)
    finally:
        user32.CloseClipboard()


if __name__ == "__main__":
    print(repr(get_clipboard()))
