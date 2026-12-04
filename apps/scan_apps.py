"""scan_apps.py - build the list of installed apps (the "app index").

Standalone file. Run it with:  python scan_apps.py
Reads the Windows Start menu list, so it includes normal programs AND Microsoft Store apps.
Needs nothing except Python and Windows PowerShell.
Each app: {'name': 'Notepad', 'app_id': '...'}
"""
import subprocess

START_APPS_COMMAND = (
    "[Console]::OutputEncoding=[Text.Encoding]::UTF8; "
    "Get-StartApps | ForEach-Object { $_.Name + [char]9 + $_.AppID }"
)


def scan_apps():
    """List every app in the Start menu (classic programs and Microsoft Store apps).
    Returns [{'name': 'Notepad', 'app_id': '...'}, ...] sorted by name."""
    try:
        run = subprocess.run(["powershell", "-NoProfile", "-Command", START_APPS_COMMAND],
                             capture_output=True, timeout=60)
    except (OSError, subprocess.SubprocessError) as error:
        raise RuntimeError("could not read the list of installed apps: %s" % error) from None
    apps = {}
    for row in run.stdout.decode("utf-8", "replace").splitlines():
        if "\t" in row:
            name, app_id = row.split("\t", 1)
            apps.setdefault(app_id.strip(), {"name": name.strip(), "app_id": app_id.strip()})
    return sorted(apps.values(), key=lambda a: a["name"].lower())


if __name__ == "__main__":
    found = scan_apps()
    print(len(found), "apps found. First 15:")
    for a in found[0:]:
        print(" ", a)
