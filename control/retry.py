"""retry.py - run an action again if it fails.

Standalone file. Run it with:  python retry.py
retry(lambda: click_control("Send"), times=3, delay=1)
Returns what the action returns. If every try fails, the last error is raised.
An action that returns False or None also counts as a failure when fail_on_falsy=True.
"""
import time


def retry(action, times=3, delay=0.5, fail_on_falsy=False):
    if isinstance(times, bool) or not isinstance(times, int) or times < 1:
        raise ValueError("times must be a whole number of 1 or more, got %r" % (times,))
    if not callable(action):
        raise TypeError("action must be a function")
    last_error = None
    for attempt in range(1, times + 1):
        try:
            result = action()
            if not (fail_on_falsy and not result):
                return result
            last_error = RuntimeError("action returned %r" % (result,))
        except Exception as error:
            last_error = error
        if attempt < times:
            time.sleep(delay)
    raise last_error


if __name__ == "__main__":
    tries = []

    def flaky():
        tries.append(1)
        if len(tries) < 3:
            raise RuntimeError("not yet")
        return "worked on try %d" % len(tries)

    print(retry(flaky, times=5, delay=0.1))
