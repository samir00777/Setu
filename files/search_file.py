"""search_file.py - find files or folders by name.

Standalone file. Run it with:  python search_file.py
Needs nothing except Python.

search_file("resume")                          -> paths whose name contains 'resume' (any case)
search_file("*.pdf")                           -> wildcards work too
search_file("report", root="D:/Work", kind="file")   kind = 'any', 'file' or 'folder'
Options: max_results=50, timeout=30 (seconds). Default search place: your user folder.
"""
import fnmatch
import os
import time


def search_file(name, root=None, kind="any", max_results=50, timeout=30):
    if root is not None and not isinstance(root, (str, os.PathLike)):
        raise TypeError("root must be text, got %r" % type(root).__name__)
    if not isinstance(name, str) or not name.strip():
        raise ValueError("name to search for is empty")
    if max_results <= 0:
        return []
    root = root or os.path.expanduser("~")
    pattern = name.lower() if any(c in name for c in "*?[") else "*%s*" % name.lower()
    end = time.time() + timeout
    found = []
    for folder, dirs, filenames in os.walk(root):
        if time.time() > end:
            break
        dirs[:] = [d for d in dirs if d not in ("node_modules", "$RECYCLE.BIN", ".git", "AppData")]
        names = []
        if kind in ("any", "folder"):
            names += [(d, True) for d in dirs]
        if kind in ("any", "file"):
            names += [(f, False) for f in filenames]
        for n, _ in names:
            if fnmatch.fnmatch(n.lower(), pattern):
                found.append(os.path.join(folder, n))
                if len(found) >= max_results:
                    return found
    return found


if __name__ == "__main__":
    for p in search_file("PROJECT_DOC", root=os.path.expanduser("~/OneDrive/Desktop")):
        print(p)
