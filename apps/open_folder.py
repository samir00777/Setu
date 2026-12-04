"""open_folder.py - open a folder in File Explorer.

Standalone file. Run it with:  python open_folder.py
open_folder("C:/Users/me/Downloads")
open_folder("~/Documents")    -> '~' means your user folder
"""
import os


def open_folder(path):
    path = os.path.abspath(os.path.expanduser(path))
    if not os.path.isdir(path):
        raise FileNotFoundError(path)
    os.startfile(path)
    return path


if __name__ == "__main__":
    print(open_folder("~/Downloads"))
