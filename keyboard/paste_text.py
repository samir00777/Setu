"""paste_text.py - put text on the clipboard and paste it with Ctrl+V.

Standalone file: needs nothing except Python. Run it with:  python paste_text.py
Use this for Hindi, emoji and any special characters, or for long text (instant).
Note: it replaces whatever was on your clipboard.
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
user32.SetClipboardData.argtypes = [ctypes.c_uint, ctypes.c_void_p]


def set_clipboard(text):
    """Copy text to the Windows clipboard (full Unicode)."""
    data = text.encode("utf-16-le") + b"\x00\x00"
    handle = kernel32.GlobalAlloc(0x0042, len(data))  # movable + zeroed memory
    ptr = kernel32.GlobalLock(handle)
    ctypes.memmove(ptr, data, len(data))
    kernel32.GlobalUnlock(handle)
    for _ in range(20):  # the clipboard can be busy for a moment
        if user32.OpenClipboard(None):
            break
        time.sleep(0.05)
    else:
        raise RuntimeError("could not open the clipboard")
    user32.EmptyClipboard()
    user32.SetClipboardData(13, handle)  # 13 = CF_UNICODETEXT
    user32.CloseClipboard()


def paste_text(text):
    """Paste `text` into the focused window."""
    set_clipboard(text)
    time.sleep(0.05)
    user32.keybd_event(0x11, 0, 0, 0)       # ctrl down
    user32.keybd_event(0x56, 0, 0, 0)       # v down
    user32.keybd_event(0x56, 0, 0x0002, 0)  # v up
    user32.keybd_event(0x11, 0, 0x0002, 0)  # ctrl up
    time.sleep(0.1)


if __name__ == "__main__":
    time.sleep(3)  # click into a text box now
    paste_text("Hello नमस्ते")
    print("pasted")
