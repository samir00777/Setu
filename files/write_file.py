"""write_file.py - write text to a file (replace it, or add to the end).

Standalone file. Run it with:  python write_file.py
write_file("notes.txt", "hello")                 -> replaces the content
write_file("notes.txt", "more", append=True)     -> adds to the end
Missing folders are created. Returns the path.
"""
import os


def write_file(path, text, append=False, encoding="utf-8"):
    if not isinstance(path, (str, os.PathLike)):
        raise TypeError("path must be text, got %r" % type(path).__name__)
    path = os.path.abspath(path)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "a" if append else "w", encoding=encoding) as f:
        f.write(text)
    return path


if __name__ == "__main__":
    print(write_file("demo_written.txt", "hello"))
