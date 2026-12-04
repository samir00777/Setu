"""brightness_control.py - read or set the screen brightness (0-100).

Standalone file. Run it with:  python brightness_control.py
Works on laptop screens and monitors that support it. Needs only Windows PowerShell.
get_brightness()    -> current brightness, or None if this screen cannot be controlled
set_brightness(50)  -> sets it; returns True on success
"""
import subprocess


def _powershell(command):
    return subprocess.run(["powershell", "-NoProfile", "-Command", command],
                          capture_output=True, text=True, timeout=30)


def get_brightness():
    run = _powershell("(Get-CimInstance -Namespace root/WMI -ClassName WmiMonitorBrightness).CurrentBrightness")
    text = run.stdout.strip().splitlines()
    return int(text[0]) if text and text[0].isdigit() else None


def set_brightness(percent):
    if isinstance(percent, bool) or not isinstance(percent, (int, float)) or percent != percent:
        raise TypeError("percent must be a number, got %r" % (percent,))
    percent = max(0, min(100, int(percent)))
    run = _powershell(
        "Get-CimInstance -Namespace root/WMI -ClassName WmiMonitorBrightnessMethods | "
        "Invoke-CimMethod -MethodName WmiSetBrightness "
        "-Arguments @{Timeout=[uint32]1; Brightness=[byte]%d}" % percent
    )
    return run.returncode == 0


if __name__ == "__main__":
    print("brightness:", get_brightness())
