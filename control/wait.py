"""wait.py - pause for a number of seconds.

Standalone file. Run it with:  python wait.py
"""
import time


def wait(seconds):
    time.sleep(seconds)


if __name__ == "__main__":
    print("waiting 2 seconds...")
    wait(2)
    print("done")
