"""delete_file.py - delete a file or folder by sending it to the Recycle Bin.

Standalone file. Run it with:  python delete_file.py
Needs send2trash (already installed: pip install send2trash).
Nothing is erased for good: you can restore it from the Recycle Bin.
"""
import os

from send2trash import send2trash


def delete_file(path):
    if not isinstance(path, (str, os.PathLike)):
        raise TypeError("path must be text, got %r" % type(path).__name__)
    path = os.path.abspath(path)
    if not os.path.exists(path):
        raise FileNotFoundError(path)
    send2trash(path)
    return True


if __name__ == "__main__":
    print("example: delete_file('C:/Users/me/old.txt')")
