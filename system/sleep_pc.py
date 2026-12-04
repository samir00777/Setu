"""sleep_pc.py - put the computer to sleep.

Standalone file. Run it with:  python sleep_pc.py   (it sleeps your PC right away!)
"""
import ctypes


def sleep_pc():
    # SetSuspendState(hibernate=False, force=False, wakeup_events_disabled=False)
    ctypes.windll.powrprof.SetSuspendState(0, 0, 0)


if __name__ == "__main__":
    sleep_pc()
