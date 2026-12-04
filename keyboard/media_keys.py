"""media_keys.py - volume and media keys: volume up/down/mute, play/pause, next, previous, stop.

Standalone file: needs nothing except Python. Run it with:  python media_keys.py
"""
import ctypes
import time

user32 = ctypes.windll.user32

VOLUME_MUTE = 0xAD
VOLUME_DOWN = 0xAE
VOLUME_UP = 0xAF
NEXT_TRACK = 0xB0
PREV_TRACK = 0xB1
STOP = 0xB2
PLAY_PAUSE = 0xB3


def media_key(vk, times=1):
    for _ in range(times):
        user32.keybd_event(vk, 0, 0, 0)
        user32.keybd_event(vk, 0, 0x0002, 0)
        time.sleep(0.03)


def volume_up(times=1):
    media_key(VOLUME_UP, times)


def volume_down(times=1):
    media_key(VOLUME_DOWN, times)


def volume_mute():
    media_key(VOLUME_MUTE)


def play_pause():
    media_key(PLAY_PAUSE)


def next_track():
    media_key(NEXT_TRACK)


def prev_track():
    media_key(PREV_TRACK)


def stop():
    media_key(STOP)


if __name__ == "__main__":
    volume_up(2)
    volume_down(2)
    print("volume up 2, then down 2")
