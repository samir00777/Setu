"""restart_pc.py - restart the computer after a delay, and cancel it.

Standalone file. Run it with:  python restart_pc.py   (it only shows the example)
restart_pc(60)      -> the PC restarts in 60 seconds (default 30)
cancel_restart()    -> stops a restart that was scheduled
DANGEROUS: unsaved work is lost. Ask the user to confirm before calling it.
"""
import subprocess


def restart_pc(delay=30):
    if isinstance(delay, bool) or not isinstance(delay, (int, float)) or delay != delay:
        raise TypeError("delay must be a number of seconds, got %r" % (delay,))
    if not 0 <= delay <= 315360000:
        raise ValueError("delay must be between 0 and 315360000 seconds, got %r" % (delay,))
    subprocess.run(["shutdown", "/r", "/t", str(int(delay))], check=True)


def cancel_restart():
    subprocess.run(["shutdown", "/a"])


if __name__ == "__main__":
    print("example: restart_pc(60)  then  cancel_restart()")
