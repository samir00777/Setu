"""wait_until.py - keep checking a condition until it becomes true.

Standalone file. Run it with:  python wait_until.py
wait_until(lambda: os.path.exists("done.txt"), timeout=30)
Returns the condition's value (True or whatever it returned) or None if `timeout` runs out.
Options: interval=0.3 (seconds between checks).
"""
import time


def wait_until(condition, timeout=10, interval=0.3):
    if not callable(condition):
        raise TypeError("condition must be a function")
    if timeout < 0:
        raise ValueError("timeout cannot be negative")
    end = time.time() + timeout
    while True:
        value = condition()
        if value:
            return value
        if time.time() >= end:
            return None
        time.sleep(interval)


if __name__ == "__main__":
    start = time.time()
    print("result:", wait_until(lambda: time.time() - start > 2, timeout=5))
