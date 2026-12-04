"""create_folder.py - create a new folder (and any missing parent folders).

Standalone file. Run it with:  python create_folder.py
create_folder("C:/Users/me/Projects/new") -> the path. Fine if it already exists.
"""
import os


def create_folder(path):
    if not isinstance(path, (str, os.PathLike)):
        raise TypeError("path must be text, got %r" % type(path).__name__)
    path = os.path.abspath(path)
    os.makedirs(path, exist_ok=True)
    return path


if __name__ == "__main__":
    print(create_folder("demo_folder"))
