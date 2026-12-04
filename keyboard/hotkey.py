"""hotkey.py - press key combinations such as Ctrl+C, Alt+Tab, Win+D.

Standalone file: needs nothing except Python. Run it with:  python hotkey.py
Usage:  hotkey("ctrl", "c")      hotkey("alt", "tab")      hotkey("ctrl", "shift", "esc")
Keys are pressed in the order given and released in reverse order.
"""
import ctypes
import time

user32 = ctypes.windll.user32
user32.VkKeyScanW.restype = ctypes.c_short

KEYS = {
    "enter": 0x0D, "esc": 0x1B, "escape": 0x1B, "tab": 0x09, "space": 0x20,
    "backspace": 0x08, "delete": 0x2E, "insert": 0x2D, "home": 0x24, "end": 0x23,
    "pageup": 0x21, "pagedown": 0x22, "left": 0x25, "up": 0x26, "right": 0x27,
    "down": 0x28, "shift": 0x10, "ctrl": 0x11, "control": 0x11, "alt": 0x12,
    "win": 0x5B, "capslock": 0x14, "printscreen": 0x2C, "numlock": 0x90, "menu": 0x5D,
}
for n in range(1, 13):
    KEYS["f%d" % n] = 0x70 + n - 1
EXTENDED = {0x2E, 0x2D, 0x24, 0x23, 0x21, 0x22, 0x25, 0x26, 0x27, 0x28, 0x5B, 0x5C, 0x2C, 0x90, 0x5D}


def key_code(name):
    """Turn a key name into a Windows virtual-key code."""
    if not isinstance(name, str):
        raise TypeError("key name must be text, got %r" % (name,))
    name = name.lower()
    if name in KEYS:
        return KEYS[name]
    if len(name) == 1:
        code = user32.VkKeyScanW(ord(name))
        if code == -1:
            raise ValueError("there is no key for %r on this keyboard" % name)
        return code & 0xFF
    raise ValueError("unknown key: %r" % name)


def key_event(vk, up=False):
    flags = (0x0001 if vk in EXTENDED else 0) | (0x0002 if up else 0)
    user32.keybd_event(vk, 0, flags, 0)


def hotkey(*keys):
    """Hold all keys down in order, then release them in reverse order."""
    if not keys:
        raise ValueError("give at least one key")
    codes = [key_code(k) for k in keys]
    try:
        for vk in codes:
            key_event(vk)
            time.sleep(0.02)
    finally:
        for vk in reversed(codes):
            key_event(vk, up=True)
            time.sleep(0.02)


if __name__ == "__main__":
    time.sleep(3)  # click into a text box that has some text
    hotkey("ctrl", "a")
    print("pressed Ctrl+A")
