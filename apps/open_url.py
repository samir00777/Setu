"""open_url.py - open a web address in the default browser.

Standalone file. Run it with:  python open_url.py
open_url("youtube.com")  -> https://youtube.com opens in your default browser
Needs nothing except Python.
"""
import webbrowser


def open_url(url):
    if not isinstance(url, str) or not url.strip():
        raise ValueError("url is empty")
    url = url.strip()
    if "://" in url:
        if url.split("://", 1)[0].lower() not in ("http", "https"):
            raise ValueError("only http and https addresses are allowed, got %r" % url)
    else:
        url = "https://" + url
    if not webbrowser.open(url):
        raise RuntimeError("could not open the default browser")
    return url


if __name__ == "__main__":
    print(open_url("example.com"))
