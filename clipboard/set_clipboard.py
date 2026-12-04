"""set_clipboard.py - put text on the clipboard.

Standalone file. Run it with:  python set_clipboard.py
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


def set_clipboard(text):
    """Put `text` on the clipboard (full Unicode, so Hindi and emoji work)."""
    if not isinstance(text, str):
        raise TypeError("text must be a string, got %r" % type(text).__name__)
    if "\x00" in text:
        raise ValueError("text contains a null character")
    data = text.encode("utf-16-le") + b"\x00\x00"
    handle = kernel32.GlobalAlloc(0x0042, len(data))  # movable + zeroed memory
    ptr = kernel32.GlobalLock(handle)
    ctypes.memmove(ptr, data, len(data))
    kernel32.GlobalUnlock(handle)
    open_clipboard()
    try:
        user32.EmptyClipboard()
        user32.SetClipboardData(CF_UNICODETEXT, handle)
    finally:
        user32.CloseClipboard()


if __name__ == "__main__":
    set_clipboard("Hello नमस्ते")
    print("clipboard set")
