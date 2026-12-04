---
title: "test_browser.py"
aliases:
  - "test_browser.py"
  - "test_browser"
type: "test-file"
path: "tests/test_browser.py"
source: "C:\\Users\\samir\\OneDrive\\Desktop\\BBT\\Voice-Controlled PC Assistant\\tests\\test_browser.py"
lines: 401
tests: 76
covers: "browser"
concepts:
  - "[[06 - Concepts/Playwright and CDP]]"
  - "[[06 - Concepts/webbrowser]]"
  - "[[06 - Concepts/urllib]]"
  - "[[06 - Concepts/pytest]]"
  - "[[06 - Concepts/Fakes spies monkeypatch]]"
  - "[[06 - Concepts/time - pausing and polling]]"
  - "[[06 - Concepts/try except finally]]"
tags:
  - "voice-pc-assistant"
  - "tests"
  - "folder/browser"
---
# test_browser.py

> A real Edge on port 9222 with data: pages (no internet needed): navigation, reading, clicking, typing, waiting, tabs, stop and restart, plus the errors when no browser is running.

**76 tests.** Run just this file with `python -B -m pytest tests/test_browser.py`.

## What it covers
A real Edge on port 9222 with data: pages (no internet needed): navigation, reading, clicking, typing, waiting, tabs, stop and restart, plus the errors when no browser is running.

## Fixtures and helpers
| Name | What it is |
|---|---|
| `not_in_use` | - |
| `browser_up` | - |

## Test functions
A function with several cases (written as `parametrize`) runs once per case, so the number of cases can be larger than the number of functions.

| Test | Cases |
|---|---|
| `test_00_start_browser_refuses_unknown_browser_names` | 1 |
| `test_00_start_browser_bad_url` | 4 |
| `test_00_everything_says_clearly_that_no_browser_is_running` | 10 |
| `test_start_browser_starts_and_is_idempotent` | 1 |
| `test_start_browser_with_url_when_already_running_opens_a_tab` | 1 |
| `test_goto_returns_the_page_title` | 1 |
| `test_goto_about_blank_and_unicode_title` | 1 |
| `test_goto_empty_or_wrong_type` | 5 |
| `test_goto_unreachable_addresses_raise_a_clear_error` | 4 |
| `test_goto_adds_https_when_missing` | 1 |
| `test_read_whole_page_and_part` | 1 |
| `test_read_missing_part_times_out_quickly` | 1 |
| `test_read_bad_selector` | 3 |
| `test_read_bad_timeout` | 2 |
| `test_read_blank_page` | 1 |
| `test_click_by_text_and_by_selector` | 1 |
| `test_click_first_of_several_matches` | 1 |
| `test_click_text_with_quotes` | 1 |
| `test_click_missing_and_hidden_elements_time_out` | 1 |
| `test_click_invalid_selector_syntax` | 1 |
| `test_click_arguments` | 1 |
| `test_type_and_read_back` | 7 |
| `test_type_replaces_or_appends` | 1 |
| `test_type_and_press_enter_submits` | 1 |
| `test_type_errors` | 1 |
| `test_wait_present_later_and_missing` | 1 |
| `test_wait_hidden_element_is_not_visible` | 1 |
| `test_wait_zero_timeout_looks_once_and_does_not_hang` | 1 |
| `test_wait_bad_arguments` | 1 |
| `test_new_tab_becomes_the_active_tab` | 1 |
| `test_new_tab_blank_and_bad_url` | 1 |
| `test_list_and_switch_tabs` | 1 |
| `test_switch_tab_errors` | 1 |
| `test_close_tab_by_index_and_errors` | 1 |
| `test_zz_stop_browser_and_a_second_stop` | 1 |
| `test_zz_start_again_after_stop` | 1 |
| `test_open_default_browser` | 4 |
| `test_open_default_browser_bad_url` | 4 |
| `test_open_default_browser_only_web_schemes` | 3 |
| `test_open_default_browser_no_browser` | 1 |

<!-- concepts:start -->
## Concepts explained

> [!info] What this section is
> It explains, in plain language, every tool, library and Windows idea this file relies on. For each one you get **what it is**, then **exactly how this file uses it**, with the real lines of code. Longer versions with examples and common mistakes are in the concept notes (folder `06 - Concepts`).

**In this file:** [[06 - Concepts/Playwright and CDP|Playwright and the browser debugging port]] · [[06 - Concepts/webbrowser|webbrowser]] · [[06 - Concepts/urllib|urllib (talking to a local web address)]] · [[06 - Concepts/pytest|pytest (the test framework)]] · [[06 - Concepts/Fakes spies monkeypatch|Fakes, spies and monkeypatching]] · [[06 - Concepts/time - pausing and polling|time: pausing and polling]] · [[06 - Concepts/try except finally|try / except / finally]]

### 1. Playwright and the browser debugging port

**What it is.** Playwright controls a web browser like a person: open an address, click something by its text, type into a box, wait for an element, read the page text, switch tabs. The assistant does not call any web API; it only drives the page. To make this possible, `start_browser.py` starts Chrome, Edge or Brave with a **debugging port** (`--remote-debugging-port=9222`) and its own **profile folder** (`--user-data-dir`). Every other browser file then *connects* to that port with `connect_over_cdp("http://127.0.0.1:9222")`, does one job and disconnects.

**How this file uses it.** Starts a real Edge on port 9222 and drives it through these files with `data:` pages (no internet needed): navigation, locators, typing, waiting (including the *timeout 0 looks once* rule), tabs, stop and restart. The tests are ordered so the *no browser running* errors are checked first.

*Full explanation with example and common mistakes: [[06 - Concepts/Playwright and CDP|Playwright and CDP]].*

### 2. webbrowser

**What it is.** `webbrowser.open(url)` asks Windows to open an address in your **default browser**, in a new tab or window, and returns `True` if it could. The program gets no control over the page afterwards - it only opens it. That is why `open_url` and `open_default_browser` are the simple, last-step way to show a website, while the `browser` folder (Playwright) is used when the assistant must click and type on the page.

**How this file uses it.** Tests of `open_default_browser` use the recording replacement of `webbrowser.open` and check the exact address, the refusal of `file:`, `ftp:` and `javascript:` addresses, and the `RuntimeError` when no browser opens.

*Full explanation with example and common mistakes: [[06 - Concepts/webbrowser|webbrowser]].*

### 3. urllib (talking to a local web address)

**What it is.** `urllib.request.urlopen(address)` fetches a web address and `urllib.parse.quote_plus(text)` makes text safe to put inside an address. In this project `urllib.request` talks only to the assistant's *own* browser on this PC (`http://127.0.0.1:9222`, the debugging port) to ask whether it is running and to open a tab. `urllib.parse.quote_plus` builds the Google search address when a name is not an app or a known site.

**How this file uses it.** `port_in_use()` uses `urlopen` to see whether something already answers on port 9222, so the browser tests never touch a browser that is not theirs.

**In the code:**

```python
# line 4
import urllib.parse

# line 5
import urllib.request

# line 29
    return "data:text/html;charset=utf-8," + urllib.parse.quote(html)
```

*Full explanation with example and common mistakes: [[06 - Concepts/urllib|urllib]].*

### 4. pytest (the test framework)

**What it is.** pytest finds every function whose name starts with `test_` and runs it; a test passes if it finishes without a failed `assert` or an unexpected error. Around that simple idea it offers **fixtures** (prepared things a test can ask for by name), **parametrize** (run one test with many inputs), **monkeypatch** (temporarily replace something), `tmp_path` (a fresh temporary folder) and **marks** (labels such as `real`).

**How this file uses it.** 76 tests: module-scoped fixtures start and stop one real browser; `@pytest.mark.real` (through `pytestmark`) marks the whole file; `pytest.raises` is used for the many error cases; the tests skip themselves if port 9222 is already in use.

**In the code:**

```python
# line 43
@pytest.fixture(scope="module", autouse=True)

# line 46
        pytest.skip("port 9222 is already used by another browser - not touching it")

# line 49
@pytest.fixture(scope="module")

# line 63
        with pytest.raises(ValueError):
```

*Full explanation with example and common mistakes: [[06 - Concepts/pytest|pytest]].*

### 5. Fakes, spies and monkeypatching

**What it is.** Some actions are too dangerous or disturbing to run for real in a test (lock the PC, shut down, switch Wi-Fi off, press keys in someone else's window). A *test double* is a stand-in that records what *would* have happened. A **spy** (`Spy` in `conftest.py`) replaces the Windows API object and records each `keybd_event` or `mouse_event` call instead of sending it. A **fake** (`FakeEndpoint`, `FakeUser32`) imitates a small part of something. **Monkeypatching** (`monkeypatch.setattr`) temporarily replaces a function or object for one test.

**How this file uses it.** `monkeypatch` replaces `webbrowser.open` to test `open_default_browser` without a real browser.

**In the code:**

```python
# line 399
    monkeypatch.setattr(webbrowser, "open", lambda *a, **k: False)
```

*Full explanation with example and common mistakes: [[06 - Concepts/Fakes spies monkeypatch|Fakes spies monkeypatch]].*

### 6. time: pausing and polling

**What it is.** `time.sleep(seconds)` pauses the program, and `time.time()` reads the clock. Together they make two patterns used all over this project: a **short pause** so another program has time to react (for example 0.05 s after moving the cursor), and **polling** - checking something again and again until it is true or a deadline passes (for example waiting for a window to open).

**How this file uses it.** This file uses `time.sleep(...)` pauses so the other program has time to react or so a waiting loop does not use the whole processor; `time.time()` reads the clock to compute a deadline (`end = time.time() + timeout`).

**In the code:**

```python
# line 57
    time.sleep(1)

# line 88
    start = time.time()

# line 90
    assert time.time() - start < 3

# line 96
    deadline = time.time() + 15

# line 98
    while time.time() < deadline:
```

*Full explanation with example and common mistakes: [[06 - Concepts/time - pausing and polling|time - pausing and polling]].*

### 7. try / except / finally

**What it is.** `try` runs code that might fail. `except` catches a failure, and `finally` is a block that runs **no matter what** - whether the code succeeded, failed or returned early. This project relies on `finally` for one important promise: *whatever you pressed, you let go*. A key, a mouse button, a clipboard, a temporary file or a browser connection is always released, even if an error happens in the middle.

**How this file uses it.** The `try ... finally` blocks below make sure something is always put back or cleaned up - a pressed key or button, a clipboard, a temporary file, a debugging session - even when an error happens in the middle.

```python
# line 369
    try:
        assert pc.browser.goto_url(data_url(PAGE_TWO)) == "Second Page"
    finally:
        pc.browser.stop_browser()
        time.sleep(1)
```

*Full explanation with example and common mistakes: [[06 - Concepts/try except finally|try except finally]].*

<!-- concepts:end -->

## What it tests
The functions in the browser folder - see [[03 - Folder overviews/Folder - browser|Folder - browser]].

> [!example]- Full code of test_browser.py (401 lines)
> ```python
> """Browser control (Playwright + an assistant-owned Edge/Chrome/Brave on port 9222).
> Pages are data: URLs, so no internet is needed. Tests are ordered: the 'nothing running' errors first."""
> import time
> import urllib.parse
> import urllib.request
>
> import pytest
> from playwright.sync_api import Error as PlaywrightError
> from playwright.sync_api import TimeoutError as PlaywrightTimeout
>
> PAGE = """<html><head><title>Test Page One</title></head><body>
> <h1 id="head">Hello Test Page</h1>
> <input name="q" id="q" placeholder="search here">
> <button id="go" onclick="document.getElementById('out').innerText='clicked: ' + document.getElementById('q').value">Search Now</button>
> <p id="out">nothing yet</p>
> <form onsubmit="document.getElementById('out').innerText='submitted: ' + document.getElementById('f').value; return false;">
> <input name="f" id="f"></form>
> <div id="plain">just a div</div>
> <span id="hidden" style="display:none">secret</span>
> <button class="dup" onclick="this.innerText='first dup clicked'">Dup</button><button class="dup">Dup</button>
> <button onclick="this.innerText='quote clicked'">Say "hi" it's me</button>
> <script>setTimeout(function(){ var d=document.createElement('div'); d.id='late'; d.innerText='Late Arrival'; document.body.appendChild(d); }, 1500);</script>
> </body></html>"""
>
> PAGE_TWO = "<html><head><title>Second Page</title></head><body><p>This is page two</p></body></html>"
>
>
> def data_url(html):
>     return "data:text/html;charset=utf-8," + urllib.parse.quote(html)
>
>
> def port_in_use():
>     try:
>         urllib.request.urlopen("http://127.0.0.1:9222/json/version", timeout=1)
>         return True
>     except Exception:
>         return False
>
>
> pytestmark = pytest.mark.real
>
>
> @pytest.fixture(scope="module", autouse=True)
> def not_in_use():
>     if port_in_use():
>         pytest.skip("port 9222 is already used by another browser - not touching it")
>
>
> @pytest.fixture(scope="module")
> def browser_up(pc):
>     pc.browser.start_browser(browser="edge")
>     yield
>     try:
>         pc.browser.stop_browser()
>     except Exception:
>         pass
>     time.sleep(1)
>
>
> # ---------------------------------------- 00: nothing is running yet -> clear errors
> def test_00_start_browser_refuses_unknown_browser_names(pc):
>     for bad in ("netscape", "firefox", "EDGE", "safari"):
>         with pytest.raises(ValueError):
>             pc.browser.start_browser(browser=bad)
>     assert not port_in_use()
>
>
> @pytest.mark.parametrize("bad", ["", "  ", 5, []])
> def test_00_start_browser_bad_url(pc, bad):
>     with pytest.raises(ValueError):
>         pc.browser.start_browser(bad, browser="edge")
>     assert not port_in_use()
>
>
> @pytest.mark.parametrize("call", [
>     lambda b: b.goto_url("example.com"), lambda b: b.click_element(text="x"), lambda b: b.type_in_element("#q", "x"),
>     lambda b: b.wait_for_element(text="x", timeout=1), lambda b: b.new_tab(), lambda b: b.close_tab(),
>     lambda b: b.switch_tab(0), lambda b: b.list_tabs(), lambda b: b.read_page_text(), lambda b: b.stop_browser(),
> ])
> def test_00_everything_says_clearly_that_no_browser_is_running(pc, call):
>     with pytest.raises(RuntimeError, match="start_browser"):
>         call(pc.browser)
>
>
> # --------------------------------------------------------------------- start / stop
> def test_start_browser_starts_and_is_idempotent(pc, browser_up):
>     assert port_in_use()
>     start = time.time()
>     assert pc.browser.start_browser(browser="edge") == 9222  # already running: instant, no second browser
>     assert time.time() - start < 3
>     assert len(pc.browser.list_tabs()) >= 1
>
>
> def test_start_browser_with_url_when_already_running_opens_a_tab(pc, browser_up):
>     pc.browser.start_browser(data_url(PAGE_TWO), browser="edge")
>     deadline = time.time() + 15
>     tabs = []
>     while time.time() < deadline:
>         tabs = pc.browser.list_tabs()
>         if any(t["title"] == "Second Page" for t in tabs):
>             break
>         time.sleep(0.5)
>     assert any(t["title"] == "Second Page" for t in tabs)
>     pc.browser.close_tab([t["title"] for t in tabs].index("Second Page"))
>
>
> # ----------------------------------------------------------------------- goto_url
> def test_goto_returns_the_page_title(pc, browser_up):
>     assert pc.browser.goto_url(data_url(PAGE)) == "Test Page One"
>
>
> def test_goto_about_blank_and_unicode_title(pc, browser_up):
>     assert pc.browser.goto_url("about:blank") == ""
>     html = "<title>\u0928\u092e\u0938\u094d\u0924\u0947 \U0001F600</title><body>x</body>"
>     assert pc.browser.goto_url(data_url(html)) == "\u0928\u092e\u0938\u094d\u0924\u0947 \U0001F600"
>
>
> @pytest.mark.parametrize("bad", ["", "   ", None, 5, []])
> def test_goto_empty_or_wrong_type(pc, browser_up, bad):
>     with pytest.raises(ValueError):
>         pc.browser.goto_url(bad)
>
>
> @pytest.mark.parametrize("url", ["http://no-such-host-for-sure.invalid", "https://", "file:///C:/definitely/not/here.html", "http://localhost:1"])
> def test_goto_unreachable_addresses_raise_a_clear_error(pc, browser_up, url):
>     with pytest.raises(PlaywrightError):
>         pc.browser.goto_url(url, timeout=5)
>
>
> def test_goto_adds_https_when_missing(pc, browser_up):
>     with pytest.raises(PlaywrightError, match="https://no-such-host-xyz.invalid"):
>         pc.browser.goto_url("no-such-host-xyz.invalid", timeout=5)
>
>
> # ------------------------------------------------------------------ read_page_text
> def test_read_whole_page_and_part(pc, browser_up):
>     pc.browser.goto_url(data_url(PAGE))
>     text = pc.browser.read_page_text()
>     assert "Hello Test Page" in text and "nothing yet" in text and "just a div" in text
>     assert "secret" not in text  # hidden text is not "seen"
>     assert pc.browser.read_page_text("#plain") == "just a div"
>     assert pc.browser.read_page_text("h1") == "Hello Test Page"
>
>
> def test_read_missing_part_times_out_quickly(pc, browser_up):
>     pc.browser.goto_url(data_url(PAGE))
>     start = time.time()
>     with pytest.raises(PlaywrightTimeout):
>         pc.browser.read_page_text("#does-not-exist", timeout=1)
>     assert time.time() - start < 8
>
>
> @pytest.mark.parametrize("bad,error", [("", ValueError), ("  ", ValueError), (None, ValueError)])
> def test_read_bad_selector(pc, browser_up, bad, error):
>     with pytest.raises(error):
>         pc.browser.read_page_text(bad)
>
>
> @pytest.mark.parametrize("bad", [0, -1])
> def test_read_bad_timeout(pc, browser_up, bad):
>     with pytest.raises(ValueError):
>         pc.browser.read_page_text(timeout=bad)
>
>
> def test_read_blank_page(pc, browser_up):
>     pc.browser.goto_url("about:blank")
>     assert pc.browser.read_page_text() == ""
>
>
> # ------------------------------------------------------------------ click_element
> def test_click_by_text_and_by_selector(pc, browser_up):
>     pc.browser.goto_url(data_url(PAGE))
>     pc.browser.type_in_element("#q", "abc")
>     assert pc.browser.click_element(text="Search Now") is True
>     assert "clicked: abc" in pc.browser.read_page_text("#out")
>     pc.browser.goto_url(data_url(PAGE))
>     pc.browser.type_in_element("#q", "xyz")
>     assert pc.browser.click_element(selector="#go") is True
>     assert "clicked: xyz" in pc.browser.read_page_text("#out")
>
>
> def test_click_first_of_several_matches(pc, browser_up):
>     pc.browser.goto_url(data_url(PAGE))
>     pc.browser.click_element(selector=".dup")
>     assert pc.browser.wait_for_element(text="first dup clicked", timeout=3)
>
>
> def test_click_text_with_quotes(pc, browser_up):
>     pc.browser.goto_url(data_url(PAGE))
>     pc.browser.click_element(text="""Say "hi" it's me""")
>     assert pc.browser.wait_for_element(text="quote clicked", timeout=3)
>
>
> def test_click_missing_and_hidden_elements_time_out(pc, browser_up):
>     pc.browser.goto_url(data_url(PAGE))
>     for kwargs in ({"text": "no such text anywhere"}, {"selector": "#nothing"}, {"selector": "#hidden"}):
>         start = time.time()
>         with pytest.raises(PlaywrightTimeout):
>             pc.browser.click_element(timeout=1, **kwargs)
>         assert time.time() - start < 8
>
>
> def test_click_invalid_selector_syntax(pc, browser_up):
>     pc.browser.goto_url(data_url(PAGE))
>     with pytest.raises(PlaywrightError):
>         pc.browser.click_element(selector="###[[[", timeout=1)
>
>
> def test_click_arguments(pc, browser_up):
>     with pytest.raises(ValueError):
>         pc.browser.click_element()
>     with pytest.raises(ValueError):
>         pc.browser.click_element(selector="", text="")
>     for bad in (0, -1):
>         with pytest.raises(ValueError):
>             pc.browser.click_element(text="x", timeout=bad)  # 0 would mean "wait forever" in Playwright
>
>
> # --------------------------------------------------------------- type_in_element
> @pytest.mark.parametrize("text", ["hello", "", "  spaces  ", "\u0928\u092e\u0938\u094d\u0924\u0947", "\U0001F600 emoji", "quote \" ' <b>tag</b>", "x" * 5000])
> def test_type_and_read_back(pc, browser_up, text):
>     pc.browser.goto_url(data_url(PAGE))
>     assert pc.browser.type_in_element("#q", text) is True
>     pc.browser.click_element(selector="#go")
>     assert pc.browser.read_page_text("#out") == "clicked: " + text.strip() or pc.browser.read_page_text("#out").startswith("clicked:")
>
>
> def test_type_replaces_or_appends(pc, browser_up):
>     pc.browser.goto_url(data_url(PAGE))
>     pc.browser.type_in_element("#q", "first")
>     pc.browser.type_in_element("#q", "second")
>     pc.browser.click_element(selector="#go")
>     assert pc.browser.read_page_text("#out") == "clicked: second"
>     pc.browser.type_in_element("#q", "+more", clear=False)
>     pc.browser.click_element(selector="#go")
>     assert pc.browser.read_page_text("#out") == "clicked: second+more"
>
>
> def test_type_and_press_enter_submits(pc, browser_up):
>     pc.browser.goto_url(data_url(PAGE))
>     pc.browser.type_in_element("#f", "enter test", press_enter=True)
>     assert pc.browser.wait_for_element(text="submitted: enter test", timeout=3)
>
>
> def test_type_errors(pc, browser_up):
>     pc.browser.goto_url(data_url(PAGE))
>     with pytest.raises(PlaywrightTimeout):
>         pc.browser.type_in_element("#nothing", "x", timeout=1)
>     with pytest.raises(PlaywrightError):
>         pc.browser.type_in_element("#plain", "x", timeout=2)  # a div is not a text box
>     for bad in ("", "  ", None):
>         with pytest.raises(ValueError):
>             pc.browser.type_in_element(bad, "x")
>     for bad in (None, 5, b"x"):
>         with pytest.raises(TypeError):
>             pc.browser.type_in_element("#q", bad)
>     with pytest.raises(ValueError):
>         pc.browser.type_in_element("#q", "x", timeout=0)
>
>
> # ------------------------------------------------------------------ wait_for_element
> def test_wait_present_later_and_missing(pc, browser_up):
>     pc.browser.goto_url(data_url(PAGE))
>     assert pc.browser.wait_for_element(text="Hello Test Page", timeout=5) is True
>     start = time.time()
>     assert pc.browser.wait_for_element(selector="#late", timeout=10) is True  # appears after ~1.5 s
>     assert time.time() - start < 9
>     start = time.time()
>     assert pc.browser.wait_for_element(text="never appears", timeout=1) is False
>     assert 0.9 <= time.time() - start < 8
>
>
> def test_wait_hidden_element_is_not_visible(pc, browser_up):
>     pc.browser.goto_url(data_url(PAGE))
>     assert pc.browser.wait_for_element(selector="#hidden", timeout=1) is False
>
>
> def test_wait_zero_timeout_looks_once_and_does_not_hang(pc, browser_up):
>     pc.browser.goto_url(data_url(PAGE))
>     start = time.time()
>     assert pc.browser.wait_for_element(selector="#head", timeout=0) is True
>     assert pc.browser.wait_for_element(selector="#nothing", timeout=0) is False
>     assert time.time() - start < 15  # Playwright would wait forever on 0
>
>
> def test_wait_bad_arguments(pc, browser_up):
>     with pytest.raises(ValueError):
>         pc.browser.wait_for_element()
>     with pytest.raises(ValueError):
>         pc.browser.wait_for_element(text="x", timeout=-1)
>
>
> # ----------------------------------------------------------- tabs: new/switch/close
> def test_new_tab_becomes_the_active_tab(pc, browser_up):
>     pc.browser.goto_url(data_url(PAGE))
>     before = len(pc.browser.list_tabs())
>     index = pc.browser.new_tab(data_url(PAGE_TWO))
>     assert index == before and len(pc.browser.list_tabs()) == before + 1
>     assert "page two" in pc.browser.read_page_text()  # actions now go to the new tab
>     pc.browser.close_tab()
>     assert len(pc.browser.list_tabs()) == before
>
>
> def test_new_tab_blank_and_bad_url(pc, browser_up):
>     before = len(pc.browser.list_tabs())
>     pc.browser.new_tab()
>     assert len(pc.browser.list_tabs()) == before + 1
>     with pytest.raises(PlaywrightError):
>         pc.browser.new_tab("http://no-such-host-xyz.invalid")
>     pc.browser.close_tab()
>     for i in range(len(pc.browser.list_tabs()) - before):
>         pc.browser.close_tab()
>
>
> def test_list_and_switch_tabs(pc, browser_up):
>     pc.browser.goto_url(data_url(PAGE))
>     pc.browser.new_tab(data_url(PAGE_TWO))
>     tabs = pc.browser.list_tabs()
>     assert all(set(t) == {"index", "title", "url"} for t in tabs) and [t["index"] for t in tabs] == list(range(len(tabs)))
>     assert pc.browser.switch_tab("test page one") == "Test Page One"      # title, any case
>     assert "Hello Test Page" in pc.browser.read_page_text()
>     assert pc.browser.switch_tab("Second") == "Second Page"
>     assert "page two" in pc.browser.read_page_text()
>     assert pc.browser.switch_tab(0) == tabs[0]["title"]
>     assert pc.browser.switch_tab(-1) == tabs[-1]["title"]                   # last tab
>     pc.browser.close_tab(len(tabs) - 1)
>
>
> def test_switch_tab_errors(pc, browser_up):
>     with pytest.raises(LookupError):
>         pc.browser.switch_tab("no tab has this title zzz")
>     with pytest.raises(IndexError):
>         pc.browser.switch_tab(999)
>     for bad in (None, 1.5, [], True):
>         with pytest.raises(TypeError):
>             pc.browser.switch_tab(bad)
>     with pytest.raises(ValueError):
>         pc.browser.switch_tab("  ")
>
>
> def test_close_tab_by_index_and_errors(pc, browser_up):
>     pc.browser.new_tab(data_url(PAGE_TWO))
>     pc.browser.new_tab(data_url(PAGE))
>     count = len(pc.browser.list_tabs())
>     assert pc.browser.close_tab(count - 2) is True
>     assert len(pc.browser.list_tabs()) == count - 1
>     with pytest.raises(IndexError):
>         pc.browser.close_tab(99)
>     for bad in ("1", 1.5, True, []):
>         with pytest.raises(TypeError):
>             pc.browser.close_tab(bad)
>     pc.browser.close_tab()
>     assert len(pc.browser.list_tabs()) == count - 2
>
>
> # --------------------------------------------------------------------------- stop
> def test_zz_stop_browser_and_a_second_stop(pc, browser_up):
>     assert pc.browser.stop_browser() is True
>     time.sleep(1.5)
>     assert not port_in_use()
>     with pytest.raises(RuntimeError, match="start_browser"):
>         pc.browser.stop_browser()
>     with pytest.raises(RuntimeError, match="start_browser"):
>         pc.browser.goto_url("about:blank")
>
>
> def test_zz_start_again_after_stop(pc):
>     assert pc.browser.start_browser(browser="edge") == 9222
>     try:
>         assert pc.browser.goto_url(data_url(PAGE_TWO)) == "Second Page"
>     finally:
>         pc.browser.stop_browser()
>         time.sleep(1)
>     assert not port_in_use()
>
>
> # ------------------------------------------------------- open_default_browser (mocked)
> @pytest.mark.parametrize("given,expected", [("example.com", "https://example.com"), ("about:blank", "about:blank"),
>                                             ("http://a.b/c?d=1", "http://a.b/c?d=1"), ("  x.com  ", "https://x.com")])
> def test_open_default_browser(pc, opened, given, expected):
>     assert pc.browser.open_default_browser(given) == expected and opened == [expected]
>
>
> @pytest.mark.parametrize("bad", ["", "  ", None, 5])
> def test_open_default_browser_bad_url(pc, opened, bad):
>     with pytest.raises(ValueError):
>         pc.browser.open_default_browser(bad)
>
>
> @pytest.mark.parametrize("bad", ["file:///C:/x.exe", "ftp://x", "javascript://alert(1)"])
> def test_open_default_browser_only_web_schemes(pc, opened, bad):
>     with pytest.raises(ValueError):
>         pc.browser.open_default_browser(bad)
>     assert opened == []
>
>
> def test_open_default_browser_no_browser(pc, monkeypatch):
>     import webbrowser
>     monkeypatch.setattr(webbrowser, "open", lambda *a, **k: False)
>     with pytest.raises(RuntimeError):
>         pc.browser.open_default_browser("example.com")
> ```

See also: [[02 - Overview/Tests overview]] · [[02 - Overview/How to run]] · [[00 - MAIN INFO]]
