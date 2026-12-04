"""hold_key.py - hold a key down (for example Shift) until release_key.py releases it.

Standalone file: needs nothing except Python. Run it with:  python hold_key.py
Always release what you hold, otherwise the key stays "stuck" down.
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
    name = name.lower()
    if name in KEYS:
        return KEYS[name]
    if len(name) == 1:
        return user32.VkKeyScanW(ord(name)) & 0xFF
    raise ValueError("unknown key: %r" % name)


def hold_key(key):
    """Press `key` and keep it held down."""
    vk = key_code(key)
    user32.keybd_event(vk, 0, 0x0001 if vk in EXTENDED else 0, 0)


if __name__ == "__main__":
    hold_key("j")
    time.sleep(1)
    user32.keybd_event(0x10, 0, 0x0002, 0)  # release shift again (demo onlyj)
    print("held shift for 1 second and released it")
