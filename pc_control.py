"""pc_control.py - ONE file that connects every function of the project.

Run it with:  python pc_control.py         (prints the list of everything you can call)

Three ways to use it:

1. By group:        import pc_control as pc
                    pc.mouse.click(500, 300)
                    pc.keyboard.type_text("hello")
                    pc.window.focus_window("notepad")

2. By name (this is what the voice/AI part will use later):
                    pc.run("mouse.click", 500, 300)
                    pc.run("apps.open_app", "youtube")

   run() is the guarded way: it asks before dangerous actions (delete, shutdown, kill...)
   and writes every action to control/logs/actions.log.  pc.mouse.click(...) is the direct way.

3. The smart workflow:  pc.open_app("youtube")
       - already running      -> bring its window to the front
       - installed, not open  -> start it
       - not installed        -> open the website in your default browser
                                 (or a web search if the name is not a known website)

The 90 small files stay standalone. This file only loads them when first used,
so importing it is instant.
"""
import ast
import difflib
import importlib.util
import json
import os
import re
import sys
import types
import urllib.parse

ROOT = os.path.dirname(os.path.abspath(__file__))

# folder -> file -> exported functions. A pair ("name", "function") renames an export.
MANIFEST = {
    "mouse": {
        "move": ["move", "get_position"],
        "click": ["click", "double_click", "right_click", "middle_click"],
        "drag": ["drag"],
        "scroll": ["scroll", "scroll_up", "scroll_down", "scroll_left", "scroll_right"],
        "hold_release": ["hold", "release"],
    },
    "keyboard": {
        "type_text": ["type_text"],
        "paste_text": ["paste_text"],
        "press_key": [("press", "press")],
        "hotkey": ["hotkey"],
        "hold_key": ["hold_key"],
        "release_key": ["release_key"],
        "media_keys": ["volume_up", "volume_down", "volume_mute", "play_pause",
                       "next_track", "prev_track", ("media_stop", "stop")],
    },
    "screen": {
        "get_screen_size": ["get_screen_size", "get_monitors"],
        "screenshot": ["screenshot"],
        "get_pixel_color": ["get_pixel_color", "get_pixel_hex"],
        "read_text": ["read_text"],
        "find_text": ["find_text", "find_all_text"],
        "find_image": ["find_image"],
        "wait_for_text": ["wait_for_text"],
        "wait_for_image": ["wait_for_image"],
    },
    "window": {
        "list_windows": ["list_windows"],
        "find_window": ["find_window"],
        "focus_window": ["focus_window"],
        "minimize_window": ["minimize_window"],
        "maximize_window": ["maximize_window"],
        "restore_window": ["restore_window"],
        "close_window": ["close_window"],
        "move_window": ["move_window"],
        "resize_window": ["resize_window"],
        "get_active_window": ["get_active_window"],
        "wait_for_window": ["wait_for_window"],
    },
    "ui_control": {
        "list_controls": ["list_controls"],
        "click_control": ["click_control"],
        "set_text": ["set_text"],
        "get_text": ["get_text"],
        "select_item": ["select_item"],
        "check_control": ["check_control", "is_checked"],
        "uncheck_control": ["uncheck_control"],
        "expand_control": ["expand_control", "collapse_control"],
        "wait_for_control": ["wait_for_control"],
    },
    "apps": {
        "scan_apps": ["scan_apps"],
        "find_app": ["find_app"],
        "launch": ["launch"],
        "is_running": ["is_running", "running_processes"],
        "kill": ["kill"],
        "open_file": ["open_file"],
        "open_folder": ["open_folder"],
        "open_url": ["open_url"],
    },
    "browser": {
        "open_default_browser": ["open_default_browser"],
        "start_browser": ["start_browser"],
        "stop_browser": ["stop_browser"],
        "goto_url": ["goto_url"],
        "click_element": ["click_element"],
        "type_in_element": ["type_in_element"],
        "wait_for_element": ["wait_for_element"],
        "new_tab": ["new_tab"],
        "close_tab": ["close_tab"],
        "switch_tab": ["switch_tab", "list_tabs"],
        "read_page_text": ["read_page_text"],
    },
    "clipboard": {
        "get_clipboard": ["get_clipboard"],
        "set_clipboard": ["set_clipboard"],
        "copy_selection": ["copy_selection"],
        "paste": ["paste"],
    },
    "system": {
        "get_volume": ["get_volume"],
        "set_volume": ["set_volume", "change_volume"],
        "mute_volume": ["mute_volume", "unmute_volume", "toggle_mute", "is_muted"],
        "brightness_control": ["get_brightness", "set_brightness"],
        "lock_pc": ["lock_pc"],
        "sleep_pc": ["sleep_pc"],
        "shutdown_pc": ["shutdown_pc", "cancel_shutdown"],
        "restart_pc": ["restart_pc", "cancel_restart"],
        "wifi_control": ["wifi_state", "wifi_on", "wifi_off"],
        "bluetooth_control": ["bluetooth_state", "bluetooth_on", "bluetooth_off"],
        "battery_status": ["battery_status"],
        "screenshot_save": ["screenshot_save"],
    },
    "files": {
        "search_file": ["search_file"],
        "create_file": ["create_file"],
        "create_folder": ["create_folder"],
        "move_file": ["move_file"],
        "copy_file": ["copy_file"],
        "rename_file": ["rename_file"],
        "delete_file": ["delete_file"],
        "read_file": ["read_file"],
        "write_file": ["write_file"],
    },
    "control": {
        "wait": ["wait"],
        "wait_until": ["wait_until"],
        "retry": ["retry"],
        "kill_switch": ["start_kill_switch", "is_stopped", "release_everything"],
        "action_log": ["log_action", "logged", "read_log"],
        "safe_mode": ["set_safe_mode", "level_of", "confirm_action"],
    },
}

_modules = {}


def _module(folder, file):
    """Load one of the standalone files the first time it is needed."""
    key = (folder, file)
    if key not in _modules:
        path = os.path.join(ROOT, folder, file + ".py")
        if not os.path.isfile(path):
            raise FileNotFoundError("missing project file: %s" % path)
        spec = importlib.util.spec_from_file_location("pc_%s_%s" % (folder, file), path)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        _modules[key] = module
    return _modules[key]


def _first_line(folder, file):
    try:
        with open(os.path.join(ROOT, folder, file + ".py"), encoding="utf-8") as f:
            doc = ast.get_docstring(ast.parse(f.read())) or ""
        return doc.splitlines()[0] if doc else ""
    except (OSError, SyntaxError):
        return ""


def _make(folder, file, func, public):
    def action(*args, **kwargs):
        return getattr(_module(folder, file), func)(*args, **kwargs)

    action.__name__ = public
    action.__qualname__ = "%s.%s" % (folder, public)
    action.__doc__ = "%s\n(%s/%s.py -> %s)" % (_first_line(folder, file), folder, file, func)
    return action


ACTIONS = {}
for _folder, _files in MANIFEST.items():
    _group = types.SimpleNamespace()
    for _file, _exports in _files.items():
        for _item in _exports:
            _public, _func = _item if isinstance(_item, tuple) else (_item, _item)
            _action = _make(_folder, _file, _func, _public)
            setattr(_group, _public, _action)
            ACTIONS["%s.%s" % (_folder, _public)] = _action
    globals()[_folder] = _group

# ------------------------------------------------------------------ open_app
BUILTIN_WEBSITES = {
    "youtube": "https://www.youtube.com", "gmail": "https://mail.google.com",
    "google": "https://www.google.com", "github": "https://github.com",
    "whatsapp": "https://web.whatsapp.com", "facebook": "https://www.facebook.com",
    "instagram": "https://www.instagram.com", "twitter": "https://x.com", "x": "https://x.com",
    "linkedin": "https://www.linkedin.com", "reddit": "https://www.reddit.com",
    "amazon": "https://www.amazon.in", "flipkart": "https://www.flipkart.com",
    "netflix": "https://www.netflix.com", "spotify": "https://open.spotify.com",
    "stackoverflow": "https://stackoverflow.com", "wikipedia": "https://www.wikipedia.org",
    "googlemaps": "https://maps.google.com", "maps": "https://maps.google.com",
    "googledrive": "https://drive.google.com", "drive": "https://drive.google.com",
    "googledocs": "https://docs.google.com", "docs": "https://docs.google.com",
    "chatgpt": "https://chatgpt.com", "claude": "https://claude.ai",
    "telegram": "https://web.telegram.org", "discord": "https://discord.com/app",
    "zoom": "https://zoom.us", "googlemeet": "https://meet.google.com",
    "outlook": "https://outlook.live.com", "yahoo": "https://www.yahoo.com",
    "bing": "https://www.bing.com", "pinterest": "https://www.pinterest.com",
    "twitch": "https://www.twitch.tv", "hotstar": "https://www.hotstar.com",
    "primevideo": "https://www.primevideo.com", "paytm": "https://paytm.com",
    "yt": "https://www.youtube.com", "fb": "https://www.facebook.com", "insta": "https://www.instagram.com",
}
WEBSITES_FILE = os.path.join(ROOT, "data", "websites.json")
DOMAIN = re.compile(r"^([\w-]+(\.[\w-]+)+|localhost)(:\d+)?(/\S*)?$", re.I)
FILE_EXTENSIONS = {"txt", "pdf", "doc", "docx", "xls", "xlsx", "ppt", "pptx", "csv", "py", "js", "exe", "msi",
                   "zip", "rar", "png", "jpg", "jpeg", "gif", "mp3", "mp4", "json", "xml", "log", "bat", "md"}
MAX_NAME_LENGTH = 200


def looks_like_web_address(text):
    """'youtube.com', 'www.site.co.in/page', 'localhost:3000' -> True;  'notes.txt', 'my app' -> False."""
    if not DOMAIN.match(text):
        return False
    host = re.split(r"[/:]", text, 1)[0]
    return host.lower() == "localhost" or host.rsplit(".", 1)[-1].lower() not in FILE_EXTENSIONS
SEPARATORS = re.compile(r"\s[-–—|·]\s")


def normalize(text):
    return "".join(c for c in text.lower() if c.isalnum())


def load_websites():
    """Known websites: the built-in list plus data/websites.json (a damaged file is ignored)."""
    sites = dict(BUILTIN_WEBSITES)
    try:
        with open(WEBSITES_FILE, encoding="utf-8") as f:
            extra = json.load(f)
        if isinstance(extra, dict):
            for key, url in extra.items():
                if isinstance(key, str) and isinstance(url, str) and url.strip():
                    sites[normalize(key)] = url.strip()
    except (OSError, ValueError):
        pass
    return sites


def find_running_window(name):
    """The open window that belongs to `name`, or None.
    Matches the program name (chrome.exe) or a whole part of the title
    ('YouTube' in 'Code With Harry - YouTube - Brave')."""
    wanted = normalize(name)
    if len(wanted) < 2:
        return None
    by_process, by_title = None, None
    for w in window.list_windows():
        title = w["title"]
        if title == "Program Manager":
            continue
        process = normalize(w["process"].rsplit(".", 1)[0]) if w["process"] else ""
        if by_process is None and process and (process == wanted or (len(wanted) >= 3 and process.startswith(wanted))):
            by_process = w
        parts = [normalize(p) for p in SEPARATORS.split(title)] + [normalize(title)]
        if by_title is None and wanted in parts:
            by_title = w
    return by_process or by_title


def focus_result(win):
    """Bring a window to the front (restoring it first if minimized) and describe what happened."""
    foreground = window.focus_window(win["hwnd"])
    if win["state"] == "minimized":
        window.restore_window(win["hwnd"])
        foreground = window.focus_window(win["hwnd"])
    return {"ok": True, "action": "focused", "detail": win["title"], "foreground": bool(foreground)}


def open_app(name, wait=0):
    """Open an app the smart way. Returns {'ok', 'action', 'detail'}.

    action = 'focused'          the app was already open: its window came to the front
             'launched'         the app is installed: it was started
             'opened_website'   not installed: the website opened in the default browser
             'searched_web'     not a known website: a web search opened in the browser
    wait   = seconds to wait for the window of a launched app (0 = do not wait)
    """
    if not isinstance(name, str):
        raise TypeError("app name must be text, got %r" % (name,))
    name = name.strip()
    if len(name) >= 2 and name[0] == name[-1] and name[0] in "\"'":  # remove ONE matching pair of quotes
        name = name[1:-1].strip()
    if not name:
        raise ValueError("app name is empty")
    if len(name) > MAX_NAME_LENGTH:
        raise ValueError("app name is too long (limit %d characters)" % MAX_NAME_LENGTH)
    if any(ord(c) < 32 for c in name):
        raise ValueError("app name contains control characters")

    if "://" in name:  # the user said a full web address
        if name.split("://", 1)[0].lower() not in ("http", "https"):
            raise ValueError("only http and https addresses are allowed, got %r" % name)
        return {"ok": True, "action": "opened_website", "detail": apps.open_url(name)}
    if looks_like_web_address(name):
        return {"ok": True, "action": "opened_website", "detail": apps.open_url(name)}

    win = find_running_window(name)
    if win:
        return focus_result(win)

    note = None
    try:
        app = apps.find_app(name)
    except Exception as error:  # the Start-menu list could not be read: carry on with the website fallback
        app, note = None, "could not check installed apps: %s" % error
    if app:
        win = find_running_window(app["name"])  # "calculater" -> Calculator, which may already be open
        if win:
            return focus_result(win)
        try:
            started = apps.launch(app["name"])
        except Exception as error:  # could not start it: fall back to the website below
            started, note = None, "could not start %s: %s" % (app["name"], error)
        if started:
            if wait:
                window.wait_for_window(app["name"], timeout=wait)
            return {"ok": True, "action": "launched", "detail": app["name"]}

    url = load_websites().get(normalize(name))
    if url:
        apps.open_url(url)
        result = {"ok": True, "action": "opened_website", "detail": url}
    else:
        url = "https://www.google.com/search?q=" + urllib.parse.quote_plus(name)
        apps.open_url(url)
        result = {"ok": True, "action": "searched_web", "detail": url}
    if note:
        result["note"] = note
    return result


ACTIONS["apps.open_app"] = open_app
apps.open_app = open_app

# --------------------------------------------------------------- run / listing


def list_actions():
    """Every action name with a one-line description, sorted."""
    return {name: (fn.__doc__ or "").splitlines()[0] for name, fn in sorted(ACTIONS.items())}


def run(action, *args, confirm=True, log=True, **kwargs):
    """Run an action by name, e.g. run('mouse.click', 500, 300).

    - Dangerous actions (delete, shutdown, restart, kill, close_window) ask the user first;
      if nobody can answer, they are refused (PermissionError). confirm=False skips the question.
    - Every call is written to control/logs/actions.log (log=False to skip).
    """
    if action not in ACTIONS:
        close = difflib.get_close_matches(action, ACTIONS, n=3)
        raise KeyError("unknown action %r%s" % (action, ("; did you mean " + ", ".join(close)) if close else ""))
    short = action.split(".")[-1]
    if confirm:
        safe = _module("control", "safe_mode")
        if not safe.confirm_action(short, "Run %s?" % action):
            raise PermissionError("%s was not confirmed" % action)
    try:
        result = ACTIONS[action](*args, **kwargs)
    except Exception as error:
        if log:
            _module("control", "action_log").log_action(action, {"args": args, "kwargs": kwargs}, "ERROR: %s" % error)
        raise
    if log:
        _module("control", "action_log").log_action(action, {"args": args, "kwargs": kwargs}, result)
    return result


__all__ = ["ACTIONS", "run", "list_actions", "open_app"] + list(MANIFEST)

if __name__ == "__main__":
    actions = list_actions()
    print("%d actions available:\n" % len(actions))
    for key, doc in actions.items():
        print("  %-32s %s" % (key, doc[:70]))
