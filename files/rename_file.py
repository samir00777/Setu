"""rename_file.py - rename a file or folder (it stays in the same place).

Standalone file. Run it with:  python rename_file.py
rename_file("C:/Users/me/a.txt", "b.txt")  -> 'C:/Users/me/b.txt'
Raises FileExistsError instead of overwriting something.
"""
import os


def rename_file(path, new_name):
    if not isinstance(path, (str, os.PathLike)):
        raise TypeError("path must be text, got %r" % type(path).__name__)
    if not isinstance(new_name, str) or not new_name.strip():
        raise ValueError("new name is empty")
    if os.path.basename(new_name) != new_name or new_name in (".", ".."):
        raise ValueError("new_name must be a plain name without folders, got %r" % (new_name,))
    path = os.path.abspath(path)
    target = os.path.join(os.path.dirname(path), new_name)
    if os.path.exists(target):
        raise FileExistsError(target)
    os.rename(path, target)
    return target


if __name__ == "__main__":
    print("example: rename_file('C:/Users/me/a.txt', 'b.txt')")
