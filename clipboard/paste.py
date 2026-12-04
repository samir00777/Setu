"""paste.py - paste the clipboard into the front window (sends Ctrl+V).

Standalone file. Run it with:  python paste.py
"""
import ctypes
import time

user32 = ctypes.windll.user32


def paste():
    user32.keybd_event(0x11, 0, 0, 0)       # ctrl down
    user32.keybd_event(0x56, 0, 0, 0)       # v down
    user32.keybd_event(0x56, 0, 0x0002, 0)  # v up
    user32.keybd_event(0x11, 0, 0x0002, 0)  # ctrl up
    time.sleep(0.1)


if __name__ == "__main__":
    time.sleep(3)  # click into a text box now
    paste()
    print("pasted")
