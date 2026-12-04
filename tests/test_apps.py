"""Apps: scan, find (fuzzy), launch, is_running, kill, open file/folder/url."""
import os
import subprocess
import sys
import time
import types

import pytest


# ---------------------------------------------------------------------- helpers
def fake_run(stdout=b"", code=0):
    return lambda *a, **k: types.SimpleNamespace(stdout=stdout, stderr=b"", returncode=code)


def make_apps(*names):
    return [{"name": n, "app_id": "id-%d" % i} for i, n in enumerate(names)]


@pytest.fixture(scope="module")
def real_index(pc):
    return pc.apps.scan_apps()


# --------------------------------------------------------------------- scan_apps
def test_scan_apps_real_index(real_index):
    assert len(real_index) >= 20
    assert all(set(a) == {"name", "app_id"} and a["name"] and a["app_id"] for a in real_index)
    names = [a["name"].lower() for a in real_index]
    assert names == sorted(names)  # sorted by name, case-insensitive
    assert len({a["app_id"] for a in real_index}) == len(real_index)  # no duplicates
    assert any(a["name"] == "Calculator" for a in real_index)


def test_scan_apps_parses_output(pc, monkeypatch):
    out = "Zeta\tid-z\r\nalpha\tid-a\r\n\u0928\u092e\u0938\u094d\u0924\u0947\tid-u\r\n".encode("utf-8")
    monkeypatch.setattr(subprocess, "run", fake_run(out))
    result = pc.apps.scan_apps()
    assert [a["name"] for a in result] == ["alpha", "Zeta", "\u0928\u092e\u0938\u094d\u0924\u0947"]


@pytest.mark.parametrize("output,expected", [
    (b"", []), (b"\r\n\r\n", []), (b"no tab here\r\n", []), (b"Name\t\r\n", [{"name": "Name", "app_id": ""}]),
    (b"A\tid\r\nB\tid\r\n", [{"name": "A", "app_id": "id"}]),            # same id twice: first one wins
    (b"  Spaced  \t  id-1  \r\n", [{"name": "Spaced", "app_id": "id-1"}]),
    (b"\xff\xfe broken bytes\t id\r\n", None),                            # invalid UTF-8 must not crash
])
def test_scan_apps_odd_output(pc, monkeypatch, output, expected):
    monkeypatch.setattr(subprocess, "run", fake_run(output))
    result = pc.apps.scan_apps()
    if expected is not None:
        assert result == expected
    else:
        assert isinstance(result, list)


@pytest.mark.parametrize("error", [FileNotFoundError("no powershell"), subprocess.TimeoutExpired("powershell", 60), OSError("boom")])
def test_scan_apps_failure_is_a_clear_runtime_error(pc, monkeypatch, error):
    def boom(*a, **k):
        raise error

    monkeypatch.setattr(subprocess, "run", boom)
    with pytest.raises(RuntimeError, match="installed apps"):
        pc.apps.scan_apps()


# ---------------------------------------------------------------------- find_app
def test_find_app_exact_and_case_and_spacing(pc, real_index):
    sample = [a for a in real_index if len(a["name"]) >= 6 and a["name"].isascii()][:6]
    assert sample
    for app in sample:
        for spoken in (app["name"], app["name"].lower(), app["name"].upper(), "  %s  " % app["name"], app["name"].replace(" ", "")):
            found = pc.apps.find_app(spoken, apps=real_index)
            assert found and found["name"] == app["name"], (spoken, found)
            assert found["score"] >= 0.8


def test_find_app_result_shape_and_input_not_changed(pc):
    index = make_apps("Calculator", "Notepad")
    found = pc.apps.find_app("notepad", apps=index)
    assert set(found) == {"name", "app_id", "score"} and found["score"] == 1.0
    assert index == make_apps("Calculator", "Notepad")  # the list we passed in is untouched


@pytest.mark.parametrize("spoken,expected", [
    ("calculater", "Calculator"), ("calcualtor", "Calculator"), ("notepd", "Notepad"), ("note pad", "Notepad"),
    ("google chrom", "Google Chrome"), ("chrome", "Google Chrome"),
    ("visual studio", "Visual Studio Code"), ("whats app", "WhatsApp"), ("what sapp", "WhatsApp"),
])
def test_find_app_forgives_typos_and_partial_names(pc, spoken, expected):
    index = make_apps("Calculator", "Notepad", "Google Chrome", "Visual Studio Code", "WhatsApp", "Paint", "Microsoft Edge")
    found = pc.apps.find_app(spoken, apps=index)
    assert found and found["name"] == expected, (spoken, found)


@pytest.mark.parametrize("spoken", ["zzzzqq", "qwertyuiop", "xyzabc", "banana", "potato salad", "1234567"])
def test_find_app_does_not_guess_wildly(pc, spoken):
    index = make_apps("Calculator", "Notepad", "Google Chrome", "Visual Studio Code", "WhatsApp", "Paint", "Microsoft Edge")
    assert pc.apps.find_app(spoken, apps=index) is None


@pytest.mark.parametrize("short", ["a", "b", "x", "ab", "no", "c", "e", "1"])
def test_find_app_very_short_names_never_match_by_substring(pc, short):
    """'a' used to match every app containing the letter a."""
    index = make_apps("Calculator", "Notepad", "Paint", "Camera", "Edge")
    assert pc.apps.find_app(short, apps=index) is None


def test_find_app_short_app_name_needs_a_full_match(pc):
    index = make_apps("X", "R", "Paint")
    assert pc.apps.find_app("x", apps=index)["name"] == "X"          # exact is fine
    assert pc.apps.find_app("xylophone", apps=index) is None         # but 'X' is not a prefix of other words
    assert pc.apps.find_app("recorder", apps=index) is None


def test_find_app_ranking_exact_beats_prefix_beats_contains(pc):
    index = make_apps("Word Processor Pro", "My Word", "Word", "Microsoft Word 2024")
    assert pc.apps.find_app("word", apps=index)["name"] == "Word"
    index.pop(2)
    assert pc.apps.find_app("word", apps=index)["name"] in ("Word Processor Pro",)  # prefix beats contains
    assert pc.apps.find_app("word", apps=index)["score"] == 0.9


def test_find_app_cutoff(pc):
    index = make_apps("Calculator")
    assert pc.apps.find_app("calculater", apps=index, cutoff=0.99) is None
    assert pc.apps.find_app("calculater", apps=index, cutoff=0.5)["name"] == "Calculator"
    assert pc.apps.find_app("calculator", apps=index, cutoff=1.0)["name"] == "Calculator"


@pytest.mark.parametrize("empty", ["", " ", "   ", "\t\n", "!!!", "---", "...", "@#$%", "\u2603"])
def test_find_app_nothing_to_search_for(pc, empty):
    assert pc.apps.find_app(empty, apps=make_apps("Calculator", "\u2603 Snowman")[:1]) is None


@pytest.mark.parametrize("bad", [None, 5, 1.5, [], b"x", True])
def test_find_app_wrong_type(pc, bad):
    with pytest.raises(TypeError):
        pc.apps.find_app(bad, apps=make_apps("Calculator"))


def test_find_app_with_empty_index_and_odd_names(pc):
    assert pc.apps.find_app("calculator", apps=[]) is None
    index = make_apps("\u0928\u092e\u0938\u094d\u0924\u0947 App", "\U0001F600 Emoji", "  Spaced  Name  ")
    assert pc.apps.find_app("\u0928\u092e\u0938\u094d\u0924\u0947 App", apps=index)["name"].startswith("\u0928")
    assert pc.apps.find_app("spaced name", apps=index)["name"] == "  Spaced  Name  "


def test_find_app_huge_input(pc):
    assert pc.apps.find_app("a" * 20000, apps=make_apps("Calculator", "Notepad")) is None


def test_find_app_uses_the_real_index_when_none_given(pc):
    assert pc.apps.find_app("calculator")["name"] == "Calculator"


# ------------------------------------------------------------------------ launch
def test_launch_starts_the_found_app_with_the_right_command(pc, monkeypatch):
    calls = []
    monkeypatch.setattr(subprocess, "Popen", lambda args, *a, **k: calls.append(args))
    monkeypatch.setattr(subprocess, "run", fake_run(b"Calculator\tMicrosoft.WindowsCalculator!App\r\n"))
    result = pc.apps.launch("calculater")
    assert result["name"] == "Calculator"
    assert calls == [["explorer.exe", "shell:AppsFolder\\Microsoft.WindowsCalculator!App"]]


def test_launch_unknown_app_starts_nothing(pc, monkeypatch):
    calls = []
    monkeypatch.setattr(subprocess, "Popen", lambda *a, **k: calls.append(a))
    monkeypatch.setattr(subprocess, "run", fake_run(b"Calculator\tid\r\n"))
    assert pc.apps.launch("zzzzqq") is None and calls == []


def test_launch_a_program_path(pc, monkeypatch, tmp_path):
    started = []
    monkeypatch.setattr(os, "startfile", lambda p: started.append(p), raising=False)
    exe = tmp_path / "tool.exe"
    exe.write_text("x")
    result = pc.apps.launch(str(exe))
    assert started == [str(exe)] and result["name"] == str(exe)


@pytest.mark.parametrize("bad", [None, 5, []])
def test_launch_wrong_type(pc, bad):
    with pytest.raises(TypeError):
        pc.apps.launch(bad)


def test_launch_empty_name_is_not_found(pc, monkeypatch):
    monkeypatch.setattr(subprocess, "run", fake_run(b"Calculator\tid\r\n"))
    assert pc.apps.launch("") is None and pc.apps.launch("   ") is None


def test_launch_when_the_system_cannot_start_it(pc, monkeypatch):
    def broken(*a, **k):
        raise OSError("explorer is not available")

    monkeypatch.setattr(subprocess, "Popen", broken)
    monkeypatch.setattr(subprocess, "run", fake_run(b"Calculator\tid\r\n"))
    with pytest.raises(OSError):
        pc.apps.launch("calculator")


# -------------------------------------------------------------------- is_running
def test_is_running_real_processes(pc):
    assert pc.apps.is_running("explorer") is True
    assert pc.apps.is_running("EXPLORER") is True
    assert pc.apps.is_running("explorer.exe") is True
    assert pc.apps.is_running("zzzzqqqq") is False


def test_running_processes_shape(pc):
    procs = pc.apps.running_processes("explorer")
    assert procs and all(set(p) == {"pid", "name"} and p["pid"] > 0 for p in procs)
    assert pc.apps.running_processes("zzzzqqqq") == []


@pytest.mark.parametrize("empty", ["", " ", "   ", "!!!", "\t"])
def test_is_running_nothing_to_look_for_is_false(pc, empty):
    """An empty name used to match every window title and answer True."""
    assert pc.apps.is_running(empty) is False


@pytest.mark.parametrize("bad", [None, 5, [], b"x"])
def test_is_running_wrong_type(pc, bad):
    with pytest.raises(TypeError):
        pc.apps.is_running(bad)
    with pytest.raises(TypeError):
        pc.apps.running_processes(bad)


def test_is_running_finds_by_window_title_too(pc, tk_app):
    title = "Banana Split Test %d" % (time.time() * 1000 % 100000)
    tk_app(title)
    assert pc.apps.is_running(title) is True
    assert pc.apps.is_running("banana split test") is True


def test_is_running_sees_a_process_start_and_stop(pc):
    proc = subprocess.Popen(["ping", "-n", "30", "127.0.0.1"], stdout=subprocess.DEVNULL)
    try:
        time.sleep(0.5)
        assert pc.apps.is_running("ping") is True
    finally:
        proc.kill()
        proc.wait()
    time.sleep(0.3)
    assert not pc.apps.running_processes("ping")


# --------------------------------------------------------------------------- kill
@pytest.fixture
def ping_process():
    procs = []

    def start(count=1):
        for _ in range(count):
            procs.append(subprocess.Popen(["ping", "-n", "60", "127.0.0.1"], stdout=subprocess.DEVNULL))
        time.sleep(0.5)
        return procs

    yield start
    for p in procs:
        if p.poll() is None:
            p.kill()


@pytest.mark.parametrize("spelling", ["ping", "PING", "Ping.exe", "ping.EXE", "  ping  "])
def test_kill_by_name_variants(pc, ping_process, spelling):
    if pc.apps.running_processes("ping"):
        pytest.skip("another ping is already running on this PC")
    procs = ping_process(1)
    assert pc.apps.kill(spelling) == 1
    assert procs[0].wait(timeout=5) is not None


def test_kill_several_copies_at_once(pc, ping_process):
    if pc.apps.running_processes("ping"):
        pytest.skip("another ping is already running on this PC")
    procs = ping_process(3)
    assert pc.apps.kill("ping") == 3
    assert all(p.wait(timeout=5) is not None for p in procs)


def test_kill_nothing_running_returns_zero(pc):
    assert pc.apps.kill("zzzzqqqq") == 0


def test_kill_needs_the_exact_name_not_a_part(pc, ping_process):
    if pc.apps.running_processes("ping"):
        pytest.skip("another ping is already running on this PC")
    procs = ping_process(1)
    assert pc.apps.kill("pin") == 0 and pc.apps.kill("ping2") == 0
    assert procs[0].poll() is None  # still alive


@pytest.mark.parametrize("empty", ["", " ", "   ", "\t", None, 5, []])
def test_kill_empty_or_wrong_type(pc, empty):
    with pytest.raises(ValueError):
        pc.apps.kill(empty)


@pytest.mark.parametrize("name", ["explorer", "EXPLORER.EXE", "System", "svchost", "csrss", "winlogon.exe", "lsass", "dwm", "services", "wininit", "smss"])
def test_kill_protected_windows_processes_are_refused(pc, name):
    with pytest.raises(PermissionError):
        pc.apps.kill(name)
    assert pc.apps.is_running("explorer")  # and the desktop is still there


def test_kill_never_kills_its_own_process(pc, monkeypatch):
    import psutil
    mine = types.SimpleNamespace(pid=os.getpid(), info={"name": "python.exe"}, terminated=False, killed=False)
    mine.terminate = lambda: setattr(mine, "terminated", True)
    mine.kill = lambda: setattr(mine, "killed", True)
    monkeypatch.setattr(psutil, "process_iter", lambda attrs=None: [mine])
    monkeypatch.setattr(psutil, "wait_procs", lambda procs, timeout=None: (list(procs), []))
    assert pc.apps.kill("python") == 0
    assert not mine.terminated and not mine.killed


def test_kill_reports_only_what_was_really_ended(pc, monkeypatch):
    import psutil

    class Stubborn:
        pid = 999999
        info = {"name": "stubborn.exe"}

        def terminate(self):
            raise psutil.AccessDenied(pid=self.pid)

        def kill(self):
            raise psutil.AccessDenied(pid=self.pid)

    s = Stubborn()
    monkeypatch.setattr(psutil, "process_iter", lambda attrs=None: [s])
    monkeypatch.setattr(psutil, "wait_procs", lambda procs, timeout=None: ([], list(procs)))
    assert pc.apps.kill("stubborn") == 0  # access denied: nothing ended, and no crash


# ------------------------------------------------------- open_file / folder / url
@pytest.fixture
def startfile(monkeypatch):
    opened = []
    monkeypatch.setattr(os, "startfile", lambda p: opened.append(p), raising=False)
    return opened


@pytest.mark.parametrize("name", ["plain.pdf", "with space.txt", "unicode_\u0928\u092e\u0938\u094d\u0924\u0947.txt", "UPPER.DOCX", "no_ext"])
def test_open_file(pc, tmp_path, startfile, name):
    f = tmp_path / name
    f.write_text("x")
    assert pc.apps.open_file(str(f)) == str(f)
    assert startfile == [str(f)]


def test_open_file_relative_path(pc, tmp_path, startfile, monkeypatch):
    monkeypatch.chdir(tmp_path)
    (tmp_path / "rel.txt").write_text("x")
    assert pc.apps.open_file("rel.txt") == str(tmp_path / "rel.txt")


@pytest.mark.parametrize("what", ["missing", "folder", "empty"])
def test_open_file_errors(pc, tmp_path, startfile, what):
    target = {"missing": str(tmp_path / "nope.txt"), "folder": str(tmp_path), "empty": ""}[what]
    with pytest.raises(FileNotFoundError):
        pc.apps.open_file(target)
    assert startfile == []  # nothing was opened


@pytest.mark.parametrize("bad", [None, 5, []])
def test_open_file_wrong_type(pc, startfile, bad):
    with pytest.raises(TypeError):
        pc.apps.open_file(bad)


def test_open_folder(pc, tmp_path, startfile):
    assert pc.apps.open_folder(str(tmp_path)) == str(tmp_path) and startfile == [str(tmp_path)]


def test_open_folder_expands_home(pc, startfile):
    assert pc.apps.open_folder("~") == os.path.expanduser("~")


@pytest.mark.parametrize("what", ["missing", "file"])
def test_open_folder_errors(pc, tmp_path, startfile, what):
    f = tmp_path / "f.txt"
    f.write_text("x")
    with pytest.raises(FileNotFoundError):
        pc.apps.open_folder(str(tmp_path / "nope") if what == "missing" else str(f))
    assert startfile == []


@pytest.mark.parametrize("given,expected", [
    ("youtube.com", "https://youtube.com"), ("  youtube.com  ", "https://youtube.com"),
    ("http://example.com", "http://example.com"), ("HTTPS://Example.com/Path?q=1&b=2#top", "HTTPS://Example.com/Path?q=1&b=2#top"),
    ("localhost:3000", "https://localhost:3000"), ("www.site.co.in/a b", "https://www.site.co.in/a b"),
    ("\u0928\u092e\u0938\u094d\u0924\u0947.com", "https://\u0928\u092e\u0938\u094d\u0924\u0947.com"),
])
def test_open_url(pc, opened, given, expected):
    assert pc.apps.open_url(given) == expected and opened == [expected]


@pytest.mark.parametrize("bad", ["", "  ", "\n", None, 5, []])
def test_open_url_empty_or_wrong_type(pc, opened, bad):
    with pytest.raises(ValueError):
        pc.apps.open_url(bad)
    assert opened == []


@pytest.mark.parametrize("bad", ["file:///C:/Windows/System32/calc.exe", "ftp://x.com", "javascript://x", "ms-settings://display", "data://x"])
def test_open_url_only_allows_web_addresses(pc, opened, bad):
    with pytest.raises(ValueError):
        pc.apps.open_url(bad)
    assert opened == []


def test_open_url_when_no_browser_opens(pc, monkeypatch):
    import webbrowser
    monkeypatch.setattr(webbrowser, "open", lambda *a, **k: False)
    with pytest.raises(RuntimeError, match="browser"):
        pc.apps.open_url("example.com")


def test_abbreviations_are_not_guessed(pc):
    """Known limit: 'vs code' is an abbreviation of 'Visual Studio Code'. Fuzzy matching must not
    guess it - a future alias table (data/aliases.json) is the right place for such names."""
    assert pc.apps.find_app("vs code", apps=make_apps("Visual Studio Code", "Paint")) is None
