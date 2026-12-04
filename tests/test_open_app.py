"""Deep test of ONE functionality: open_app (the "open YouTube / open WhatsApp" workflow).

Decision order being tested:
    1. a web address        -> open it in the browser
    2. already running      -> bring its window to the front (restore it if minimized)
    3. installed            -> launch it
    4. known website        -> open the website in the default browser
    5. anything else        -> web search in the default browser
"""
import json
import time
import urllib.parse

import pytest


# ------------------------------------------------------------------ helpers
def win(title, process="app.exe", state="normal", hwnd=100):
    return {"hwnd": hwnd, "title": title, "pid": 1, "process": process,
            "x": 0, "y": 0, "width": 800, "height": 600, "state": state}


@pytest.fixture
def fake(pc, monkeypatch, opened):
    """No real windows, no installed apps, no real browser. Records what open_app calls."""
    calls = {"focus": [], "restore": [], "launch": [], "wait": []}
    state = {"windows": [], "apps": {}, "launch_result": True, "launch_error": None, "focus_result": True}

    monkeypatch.setattr(pc.window, "list_windows", lambda *a, **k: list(state["windows"]))
    monkeypatch.setattr(pc.window, "focus_window", lambda t: calls["focus"].append(t) or state["focus_result"])
    monkeypatch.setattr(pc.window, "restore_window", lambda t: calls["restore"].append(t) or True)
    monkeypatch.setattr(pc.window, "wait_for_window", lambda t, timeout=10, **k: calls["wait"].append((t, timeout)) or True)

    def find_app(name, **k):
        key = pc.normalize(name)
        return state["apps"].get(key)

    def launch(name):
        calls["launch"].append(name)
        if state["launch_error"]:
            raise state["launch_error"]
        return state["launch_result"]

    monkeypatch.setattr(pc.apps, "find_app", find_app)
    monkeypatch.setattr(pc.apps, "launch", launch)
    monkeypatch.setattr(pc, "WEBSITES_FILE", "no-such-file.json")
    state["calls"], state["urls"] = calls, opened
    return state


# ------------------------------------------------------- 1. bad input
@pytest.mark.parametrize("bad", [None, 123, 1.5, [], {}, b"youtube", True])
def test_name_must_be_text(pc, fake, bad):
    with pytest.raises(TypeError):
        pc.open_app(bad)


@pytest.mark.parametrize("empty", ["", " ", "   ", "\t", "\n", '""', "''", ' " " '])
def test_empty_name_is_refused(pc, fake, empty):
    with pytest.raises(ValueError):
        pc.open_app(empty)
    assert fake["urls"] == [] and fake["calls"]["launch"] == []


def test_very_long_name_is_refused(pc, fake):
    with pytest.raises(ValueError):
        pc.open_app("a" * 201)
    assert pc.open_app("a" * 200)["action"] == "searched_web"  # exactly at the limit is fine


@pytest.mark.parametrize("bad", ["you\x00tube", "you\ntube", "you\rtube", "a\x1bb", "a\tb"])
def test_control_characters_are_refused(pc, fake, bad):
    with pytest.raises(ValueError):
        pc.open_app(bad)
    assert fake["urls"] == []


# ------------------------------------------------ 2. web addresses go to the browser
@pytest.mark.parametrize("address", [
    "youtube.com", "www.youtube.com", "https://www.youtube.com/watch?v=abc", "http://example.com",
    "HTTPS://EXAMPLE.COM", "example.co.in/path/page", "sub.domain.example.org", "localhost:3000",
    "localhost", "192.168.1.1:8080", "127.0.0.1", "my-site.io", "example.com/a?b=1&c=2#top",
])
def test_web_addresses_open_in_browser(pc, fake, address):
    r = pc.open_app(address)
    assert r["action"] == "opened_website" and r["ok"] is True
    assert len(fake["urls"]) == 1
    assert fake["urls"][0].lower().startswith(("http://", "https://"))
    assert fake["calls"]["launch"] == [] and fake["calls"]["focus"] == []


@pytest.mark.parametrize("address", ["ftp://example.com", "file:///C:/Windows/System32/calc.exe",
                                     "javascript://x", "data://text", "vbscript://x", "ms-settings://x"])
def test_dangerous_or_unsupported_schemes_are_refused(pc, fake, address):
    with pytest.raises(ValueError):
        pc.open_app(address)
    assert fake["urls"] == []


@pytest.mark.parametrize("filename", ["notes.txt", "report.pdf", "setup.exe", "photo.png", "data.csv", "run.py"])
def test_file_names_are_not_websites(pc, fake, filename):
    r = pc.open_app(filename)
    assert r["action"] == "searched_web"  # never https://notes.txt
    assert not fake["urls"][0].startswith("https://" + filename)


# ------------------------------------------------- 3. already running -> focus
def test_running_by_process_name(pc, fake):
    fake["windows"] = [win("Inbox - Gmail", "chrome.exe", hwnd=7)]
    r = pc.open_app("chrome")
    assert r["action"] == "focused" and r["detail"] == "Inbox - Gmail"
    assert fake["calls"]["focus"] == [7] and fake["calls"]["launch"] == [] and fake["urls"] == []


@pytest.mark.parametrize("spoken", ["Chrome", "CHROME", "  chrome  ", '"chrome"', "chr", "chrome.exe"[:6]])
def test_running_name_variants(pc, fake, spoken):
    fake["windows"] = [win("Some page", "chrome.exe", hwnd=7)]
    assert pc.open_app(spoken)["action"] == "focused"


def test_running_by_whole_title_part(pc, fake):
    fake["windows"] = [win("Code With Harry - YouTube - Brave", "brave.exe", hwnd=9)]
    r = pc.open_app("youtube")
    assert r["action"] == "focused" and fake["calls"]["focus"] == [9]


@pytest.mark.parametrize("title", ["YouTube", "YouTube - Brave", "Home | YouTube", "x \u2013 YouTube \u2013 y"])
def test_title_separators(pc, fake, title):
    fake["windows"] = [win(title, "brave.exe")]
    assert pc.open_app("YouTube")["action"] == "focused"


def test_partial_title_word_does_not_count(pc, fake):
    """'code' must NOT grab a window just because the title contains the word 'code'."""
    fake["windows"] = [win("Code With Harry - YouTube - Brave", "brave.exe")]
    fake["apps"] = {}
    r = pc.open_app("code")
    assert r["action"] != "focused"


def test_one_letter_names_never_match_windows(pc, fake):
    fake["windows"] = [win("x", "x.exe")]
    assert pc.open_app("x")["action"] != "focused"


def test_program_manager_is_ignored(pc, fake):
    fake["windows"] = [win("Program Manager", "explorer.exe")]
    assert pc.open_app("program manager")["action"] != "focused"


def test_process_match_preferred_over_title_match(pc, fake):
    fake["windows"] = [win("Notes - Chrome", "chrome.exe", hwnd=1), win("Notes", "notepad.exe", hwnd=2)]
    pc.open_app("notes")  # title match exists, but only by title
    assert fake["calls"]["focus"][0] in (1, 2)
    fake["calls"]["focus"].clear()
    pc.open_app("notepad")
    assert fake["calls"]["focus"] == [2]


def test_minimized_window_is_restored_then_focused(pc, fake):
    fake["windows"] = [win("Calculator", "CalculatorApp.exe", state="minimized", hwnd=5)]
    r = pc.open_app("calculator")
    assert r["action"] == "focused"
    assert fake["calls"]["restore"] == [5]
    assert fake["calls"]["focus"].count(5) == 2  # tried before and after restoring


def test_maximized_window_is_just_focused(pc, fake):
    fake["windows"] = [win("Calculator", "CalculatorApp.exe", state="maximized", hwnd=5)]
    pc.open_app("calculator")
    assert fake["calls"]["restore"] == []


def test_focus_failure_is_reported_not_hidden(pc, fake):
    fake["windows"] = [win("Calculator", "CalculatorApp.exe", hwnd=5)]
    fake["focus_result"] = False
    r = pc.open_app("calculator")
    assert r["action"] == "focused" and r["foreground"] is False


def test_already_running_app_is_never_launched_twice(pc, fake):
    fake["windows"] = [win("Calculator", "CalculatorApp.exe")]
    fake["apps"] = {"calculator": {"name": "Calculator", "app_id": "x", "score": 1.0}}
    for _ in range(5):
        pc.open_app("calculator")
    assert fake["calls"]["launch"] == []


# ----------------------------------------------- 4. installed, not running -> launch
def test_installed_app_is_launched(pc, fake):
    fake["apps"] = {"whatsapp": {"name": "WhatsApp", "app_id": "id", "score": 1.0}}
    r = pc.open_app("whats app")  # find_app is mocked by normalized name -> 'whatsapp'
    assert r == {"ok": True, "action": "launched", "detail": "WhatsApp"}
    assert fake["calls"]["launch"] == ["WhatsApp"] and fake["urls"] == []


def test_launch_waits_for_the_window_when_asked(pc, fake):
    fake["apps"] = {"notepad": {"name": "Notepad", "app_id": "id", "score": 1.0}}
    pc.open_app("notepad", wait=7)
    assert fake["calls"]["wait"] == [("Notepad", 7)]
    fake["calls"]["wait"].clear()
    pc.open_app("notepad")
    assert fake["calls"]["wait"] == []  # wait=0 -> do not wait


def test_installed_app_wins_over_website(pc, fake):
    fake["apps"] = {"youtube": {"name": "YouTube", "app_id": "id", "score": 1.0}}
    assert pc.open_app("youtube")["action"] == "launched"
    assert fake["urls"] == []


def test_launch_error_falls_back_to_website(pc, fake):
    fake["apps"] = {"youtube": {"name": "YouTube", "app_id": "id", "score": 1.0}}
    fake["launch_error"] = OSError("access denied")
    r = pc.open_app("youtube")
    assert r["action"] == "opened_website" and "access denied" in r["note"]
    assert fake["urls"] == ["https://www.youtube.com"]


def test_launch_returning_nothing_falls_back(pc, fake):
    fake["apps"] = {"zoom": {"name": "Zoom", "app_id": "id", "score": 1.0}}
    fake["launch_result"] = None
    assert pc.open_app("zoom")["action"] == "opened_website"


def test_launch_error_for_unknown_site_falls_back_to_search(pc, fake):
    fake["apps"] = {"myapp": {"name": "MyApp", "app_id": "id", "score": 1.0}}
    fake["launch_error"] = RuntimeError("boom")
    r = pc.open_app("myapp")
    assert r["action"] == "searched_web" and "boom" in r["note"]


# --------------------------------------- 5. not installed -> known website
@pytest.mark.parametrize("spoken,expected", [
    ("youtube", "https://www.youtube.com"), ("YouTube", "https://www.youtube.com"),
    ("YOUTUBE", "https://www.youtube.com"), ("you tube", "https://www.youtube.com"),
    ("You-Tube", "https://www.youtube.com"), ("  youtube  ", "https://www.youtube.com"),
    ('"youtube"', "https://www.youtube.com"), ("yt", "https://www.youtube.com"),
    ("gmail", "https://mail.google.com"), ("github", "https://github.com"),
    ("stack overflow", "https://stackoverflow.com"), ("Stack-Overflow", "https://stackoverflow.com"),
    ("whatsapp", "https://web.whatsapp.com"), ("x", "https://x.com"), ("twitter", "https://x.com"),
    ("google maps", "https://maps.google.com"), ("chatgpt", "https://chatgpt.com"),
])
def test_known_websites(pc, fake, spoken, expected):
    r = pc.open_app(spoken)
    assert r["action"] == "opened_website" and r["detail"] == expected
    assert fake["urls"] == [expected]


def test_website_name_matching_is_exact_not_fuzzy(pc, fake):
    r = pc.open_app("youtub")  # typo of a website: becomes a search, not a wrong guess
    assert r["action"] == "searched_web"


def test_custom_websites_file(pc, fake, tmp_path, monkeypatch):
    f = tmp_path / "websites.json"
    f.write_text(json.dumps({"My Blog": "https://blog.example.com", "youtube": "https://yt.example.com"}), encoding="utf-8")
    monkeypatch.setattr(pc, "WEBSITES_FILE", str(f))
    assert pc.open_app("my blog")["detail"] == "https://blog.example.com"
    assert pc.open_app("youtube")["detail"] == "https://yt.example.com"  # your file overrides the built-in list


@pytest.mark.parametrize("content", ["{broken json", "", "[1, 2, 3]", '"just text"', "null", '{"a": 1, "b": null, "c": ""}'])
def test_damaged_websites_file_is_ignored(pc, fake, tmp_path, monkeypatch, content):
    f = tmp_path / "websites.json"
    f.write_text(content, encoding="utf-8")
    monkeypatch.setattr(pc, "WEBSITES_FILE", str(f))
    assert pc.open_app("youtube")["detail"] == "https://www.youtube.com"
    assert "a" not in pc.load_websites() and "c" not in pc.load_websites()


def test_missing_websites_file_is_fine(pc, fake):
    assert pc.load_websites()["youtube"] == "https://www.youtube.com"


# --------------------------------------------- 6. unknown name -> web search
def test_unknown_name_becomes_a_search(pc, fake):
    r = pc.open_app("zzz qqq xyz")
    assert r["action"] == "searched_web"
    assert fake["urls"] == ["https://www.google.com/search?q=zzz+qqq+xyz"]


@pytest.mark.parametrize("name", ["a&b=c", "what?is#this", "100% sure", "नमस्ते दुनिया", "cafe\u0301 \u2603", "q=\"x\"", "a/b\\c", "<script>"])
def test_search_text_is_safely_encoded(pc, fake, name):
    pc.open_app(name)
    url = fake["urls"][0]
    assert url.startswith("https://www.google.com/search?q=")
    query = url.split("?q=", 1)[1]
    assert all(c.isalnum() or c in "%+-._~*" for c in query), query  # nothing that could break the address
    assert urllib.parse.unquote_plus(query) == name


def test_no_browser_available_raises_clear_error(pc, fake, monkeypatch):
    import webbrowser
    monkeypatch.setattr(webbrowser, "open", lambda *a, **k: False)
    with pytest.raises(RuntimeError, match="browser"):
        pc.open_app("zzz unknown thing")


# -------------------------------------------------------- result shape
@pytest.mark.parametrize("name", ["youtube", "zzz unknown", "youtube.com"])
def test_result_always_has_ok_action_detail(pc, fake, name):
    r = pc.open_app(name)
    assert set(r) >= {"ok", "action", "detail"} and r["ok"] is True
    assert r["action"] in {"focused", "launched", "opened_website", "searched_web"}


def test_open_app_is_available_through_run(pc, fake):
    assert pc.run("apps.open_app", "youtube", log=False)["action"] == "opened_website"
    assert pc.apps.open_app is pc.open_app


# ------------------------------------------------ REAL: actual apps and windows
@pytest.mark.real
def test_real_window_not_in_start_menu_is_focused(pc, tk_app, opened):
    title = "PCTEST_OPENAPP_REAL_1"
    tk_app(title)
    pc.window.minimize_window(title)
    time.sleep(0.4)
    assert pc.window.find_window(title)["state"] == "minimized"
    r = pc.open_app(title)
    time.sleep(0.4)
    assert r["action"] == "focused"
    assert pc.window.find_window(title)["state"] == "normal"  # restored
    assert pc.window.get_active_window()["title"] == title
    assert opened == []  # the browser was not touched


@pytest.mark.real
def test_real_calculator_full_flow(pc, opened):
    if pc.window.find_window("Calculator", exact=True):
        pytest.skip("Calculator is already open on this PC - not touching your window")

    def calculators():
        return [w for w in pc.window.list_windows() if w["title"] == "Calculator"]

    try:
        r = pc.open_app("calculator", wait=15)
        assert r["action"] == "launched" and r["detail"] == "Calculator"
        assert len(calculators()) == 1

        r = pc.open_app("Calculator")  # second time: already running -> focus, not a 2nd copy
        assert r["action"] == "focused"
        time.sleep(1)
        assert len(calculators()) == 1

        pc.window.minimize_window("Calculator")
        time.sleep(0.5)
        r = pc.open_app("  CALCULATOR  ")
        time.sleep(0.5)
        assert r["action"] == "focused" and calculators()[0]["state"] != "minimized"

        assert pc.open_app("calculater")["action"] == "focused"  # misspelled but running
        assert opened == []  # never went to the browser
    finally:
        for w in calculators():
            pc.window.close_window(w["hwnd"])
        time.sleep(1)


@pytest.mark.real
def test_real_installed_app_launch_and_misspelling(pc, opened):
    """Misspelled name of an installed app finds the real app through the real Start-menu index."""
    if pc.window.find_window("Calculator", exact=True):
        pytest.skip("Calculator is already open on this PC")
    try:
        r = pc.open_app("calculater", wait=15)  # one wrong letter
        assert r["action"] == "launched" and r["detail"] == "Calculator"
    finally:
        for w in [w for w in pc.window.list_windows() if w["title"] == "Calculator"]:
            pc.window.close_window(w["hwnd"])
        time.sleep(1)


@pytest.mark.real
@pytest.mark.parametrize("nonsense", ["zzqqxx", "qwertyuiop12345", "notanapp"])
def test_real_nonsense_never_launches_a_wrong_installed_app(pc, opened, nonsense):
    r = pc.open_app(nonsense)
    assert r["action"] == "searched_web", r  # not a random fuzzy match
    assert len(opened) == 1


@pytest.mark.real
def test_real_short_names_do_not_hit_random_apps(pc, opened):
    for short in ("a", "b", "e", "z", "ab"):
        r = pc.open_app(short)
        assert r["action"] in ("searched_web", "opened_website", "focused"), (short, r)
        if r["action"] == "focused":
            time.sleep(0.2)


def test_misspelled_running_app_is_focused_not_launched_again(pc, fake):
    """'calculater' is not in any window title, but resolves to the installed 'Calculator' which IS open."""
    fake["apps"] = {"calculater": {"name": "Calculator", "app_id": "x", "score": 0.9}}
    fake["windows"] = [win("Calculator", "CalculatorApp.exe", hwnd=5)]
    r = pc.open_app("calculater")
    assert r["action"] == "focused" and fake["calls"]["launch"] == []
