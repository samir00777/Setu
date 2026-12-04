"""open_default_browser.py - open a web address in your normal default browser.

Standalone file. Run it with:  python open_default_browser.py
Needs nothing except Python. Use this when an app is not installed and the website
is the fallback. (For full automation use start_browser.py and the files next to it.)
"""
import webbrowser


def open_default_browser(url="about:blank"):
    if not isinstance(url, str) or not url.strip():
        raise ValueError("url is empty")
    url = url.strip()
    if "://" in url:
        if url.split("://", 1)[0].lower() not in ("http", "https"):
            raise ValueError("only http and https addresses are allowed, got %r" % url)
    elif url != "about:blank":
        url = "https://" + url
    if not webbrowser.open(url):
        raise RuntimeError("could not open the default browser")
    return url


if __name__ == "__main__":
    print(open_default_browser("example.com"))
