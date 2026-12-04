"""create_file.py - create a new file (optionally with text in it).

Standalone file. Run it with:  python create_file.py
create_file("C:/Users/me/notes.txt", "hello")  -> the path. Missing folders are created.
Raises FileExistsError if the file is already there (pass overwrite=True to replace it).
"""
import os


def create_file(path, content="", overwrite=False, encoding="utf-8"):
    if not isinstance(path, (str, os.PathLike)):
        raise TypeError("path must be text, got %r" % type(path).__name__)
    path = os.path.abspath(path)
    if os.path.exists(path) and not overwrite:
        raise FileExistsError(path)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding=encoding) as f:
        f.write(content)
    return path


if __name__ == "__main__":
    print(create_file("demo_created.txt", "hello", overwrite=True))
