"""action_log.py - record every action and its result in a log file.

Standalone file. Run it with:  python action_log.py
log_action("click", {"x": 10, "y": 20}, "ok")   -> adds one line to logs/actions.log
@logged                                         -> put above a function to log every call
Each line is JSON: time, action, details, result. Read it back with read_log().
The log folder is named `logs`, next to this file.
"""
import functools
import json
import os
import threading
import time

_lock = threading.Lock()  # several threads logging at once must not mix their lines
LOG_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "logs", "actions.log")


def log_action(action, details=None, result=None):
    os.makedirs(os.path.dirname(LOG_FILE), exist_ok=True)
    line = {
        "time": time.strftime("%Y-%m-%d %H:%M:%S"),
        "action": action,
        "details": details,
        "result": result,
    }
    text = json.dumps(line, ensure_ascii=False, default=str) + "\n"
    with _lock:
        with open(LOG_FILE, "a", encoding="utf-8") as f:
            f.write(text)


def logged(function):
    """Decorator: logs the call, its arguments and the result (or the error)."""
    @functools.wraps(function)
    def wrapper(*args, **kwargs):
        details = {"args": args, "kwargs": kwargs}
        try:
            result = function(*args, **kwargs)
        except Exception as error:
            log_action(function.__name__, details, "ERROR: %s" % error)
            raise
        log_action(function.__name__, details, result)
        return result
    return wrapper


def read_log(last=20):
    """Return the last `last` log lines as a list of dicts (damaged lines are skipped)."""
    if last <= 0 or not os.path.exists(LOG_FILE):
        return []
    entries = []
    with open(LOG_FILE, encoding="utf-8") as f:
        for line in f.read().splitlines()[-last:]:
            try:
                entries.append(json.loads(line))
            except ValueError:
                continue
    return entries


if __name__ == "__main__":
    @logged
    def add(a, b):
        return a + b

    add(2, 3)
    for entry in read_log(5):
        print(entry)
