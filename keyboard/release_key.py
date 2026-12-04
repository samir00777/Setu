"""release_key.py - release a key that hold_key.py is holding down.

Standalone file: needs nothing except Python. Run it with:  python release_key.py
"""
import ctypes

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


def release_key(key):
    """Release `key` (key-up)."""
    vk = key_code(key)
    user32.keybd_event(vk, 0, (0x0001 if vk in EXTENDED else 0) | 0x0002, 0)


if __name__ == "__main__":
    for k in ("shift", "ctrl", "alt"):
        release_key(k)
    print("released shift, ctrl, alt (use this if a key ever feels stuck)")
