"""switch_tab.py - go to another tab, or list the open tabs.

Standalone file. Run it with:  python switch_tab.py
Needs playwright (already installed) and start_browser.py to have been run.
list_tabs()                    -> [{'index': 0, 'title': '...', 'url': '...'}, ...]
switch_tab(1)                  -> show tab number 1 (0 = first tab)
switch_tab("youtube")          -> show the first tab whose title or address contains this
"""
import os

from playwright.sync_api import sync_playwright

PORT = 9222  # the port start_browser.py opens


def fix_url(url):
    """Add https:// when the address has no scheme (about:blank and file: are left alone)."""
    if "://" in url or url.startswith(("about:", "file:", "data:", "chrome:", "edge:")):
        return url
    return "https://" + url


def connect(p, port=PORT):
    """Attach to the browser that start_browser.py started."""
    try:
        return p.chromium.connect_over_cdp("http://127.0.0.1:%d" % port)
    except Exception:
        raise RuntimeError("no assistant browser is running - call start_browser() first")


STATE_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "active_tab.txt")


def target_id(page):
    """The browser's own id of a tab (stays the same while the tab lives)."""
    session = page.context.new_cdp_session(page)
    try:
        return session.send("Target.getTargetInfo")["targetInfo"]["targetId"]
    finally:
        session.detach()


def remember(page):
    """Remember this tab as the one the assistant works on (until another one is chosen)."""
    try:
        with open(STATE_FILE, "w", encoding="utf-8") as f:
            f.write(target_id(page))
    except Exception:
        pass


def forget():
    try:
        os.remove(STATE_FILE)
    except OSError:
        pass


def active_page(browser):
    """The tab the assistant works on: the one it last opened or switched to; if that is gone,
    the tab you are looking at; failing that, the newest tab."""
    pages = browser.contexts[0].pages
    if not pages:
        page = browser.contexts[0].new_page()
        remember(page)
        return page
    try:
        with open(STATE_FILE, encoding="utf-8") as f:
            wanted = f.read().strip()
    except OSError:
        wanted = ""
    if wanted:
        for page in pages:
            try:
                if target_id(page) == wanted:
                    return page
            except Exception:
                pass
    chosen = pages[-1]
    for page in pages:
        try:
            if page.evaluate("document.visibilityState") == "visible":
                chosen = page
                break
        except Exception:
            pass
    remember(chosen)
    return chosen


def list_tabs():
    with sync_playwright() as p:
        pages = connect(p).contexts[0].pages
        return [{"index": i, "title": pg.title(), "url": pg.url} for i, pg in enumerate(pages)]


def switch_tab(target):
    if isinstance(target, bool) or not isinstance(target, (int, str)):
        raise TypeError("target must be a tab number or text, got %r" % (target,))
    if isinstance(target, str) and not target.strip():
        raise ValueError("tab text is empty")
    with sync_playwright() as p:
        pages = connect(p).contexts[0].pages
        if isinstance(target, int):
            page = pages[target]
        else:
            wanted = target.lower()
            page = next((pg for pg in pages if wanted in pg.title().lower() or wanted in pg.url.lower()), None)
            if page is None:
                raise LookupError("no tab matches %r" % target)
        page.bring_to_front()
        remember(page)
        return page.title()


if __name__ == "__main__":
    for tab in list_tabs():
        print(tab)
