"""read_file.py - read a text file and return its content.

Standalone file. Run it with:  python read_file.py
read_file("notes.txt")                 -> the whole text
read_file("notes.txt", max_chars=500)  -> only the first 500 characters
"""
import os


def read_file(path, encoding="utf-8", max_chars=None):
    if not isinstance(path, (str, os.PathLike)):
        raise TypeError("path must be text, got %r" % type(path).__name__)
    with open(os.path.abspath(path), "r", encoding=encoding, errors="replace") as f:
        return f.read() if max_chars is None else f.read(max_chars)


if __name__ == "__main__":
    print(read_file(__file__, max_chars=200))
