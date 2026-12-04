"""launch.py - start an app by name (or open a program path).

Standalone file. Run it with:  python launch.py
launch("notepad")      -> starts it, returns the app that was found
launch("zzzz")         -> None (not installed - the caller can open the browser instead)
launch("C:/Tools/x.exe")  -> starts that file
Works for normal programs and Microsoft Store apps.
"""
import difflib
import os
import subprocess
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


def normalize(text):
    return "".join(c for c in text.lower() if c.isalnum())


def find_app(name, cutoff=0.7, apps=None):
    """Find the installed app that best matches `name` (spelling does not have to be exact:
    'whats app' finds 'WhatsApp'). Returns {'name', 'app_id', 'score'} or None."""
    if not isinstance(name, str):
        raise TypeError("app name must be text, got %r" % (name,))
    if not normalize(name):
        return None
    wanted = normalize(name)
    best, best_score = None, 0.0
    for app in (apps if apps is not None else scan_apps()):
        n = normalize(app["name"])
        if n == wanted:
            score = 1.0
        elif len(wanted) >= 3 and len(n) >= 3 and (n.startswith(wanted) or wanted.startswith(n)):
            score = 0.9
        elif len(wanted) >= 3 and wanted in n:
            score = 0.8
        else:
            score = difflib.SequenceMatcher(None, wanted, n).ratio()
        if score > best_score:
            best, best_score = app, score
    if best is None or best_score < cutoff:
        return None
    return dict(best, score=round(best_score, 2))


def launch(name):
    if not isinstance(name, str):
        raise TypeError("app name must be text, got %r" % (name,))
    if os.path.exists(name):
        os.startfile(os.path.abspath(name))
        return {"name": name, "app_id": os.path.abspath(name), "score": 1.0}
    app = find_app(name)
    if app is None:
        return None
    subprocess.Popen(["explorer.exe", "shell:AppsFolder\\" + app["app_id"]])
    return app


if __name__ == "__main__":
    print(launch("calculator"))
