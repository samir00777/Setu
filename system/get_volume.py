"""get_volume.py - read the speaker volume (0-100).

Standalone file. Run it with:  python get_volume.py
Needs pycaw (already installed: pip install pycaw).
"""
from pycaw.pycaw import AudioUtilities


def endpoint():
    return AudioUtilities.GetSpeakers().EndpointVolume


def get_volume():
    return round(endpoint().GetMasterVolumeLevelScalar() * 100)


if __name__ == "__main__":
    print("volume:", get_volume())
