"""shutdown_pc.py - shut the computer down after a delay, and cancel it.

Standalone file. Run it with:  python shutdown_pc.py   (it only shows the example)
shutdown_pc(60)     -> the PC shuts down in 60 seconds (default 30)
cancel_shutdown()   -> stops a shutdown that was scheduled
DANGEROUS: unsaved work is lost. Ask the user to confirm before calling it.
"""
import subprocess


def shutdown_pc(delay=30):
    if isinstance(delay, bool) or not isinstance(delay, (int, float)) or delay != delay:
        raise TypeError("delay must be a number of seconds, got %r" % (delay,))
    if not 0 <= delay <= 315360000:
        raise ValueError("delay must be between 0 and 315360000 seconds, got %r" % (delay,))
    subprocess.run(["shutdown", "/s", "/t", str(int(delay))], check=True)


def cancel_shutdown():
    subprocess.run(["shutdown", "/a"])


if __name__ == "__main__":
    print("example: shutdown_pc(60)  then  cancel_shutdown()")
