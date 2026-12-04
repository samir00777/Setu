"""move_file.py - move a file or folder to another place.

Standalone file. Run it with:  python move_file.py
move_file("a.txt", "C:/Users/me/Documents")        -> moved into that folder
move_file("a.txt", "C:/Users/me/Documents/b.txt")  -> moved and renamed
Returns the new path. Raises FileExistsError instead of overwriting something.
"""
import os
import shutil


def move_file(source, destination):
    if not isinstance(source, (str, os.PathLike)):
        raise TypeError("source must be text, got %r" % type(source).__name__)
    if not isinstance(destination, (str, os.PathLike)):
        raise TypeError("destination must be text, got %r" % type(destination).__name__)
    source = os.path.abspath(source)
    destination = os.path.abspath(destination)
    target = os.path.join(destination, os.path.basename(source)) if os.path.isdir(destination) else destination
    if os.path.exists(target):
        raise FileExistsError(target)
    os.makedirs(os.path.dirname(target), exist_ok=True)
    shutil.move(source, target)
    return target


if __name__ == "__main__":
    print("example: move_file('a.txt', 'C:/Users/me/Documents')")
