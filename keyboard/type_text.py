"""type_text.py - type text key by key, like a person typing.

Standalone file: needs nothing except Python. Run it with:  python type_text.py
Letters, digits and symbols on your keyboard are typed as real key presses.
Characters that are not on the keyboard (Hindi, emoji) are pasted instead - a whole
run of them in one paste, so they cannot get mixed up.
"""
import ctypes
import time

user32 = ctypes.windll.user32
kernel32 = ctypes.windll.kernel32
user32.VkKeyScanW.restype = ctypes.c_short

kernel32.GlobalAlloc.restype = ctypes.c_void_p
kernel32.GlobalAlloc.argtypes = [ctypes.c_uint, ctypes.c_size_t]
kernel32.GlobalLock.restype = ctypes.c_void_p
kernel32.GlobalLock.argtypes = [ctypes.c_void_p]
kernel32.GlobalUnlock.argtypes = [ctypes.c_void_p]
user32.OpenClipboard.argtypes = [ctypes.c_void_p]
user32.SetClipboardData.argtypes = [ctypes.c_uint, ctypes.c_void_p]

KEYUP = 0x0002
SHIFT = 0x10


def needs_paste(ch):
    """True for characters that have no key on this keyboard (Hindi, emoji, accents...)."""
    if ch in "\n\t":
        return False
    result = user32.VkKeyScanW(ord(ch))
    return result == -1 or bool((result >> 8) & 0x06)  # no key, or it needs Ctrl/Alt (AltGr)


def paste_char(chars):
    """Fallback for characters that have no key: copy them to the clipboard, press Ctrl+V."""
    data = chars.encode("utf-16-le") + b"\x00\x00"
    handle = kernel32.GlobalAlloc(0x0042, len(data))
    ptr = kernel32.GlobalLock(handle)
    ctypes.memmove(ptr, data, len(data))
    kernel32.GlobalUnlock(handle)
    for _ in range(20):
        if user32.OpenClipboard(None):
            break
        time.sleep(0.05)
    else:
        raise RuntimeError("could not open the clipboard")
    user32.EmptyClipboard()
    user32.SetClipboardData(13, handle)
    user32.CloseClipboard()
    time.sleep(0.05)
    user32.keybd_event(0x11, 0, 0, 0)
    user32.keybd_event(0x56, 0, 0, 0)
    user32.keybd_event(0x56, 0, KEYUP, 0)
    user32.keybd_event(0x11, 0, KEYUP, 0)
    time.sleep(0.25)  # give the program time to read the clipboard before it changes again


def type_char(ch):
    if ch == "\n":
        user32.keybd_event(0x0D, 0, 0, 0)
        user32.keybd_event(0x0D, 0, KEYUP, 0)
        return
    if ch == "\t":
        user32.keybd_event(0x09, 0, 0, 0)
        user32.keybd_event(0x09, 0, KEYUP, 0)
        return
    result = user32.VkKeyScanW(ord(ch))
    vk, state = result & 0xFF, (result >> 8) & 0xFF
    if state & 0x01:
        user32.keybd_event(SHIFT, 0, 0, 0)
    user32.keybd_event(vk, 0, 0, 0)
    user32.keybd_event(vk, 0, KEYUP, 0)
    if state & 0x01:
        user32.keybd_event(SHIFT, 0, KEYUP, 0)


def type_text(text, delay=0.02):
    """Type `text` into the focused window. `delay` = seconds between keys."""
    if not isinstance(text, str):
        raise TypeError("text must be a string, got %r" % type(text).__name__)
    text = text.replace("\r\n", "\n").replace("\r", "\n")
    if any(ord(c) < 32 and c not in "\n\t" for c in text):
        raise ValueError("text contains control characters that cannot be typed")
    try:
        text.encode("utf-16-le")
    except UnicodeEncodeError:
        raise ValueError("text contains invalid characters (broken emoji or surrogate pairs)")
    pending = ""  # consecutive characters without a key are pasted together in ONE go
    for ch in text:
        if needs_paste(ch):
            pending += ch
            continue
        if pending:
            paste_char(pending)
            pending = ""
        type_char(ch)
        time.sleep(delay)
    if pending:
        paste_char(pending)


if __name__ == "__main__":
    time.sleep(3)  # click into a text box now
    type_text("Hello, World! 123")
    print("typed")
