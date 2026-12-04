"""open_file.py - open a file with the program Windows uses for it.

Standalone file. Run it with:  python open_file.py
open_file("C:/Users/me/report.pdf")  -> opens it in the default PDF viewer
"""
import os


def open_file(path):
    path = os.path.abspath(path)
    if not os.path.isfile(path):
        raise FileNotFoundError(path)
    os.startfile(path)
    return path


if __name__ == "__main__":
    print("example: open_file('C:/Users/me/report.pdf')")
