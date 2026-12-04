"""copy_file.py - copy a file or a whole folder.

Standalone file. Run it with:  python copy_file.py
copy_file("a.txt", "C:/Users/me/Documents")        -> copied into that folder
copy_file("a.txt", "C:/Users/me/Documents/b.txt")  -> copied under a new name
Returns the new path. Raises FileExistsError instead of overwriting something.
"""
import os
import shutil


def copy_file(source, destination):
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
    if os.path.isdir(source):
        shutil.copytree(source, target)
    else:
        shutil.copy2(source, target)
    return target


if __name__ == "__main__":
    print("example: copy_file('a.txt', 'C:/Users/me/Documents')")
