"""mute_volume.py - mute, unmute or check the speakers.

Standalone file. Run it with:  python mute_volume.py
Needs pycaw (already installed: pip install pycaw).
mute_volume()   unmute_volume()   toggle_mute()   is_muted()
"""
from pycaw.pycaw import AudioUtilities


def endpoint():
    return AudioUtilities.GetSpeakers().EndpointVolume


def is_muted():
    return bool(endpoint().GetMute())


def mute_volume():
    endpoint().SetMute(1, None)


def unmute_volume():
    endpoint().SetMute(0, None)


def toggle_mute():
    endpoint().SetMute(0 if is_muted() else 1, None)
    return is_muted()


if __name__ == "__main__":
    print("muted:", is_muted())
