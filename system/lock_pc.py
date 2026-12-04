"""lock_pc.py - lock the computer (like Win+L).

Standalone file. Run it with:  python lock_pc.py   (it locks your PC right away!)
"""
import ctypes


def lock_pc():
    ctypes.windll.user32.LockWorkStation()


if __name__ == "__main__":
    lock_pc()
