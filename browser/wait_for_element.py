"""wait_for_element.py - wait until something appears on the web page.

Standalone file. Run it with:  python wait_for_element.py
Needs playwright (already installed) and start_browser.py to have been run.
wait_for_element(text="Sign in", timeout=10)   -> True when it shows up, False after 10 seconds
wait_for_element(selector="#results")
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


def wait_for_element(selector=None, text=None, timeout=10):
    if not selector and not text:
        raise ValueError("give a selector or a text")
    if timeout < 0:
        raise ValueError("timeout cannot be negative")
    with sync_playwright() as p:
        page = active_page(connect(p))
        target = page.locator(selector).first if selector else page.get_by_text(text).first
        if timeout == 0:  # Playwright reads 0 as "wait forever", so look exactly once instead
            return target.is_visible()
        try:
            target.wait_for(state="visible", timeout=timeout * 1000)
            return True
        except Exception:
            return False


if __name__ == "__main__":
    print(wait_for_element(text="Example Domain", timeout=5))
