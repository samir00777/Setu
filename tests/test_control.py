"""Timing and control: wait, wait_until, retry, kill switch, action log, safe mode."""
import ctypes
import importlib.util
import json
import os
import sys
import threading
import time
import types

import pytest


def fresh(pc, name):
    """Load a brand-new copy of one control file (so its global state starts clean)."""
    path = os.path.join(pc.ROOT, "control", name + ".py")
    spec = importlib.util.spec_from_file_location("fresh_" + name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


# ------------------------------------------------------------------------- wait
def test_wait_pauses(pc):
    start = time.time()
    pc.control.wait(0.3)
    assert 0.28 <= time.time() - start < 1.0


def test_wait_zero_and_fraction(pc):
    pc.control.wait(0)
    pc.control.wait(0.01)


def test_wait_bad_values(pc):
    with pytest.raises(ValueError):
        pc.control.wait(-1)
    for bad in ("1", None, [1]):
        with pytest.raises(TypeError):
            pc.control.wait(bad)


# ------------------------------------------------------------------- wait_until
def test_wait_until_true_at_once(pc):
    assert pc.control.wait_until(lambda: True, timeout=1) is True


def test_wait_until_returns_the_value_of_the_condition(pc):
    assert pc.control.wait_until(lambda: "found it", timeout=1) == "found it"
    assert pc.control.wait_until(lambda: {"a": 1}, timeout=1) == {"a": 1}


def test_wait_until_becomes_true_later(pc):
    start = time.time()
    assert pc.control.wait_until(lambda: time.time() - start > 0.5, timeout=5, interval=0.05) is True
    assert 0.5 <= time.time() - start < 2


@pytest.mark.parametrize("falsy", [False, None, 0, "", [], {}, 0.0])
def test_wait_until_all_falsy_values_keep_waiting_then_none(pc, falsy):
    start = time.time()
    assert pc.control.wait_until(lambda: falsy, timeout=0.4, interval=0.05) is None
    assert 0.4 <= time.time() - start < 1.5


def test_wait_until_zero_timeout_checks_exactly_once_or_twice(pc):
    calls = []
    assert pc.control.wait_until(lambda: calls.append(1) or False, timeout=0, interval=0.01) is None
    assert 1 <= len(calls) <= 2
    assert pc.control.wait_until(lambda: True, timeout=0) is True


def test_wait_until_checks_every_interval(pc):
    calls = []
    pc.control.wait_until(lambda: calls.append(1) or False, timeout=0.5, interval=0.1)
    assert 4 <= len(calls) <= 8


def test_wait_until_error_inside_condition_is_not_hidden(pc):
    def broken():
        raise RuntimeError("condition exploded")

    with pytest.raises(RuntimeError, match="exploded"):
        pc.control.wait_until(broken, timeout=1)


def test_wait_until_bad_arguments(pc):
    for bad in (None, 5, "text", True):
        with pytest.raises(TypeError):
            pc.control.wait_until(bad)
    with pytest.raises(ValueError):
        pc.control.wait_until(lambda: True, timeout=-1)


# ------------------------------------------------------------------------ retry
def test_retry_success_first_time_calls_once(pc):
    calls = []
    assert pc.control.retry(lambda: calls.append(1) or "ok", times=5) == "ok" and len(calls) == 1


@pytest.mark.parametrize("fail_times", [1, 2, 4])
def test_retry_succeeds_after_failures(pc, fail_times):
    state = {"n": 0}

    def flaky():
        state["n"] += 1
        if state["n"] <= fail_times:
            raise ValueError("not yet")
        return state["n"]

    assert pc.control.retry(flaky, times=5, delay=0.01) == fail_times + 1


def test_retry_gives_up_and_raises_the_last_error(pc):
    state = {"n": 0}

    def always():
        state["n"] += 1
        raise KeyError("attempt %d" % state["n"])

    with pytest.raises(KeyError, match="attempt 3"):
        pc.control.retry(always, times=3, delay=0.01)
    assert state["n"] == 3


def test_retry_times_one_is_a_single_try(pc):
    state = {"n": 0}

    def once():
        state["n"] += 1
        raise RuntimeError("x")

    with pytest.raises(RuntimeError):
        pc.control.retry(once, times=1)
    assert state["n"] == 1


def test_retry_waits_between_tries_but_not_after_the_last(pc):
    mod = pc._module("control", "retry")
    slept = []
    real = mod.time.sleep
    mod.time.sleep = slept.append
    try:
        with pytest.raises(RuntimeError):
            pc.control.retry(lambda: (_ for _ in ()).throw(RuntimeError("x")), times=4, delay=0.7)
    finally:
        mod.time.sleep = real
    assert slept == [0.7, 0.7, 0.7]


@pytest.mark.parametrize("falsy", [False, None, 0, ""])
def test_retry_fail_on_falsy(pc, falsy):
    state = {"n": 0}

    def sometimes():
        state["n"] += 1
        return falsy if state["n"] < 3 else "good"

    assert pc.control.retry(sometimes, times=5, delay=0.01, fail_on_falsy=True) == "good"
    state["n"] = 0
    assert pc.control.retry(lambda: falsy, times=3, delay=0.01) == falsy  # without the flag a falsy result is accepted
    with pytest.raises(RuntimeError, match="returned"):
        pc.control.retry(lambda: falsy, times=2, delay=0.01, fail_on_falsy=True)


@pytest.mark.parametrize("bad", [0, -1, 2.5, "3", None, True])
def test_retry_bad_times(pc, bad):
    called = []
    with pytest.raises(ValueError):
        pc.control.retry(lambda: called.append(1), times=bad)
    assert called == []  # the action never ran (this used to raise a confusing "exceptions must derive from BaseException")


def test_retry_action_must_be_callable(pc):
    with pytest.raises(TypeError):
        pc.control.retry("not a function")


def test_retry_does_not_swallow_ctrl_c(pc):
    state = {"n": 0}

    def interrupted():
        state["n"] += 1
        raise KeyboardInterrupt

    with pytest.raises(KeyboardInterrupt):
        pc.control.retry(interrupted, times=5, delay=0.01)
    assert state["n"] == 1


# ------------------------------------------------------------------- action_log
@pytest.fixture
def log(pc, tmp_path):
    mod = fresh(pc, "action_log")
    mod.LOG_FILE = str(tmp_path / "logs" / "actions.log")
    return mod


def test_log_action_writes_json_lines(log):
    log.log_action("click", {"x": 1, "y": 2}, "ok")
    log.log_action("type", {"text": "hi"}, None)
    entries = log.read_log()
    assert [e["action"] for e in entries] == ["click", "type"]
    assert entries[0]["details"] == {"x": 1, "y": 2} and entries[0]["result"] == "ok" and entries[1]["result"] is None
    assert set(entries[0]) == {"time", "action", "details", "result"}
    assert len(entries[0]["time"]) == 19


def test_log_creates_the_folder_and_appends(log):
    assert not os.path.exists(os.path.dirname(log.LOG_FILE))
    log.log_action("a")
    log.log_action("b")
    assert len(open(log.LOG_FILE, encoding="utf-8").read().splitlines()) == 2


def test_log_unicode_and_odd_values(log):
    log.log_action("\u0928\u092e\u0938\u094d\u0924\u0947", {"emoji": "\U0001F600", "path": "C:\\x\\y"}, "line1\nline2")
    e = log.read_log()[0]
    assert e["action"] == "\u0928\u092e\u0938\u094d\u0924\u0947" and e["details"]["emoji"] == "\U0001F600" and e["result"] == "line1\nline2"
    assert len(open(log.LOG_FILE, encoding="utf-8").read().splitlines()) == 1  # a newline in a value does not split the entry


def test_log_values_that_are_not_json(log):
    class Thing:
        def __repr__(self):
            return "<Thing>"

    log.log_action("x", {"obj": Thing(), "set": {1, 2}, "bytes": b"ab", "path": os.path}, Thing())
    assert log.read_log()[0]["details"]["obj"] == "<Thing>"


def test_read_log_last_n_and_edge_values(log):
    for i in range(10):
        log.log_action("a%d" % i)
    assert [e["action"] for e in log.read_log(3)] == ["a7", "a8", "a9"]
    assert len(log.read_log(100)) == 10
    assert log.read_log(0) == []
    assert log.read_log(-4) == []


def test_read_log_without_a_file(log):
    assert log.read_log() == []


def test_read_log_skips_damaged_lines(log):
    log.log_action("good1")
    with open(log.LOG_FILE, "a", encoding="utf-8") as f:
        f.write("this is not json\n{broken\n\n")
    log.log_action("good2")
    assert [e["action"] for e in log.read_log()] == ["good1", "good2"]


def test_logged_decorator_success_and_metadata(log):
    @log.logged
    def add(a, b=0):
        """adds"""
        return a + b

    assert add(2, b=3) == 5 and add.__name__ == "add" and add.__doc__ == "adds"
    e = log.read_log()[0]
    assert e["action"] == "add" and e["result"] == 5 and e["details"] == {"args": [2], "kwargs": {"b": 3}}


def test_logged_decorator_logs_and_reraises_errors(log):
    @log.logged
    def boom():
        raise ValueError("bad thing")

    with pytest.raises(ValueError, match="bad thing"):
        boom()
    assert log.read_log()[0]["result"] == "ERROR: bad thing"


def test_log_is_safe_with_many_threads(log):
    def writer(n):
        for i in range(40):
            log.log_action("t%d" % n, {"i": i}, "x" * 200)

    threads = [threading.Thread(target=writer, args=(n,)) for n in range(5)]
    [t.start() for t in threads]
    [t.join() for t in threads]
    entries = log.read_log(1000)
    assert len(entries) == 200 and all(e["result"] == "x" * 200 for e in entries)  # no line was cut or mixed


# -------------------------------------------------------------------- safe_mode
@pytest.fixture
def safe(pc):
    mod = fresh(pc, "safe_mode")
    yield mod
    mod.set_safe_mode("normal")


def tty(monkeypatch, answers):
    """Pretend a person is at the console and answers with the given texts."""
    monkeypatch.setattr(sys, "stdin", types.SimpleNamespace(isatty=lambda: True))
    given = iter(answers)

    def fake_input(prompt=""):
        value = next(given)
        if isinstance(value, BaseException):
            raise value
        return value

    monkeypatch.setattr("builtins.input", fake_input)


@pytest.mark.parametrize("action,level", [
    ("delete_file", "dangerous"), ("shutdown_pc", "dangerous"), ("restart_pc", "dangerous"), ("kill", "dangerous"),
    ("close_window", "dangerous"), ("send_message", "medium"), ("type_text", "medium"), ("write_file", "medium"),
    ("click", "safe"), ("open_app", "safe"), ("anything_else", "safe"), ("", "safe"),
])
def test_levels(safe, action, level):
    assert safe.level_of(action) == level


def test_safe_actions_never_ask(safe, monkeypatch):
    tty(monkeypatch, [])  # an answer would raise StopIteration
    assert safe.confirm_action("click") is True


@pytest.mark.parametrize("answer,allowed", [("yes", True), ("y", True), ("YES", True), ("Y", True), (" yes ", True),
                                             ("no", False), ("n", False), ("", False), ("maybe", False), ("yess", False), ("ok", False)])
def test_dangerous_asks_and_needs_a_clear_yes(safe, monkeypatch, answer, allowed):
    tty(monkeypatch, [answer])
    assert safe.confirm_action("delete_file", "Delete it?") is allowed


def test_dangerous_without_anyone_to_answer_is_refused(safe, monkeypatch):
    monkeypatch.setattr(sys, "stdin", None)
    assert safe.confirm_action("delete_file") is False
    monkeypatch.setattr(sys, "stdin", types.SimpleNamespace(isatty=lambda: False))
    assert safe.confirm_action("shutdown_pc") is False


@pytest.mark.parametrize("problem", [EOFError(), KeyboardInterrupt()])
def test_input_problems_mean_no(safe, monkeypatch, problem):
    tty(monkeypatch, [problem])
    assert safe.confirm_action("delete_file") is False


def test_modes(safe, monkeypatch):
    tty(monkeypatch, ["no"] * 10)
    assert safe.confirm_action("type_text") is True            # normal: medium is allowed
    safe.set_safe_mode("strict")
    assert safe.confirm_action("type_text") is False           # strict: medium asks (and we said no)
    assert safe.confirm_action("click") is True                # safe never asks
    safe.set_safe_mode("off")
    assert safe.confirm_action("delete_file") is True          # off: nothing asks
    safe.set_safe_mode("normal")
    assert safe.confirm_action("delete_file") is False


@pytest.mark.parametrize("bad", ["", "STRICT", "loose", None, 1])
def test_invalid_mode(safe, bad):
    with pytest.raises(ValueError):
        safe.set_safe_mode(bad)
    assert safe.confirm_action("click") is True  # the old mode is still in place


# ------------------------------------------------------------------ kill switch
class FakeUser32:
    """Records RegisterHotKey and plays back a hotkey press."""

    def __init__(self, register_result=True):
        self.registered = []
        self.register_result = register_result
        self._real = ctypes.windll.user32

    def RegisterHotKey(self, hwnd, ident, modifiers, vk):
        self.registered.append((modifiers, vk))
        return self.register_result

    def __getattr__(self, name):
        return getattr(self._real, name)


@pytest.mark.parametrize("bad", ["", "esc", "ctrl+", "+esc", "ctrl++esc", "ctrl+alt", "hyper+esc", "ctrl+notakey", None, 5])
def test_invalid_hotkeys(pc, bad):
    mod = fresh(pc, "kill_switch")
    mod.user32 = FakeUser32()
    with pytest.raises(ValueError):
        mod.start_kill_switch(bad)
    assert mod.user32.registered == []  # nothing was registered


@pytest.mark.parametrize("hotkey,modifiers,vk", [
    ("ctrl+alt+esc", 0x0002 | 0x0001, 0x1B), ("ctrl+shift+f12", 0x0002 | 0x0004, 0x7B),
    ("CTRL + ALT + ESC", 0x0003, 0x1B), ("win+x", 0x0008, ord("X")), ("alt+q", 0x0001, ord("Q")),
])
def test_hotkey_is_parsed_into_the_right_codes(pc, hotkey, modifiers, vk):
    mod = fresh(pc, "kill_switch")
    fake = mod.user32 = FakeUser32(register_result=True)
    stopper = threading.Event()
    real_get = fake.GetMessageW
    fake.GetMessageW = lambda *a: 0  # end the listener thread at once
    mod.start_kill_switch(hotkey, on_stop=stopper.set)
    assert fake.registered == [(modifiers | 0x4000, vk)]


def test_hotkey_already_taken_by_another_program(pc):
    mod = fresh(pc, "kill_switch")
    mod.user32 = FakeUser32(register_result=False)
    with pytest.raises(RuntimeError, match="could not register"):
        mod.start_kill_switch("ctrl+alt+f11")
    assert not mod.is_stopped()


def test_kill_switch_really_fires_and_releases_keys(pc):
    mod = pc._module("control", "kill_switch")
    fired = threading.Event()
    mod.start_kill_switch("ctrl+alt+f11", on_stop=fired.set)
    mod.start_kill_switch("ctrl+alt+f11", on_stop=fired.set)  # a second start is harmless
    assert not mod.is_stopped()
    user32 = ctypes.windll.user32
    for vk in (0x11, 0x12, 0x7A):
        user32.keybd_event(vk, 0, 0, 0)
    for vk in (0x7A, 0x12, 0x11):
        user32.keybd_event(vk, 0, 2, 0)
    assert fired.wait(5), "the hotkey did not trigger the stop"
    assert mod.is_stopped()
    from conftest import key_is_down
    assert not key_is_down(0x11) and not key_is_down(0x12)


def test_release_everything_lets_go_of_held_keys_and_buttons(pc):
    from conftest import key_is_down
    mod = pc._module("control", "kill_switch")
    user32 = ctypes.windll.user32
    user32.keybd_event(0x10, 0, 0, 0)
    user32.keybd_event(0x11, 0, 0, 0)
    user32.mouse_event(0x0002, 0, 0, 0, 0)
    assert key_is_down(0x10) and key_is_down(0x11) and key_is_down(0x01)
    mod.release_everything()
    time.sleep(0.1)
    assert not key_is_down(0x10) and not key_is_down(0x11) and not key_is_down(0x01)
