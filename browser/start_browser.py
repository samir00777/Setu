"""start_browser.py - start the assistant's own browser that the other files here can control.

Standalone file. Run it with:  python start_browser.py
Needs nothing except Python and an installed Chrome, Edge or Brave.
start_browser()                      -> starts it (or reuses it if already running)
start_browser("youtube.com")         -> and opens that page
start_browser(browser="brave")       -> choose 'chrome', 'edge' or 'brave'
It uses its OWN profile folder (browser_profile, next to this file), so logins such as
WhatsApp Web or Gmail are remembered between runs and your normal browser is untouched.
"""
import os
import subprocess
import time
import urllib.request

PORT = 9222
PROGRAM_FILES = [os.environ.get("ProgramFiles", r"C:\Program Files"),
                 os.environ.get("ProgramFiles(x86)", r"C:\Program Files (x86)"),
                 os.environ.get("LocalAppData", "")]
EXE_PATHS = {
    "chrome": [r"Google\Chrome\Application\chrome.exe"],
    "edge": [r"Microsoft\Edge\Application\msedge.exe"],
    "brave": [r"BraveSoftware\Brave-Browser\Application\brave.exe"],
}


def is_running(port=PORT):
    try:
        urllib.request.urlopen("http://127.0.0.1:%d/json/version" % port, timeout=1)
        return True
    except Exception:
        return False


def find_browser(name=None):
    if name and name not in EXE_PATHS:
        raise ValueError("browser must be one of %s, got %r" % (sorted(EXE_PATHS), name))
    for key in ([name] if name else ["chrome", "edge", "brave"]):
        for base in PROGRAM_FILES:
            for rel in EXE_PATHS[key]:
                path = os.path.join(base, rel)
                if os.path.exists(path):
                    return path
    raise FileNotFoundError("no Chrome, Edge or Brave found")


def start_browser(url=None, browser=None, port=PORT):
    if url is not None and (not isinstance(url, str) or not url.strip()):
        raise ValueError("url is empty")
    if is_running(port):
        if url:  # already running: show the page in a new tab
            target = url.strip() if "://" in url or url.startswith(("about:", "file:", "data:", "chrome:", "edge:")) else "https://" + url.strip()
            request = urllib.request.Request("http://127.0.0.1:%d/json/new?%s" % (port, target), method="PUT")
            urllib.request.urlopen(request, timeout=5).read()
        return port
    profile = os.path.join(os.path.dirname(os.path.abspath(__file__)), "browser_profile")
    if url and "://" not in url and not url.startswith(("about:", "file:", "data:", "chrome:", "edge:")):
        url = "https://" + url
    subprocess.Popen([
        find_browser(browser), "--remote-debugging-port=%d" % port, "--user-data-dir=" + profile,
        "--no-first-run", "--no-default-browser-check", "--disable-sync", url or "about:blank",
    ])
    for _ in range(50):
        if is_running(port):
            return port
        time.sleep(0.2)
    raise RuntimeError("the browser did not start")


if __name__ == "__main__":
    print("started on port", start_browser("example.com"))
