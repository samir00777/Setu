"""copy_selection.py - copy whatever is selected in the front window and return it as text.

Standalone file. Run it with:  python copy_selection.py
It sends Ctrl+C, then reads the clipboard.
copy_selection()               -> the selected text ('' if nothing was selected)
copy_selection(restore=True)   -> put your old clipboard content back afterwards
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


def copy_selection(restore=False, timeout=1.0):
    old = get_clipboard() if restore else None
    set_clipboard("")  # so we can tell when the copy has really happened
    user32.keybd_event(0x11, 0, 0, 0)       # ctrl down
    user32.keybd_event(0x43, 0, 0, 0)       # c down
    user32.keybd_event(0x43, 0, 0x0002, 0)  # c up
    user32.keybd_event(0x11, 0, 0x0002, 0)  # ctrl up
    end = time.time() + timeout
    text = ""
    while time.time() < end:
        text = get_clipboard()
        if text:
            break
        time.sleep(0.05)
    if restore:
        set_clipboard(old)
    return text


if __name__ == "__main__":
    print("Select some text in any window within 3 seconds...")
    time.sleep(3)
    print(repr(copy_selection()))
