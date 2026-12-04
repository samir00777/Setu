"""set_volume.py - set or change the speaker volume.

Standalone file. Run it with:  python set_volume.py
Needs pycaw (already installed: pip install pycaw).
set_volume(40)      -> volume becomes 40 (0-100)
change_volume(+10)  -> 10 louder   (-10 = quieter)
Both return the new volume.
"""
from pycaw.pycaw import AudioUtilities


def endpoint():
    return AudioUtilities.GetSpeakers().EndpointVolume


def set_volume(percent):
    if isinstance(percent, bool) or not isinstance(percent, (int, float)) or percent != percent:
        raise TypeError("percent must be a number, got %r" % (percent,))
    percent = max(0, min(100, percent))
    endpoint().SetMasterVolumeLevelScalar(percent / 100, None)
    return percent


def change_volume(delta):
    if isinstance(delta, bool) or not isinstance(delta, (int, float)) or delta != delta:
        raise TypeError("delta must be a number, got %r" % (delta,))
    current = round(endpoint().GetMasterVolumeLevelScalar() * 100)
    return set_volume(current + delta)


if __name__ == "__main__":
    print("example: set_volume(40)")
