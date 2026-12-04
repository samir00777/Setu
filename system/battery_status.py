"""battery_status.py - battery level and charging state.

Standalone file. Run it with:  python battery_status.py
Needs psutil (already installed: pip install psutil).
battery_status() -> {'percent': 80, 'plugged_in': True, 'minutes_left': 95 or None}
Returns None on a PC without a battery.
"""
import psutil


def battery_status():
    b = psutil.sensors_battery()
    if b is None:
        return None
    left = b.secsleft // 60 if isinstance(b.secsleft, int) and b.secsleft >= 0 else None
    return {"percent": round(b.percent), "plugged_in": bool(b.power_plugged), "minutes_left": left}


if __name__ == "__main__":
    print(battery_status())
