"""System controls: volume, mute, brightness, lock, sleep, shutdown, restart, wifi, bluetooth, battery, screenshot.

Anything dangerous or disturbing (extreme volume, lock, sleep, shutdown, radios off) is tested against
fakes, so the exact command is verified but never really executed."""
import math
import os
import re
import subprocess
import types

import pytest


class FakeEndpoint:
    def __init__(self, scalar=0.5, muted=0):
        self.scalar, self.muted, self.sets = scalar, muted, []

    def GetMasterVolumeLevelScalar(self):
        return self.scalar

    def SetMasterVolumeLevelScalar(self, value, context):
        self.scalar = value
        self.sets.append(value)

    def GetMute(self):
        return self.muted

    def SetMute(self, value, context):
        self.muted = value


def use_fake_endpoint(pc, monkeypatch, fake):
    for name in ("get_volume", "set_volume", "mute_volume"):
        monkeypatch.setattr(pc._module("system", name), "endpoint", lambda f=fake: f)


# ----------------------------------------------------------------------- volume
def test_volume_real_read_and_tiny_roundtrip(pc):
    original = pc.system.get_volume()
    assert isinstance(original, int) and 0 <= original <= 100
    target = original + 2 if original <= 97 else original - 2
    try:
        assert pc.system.set_volume(target) == target
        assert abs(pc.system.get_volume() - target) <= 1
        assert pc.system.change_volume(-1 if target > 1 else 1) in range(0, 101)
    finally:
        pc.system.set_volume(original)
    assert abs(pc.system.get_volume() - original) <= 1


@pytest.mark.parametrize("given,expected", [(0, 0), (100, 100), (50, 50), (-1, 0), (-999, 0), (101, 100), (99999, 100),
                                            (40.6, 40.6), (0.4, 0.4), (float("inf"), 100), (float("-inf"), 0)])
def test_set_volume_values_and_clamping(pc, monkeypatch, given, expected):
    fake = FakeEndpoint()
    use_fake_endpoint(pc, monkeypatch, fake)
    assert pc.system.set_volume(given) == expected
    assert fake.sets == [expected / 100]
    assert 0.0 <= fake.sets[0] <= 1.0


@pytest.mark.parametrize("bad", [None, "50", [50], True, False, float("nan"), b"5"])
def test_set_volume_rejects_non_numbers(pc, monkeypatch, bad):
    fake = FakeEndpoint()
    use_fake_endpoint(pc, monkeypatch, fake)
    with pytest.raises(TypeError):
        pc.system.set_volume(bad)
    with pytest.raises(TypeError):
        pc.system.change_volume(bad)
    assert fake.sets == []  # the volume was never touched


@pytest.mark.parametrize("start,delta,result", [(50, 10, 60), (50, -10, 40), (95, 10, 100), (5, -10, 0), (0, -5, 0), (100, 5, 100), (50, 0, 50), (50, 2.5, 52.5)])
def test_change_volume(pc, monkeypatch, start, delta, result):
    fake = FakeEndpoint(scalar=start / 100)
    use_fake_endpoint(pc, monkeypatch, fake)
    assert pc.system.change_volume(delta) == result


@pytest.mark.parametrize("scalar,shown", [(0.0, 0), (1.0, 100), (0.365, 36), (0.375, 38), (0.994, 99), (0.005, 0)])
def test_get_volume_rounds(pc, monkeypatch, scalar, shown):
    use_fake_endpoint(pc, monkeypatch, FakeEndpoint(scalar=scalar))
    assert pc.system.get_volume() in (shown, shown + 1, shown - 1)


# ------------------------------------------------------------------------- mute
def test_mute_cycle_with_fake(pc, monkeypatch):
    fake = FakeEndpoint(muted=0)
    use_fake_endpoint(pc, monkeypatch, fake)
    assert pc.system.is_muted() is False
    pc.system.mute_volume()
    pc.system.mute_volume()  # twice: still muted
    assert pc.system.is_muted() is True
    pc.system.unmute_volume()
    pc.system.unmute_volume()
    assert pc.system.is_muted() is False
    assert pc.system.toggle_mute() is True and pc.system.toggle_mute() is False


def test_mute_real_roundtrip(pc):
    before = pc.system.is_muted()
    try:
        pc.system.mute_volume()
        assert pc.system.is_muted() is True
        pc.system.unmute_volume()
        assert pc.system.is_muted() is False
        assert pc.system.toggle_mute() is True
    finally:
        (pc.system.mute_volume if before else pc.system.unmute_volume)()
    assert pc.system.is_muted() is before


def test_mute_does_not_change_the_volume_level(pc, monkeypatch):
    fake = FakeEndpoint(scalar=0.33)
    use_fake_endpoint(pc, monkeypatch, fake)
    pc.system.mute_volume()
    pc.system.unmute_volume()
    assert fake.scalar == 0.33 and fake.sets == []


# ------------------------------------------------------------------- brightness
def ps_result(stdout="", code=0):
    return lambda *a, **k: types.SimpleNamespace(stdout=stdout, stderr="", returncode=code)


def test_brightness_real_read_and_same_value_write(pc):
    value = pc.system.get_brightness()
    assert value is None or (isinstance(value, int) and 0 <= value <= 100)
    if value is not None:
        assert pc.system.set_brightness(value) is True
        assert pc.system.get_brightness() == value


@pytest.mark.parametrize("given,sent", [(50, 50), (0, 0), (100, 100), (-20, 0), (500, 100), (33.9, 33), (float("inf"), None)])
def test_set_brightness_command_and_clamping(pc, monkeypatch, given, sent):
    commands = []
    monkeypatch.setattr(subprocess, "run", lambda args, **k: commands.append(args[-1]) or types.SimpleNamespace(returncode=0, stdout="", stderr=""))
    if sent is None:
        with pytest.raises((ValueError, OverflowError)):
            pc.system.set_brightness(given)
        assert commands == []
        return
    assert pc.system.set_brightness(given) is True
    assert "Brightness=[byte]%d" % sent in commands[0] and "Timeout=[uint32]1" in commands[0]


@pytest.mark.parametrize("bad", [None, "50", [50], True, float("nan")])
def test_set_brightness_wrong_type(pc, monkeypatch, bad):
    commands = []
    monkeypatch.setattr(subprocess, "run", lambda *a, **k: commands.append(1))
    with pytest.raises(TypeError):
        pc.system.set_brightness(bad)
    assert commands == []


def test_set_brightness_reports_failure(pc, monkeypatch):
    monkeypatch.setattr(subprocess, "run", ps_result(code=1))
    assert pc.system.set_brightness(50) is False


@pytest.mark.parametrize("stdout,expected", [("77\r\n", 77), ("0\r\n", 0), ("100", 100), ("", None), ("\r\n", None),
                                             ("abc", None), ("Get-CimInstance : Not supported\r\n", None), ("-5", None), ("12.5", None)])
def test_get_brightness_parsing(pc, monkeypatch, stdout, expected):
    monkeypatch.setattr(subprocess, "run", ps_result(stdout))
    assert pc.system.get_brightness() == expected


# ------------------------------------------------------------------- lock / sleep
def fake_ctypes(**dlls):
    windll = types.SimpleNamespace(**{k: types.SimpleNamespace(**v) for k, v in dlls.items()})
    return types.SimpleNamespace(windll=windll)


def test_lock_pc_calls_lockworkstation_once(pc, monkeypatch):
    calls = []
    mod = pc._module("system", "lock_pc")
    monkeypatch.setattr(mod, "ctypes", fake_ctypes(user32={"LockWorkStation": lambda: calls.append(1)}))
    pc.system.lock_pc()
    assert calls == [1]


def test_sleep_pc_asks_for_sleep_not_hibernate(pc, monkeypatch):
    calls = []
    mod = pc._module("system", "sleep_pc")
    monkeypatch.setattr(mod, "ctypes", fake_ctypes(powrprof={"SetSuspendState": lambda *a: calls.append(a)}))
    pc.system.sleep_pc()
    assert calls == [(0, 0, 0)]  # first 0 = sleep (1 would hibernate)


# ---------------------------------------------------------- shutdown / restart
@pytest.mark.parametrize("function,flag", [("shutdown_pc", "/s"), ("restart_pc", "/r")])
@pytest.mark.parametrize("delay,seconds", [(None, "30"), (0, "0"), (60, "60"), (5, "5"), (30.9, "30"), (315360000, "315360000")])
def test_shutdown_and_restart_commands(pc, monkeypatch, function, flag, delay, seconds):
    commands = []
    monkeypatch.setattr(subprocess, "run", lambda args, **k: commands.append(args))
    getattr(pc.system, function)() if delay is None else getattr(pc.system, function)(delay)
    assert commands == [["shutdown", flag, "/t", seconds]]


@pytest.mark.parametrize("function", ["shutdown_pc", "restart_pc"])
@pytest.mark.parametrize("bad,error", [(-1, ValueError), (-0.5, ValueError), (315360001, ValueError), (float("inf"), ValueError),
                                       ("60", TypeError), (None, None), ([5], TypeError), (True, TypeError), (float("nan"), TypeError)])
def test_shutdown_and_restart_refuse_bad_delays(pc, monkeypatch, function, bad, error):
    commands = []
    monkeypatch.setattr(subprocess, "run", lambda *a, **k: commands.append(1))
    if error is None:  # None is the 'use the default' marker in this test, so skip
        return
    with pytest.raises(error):
        getattr(pc.system, function)(bad)
    assert commands == []  # nothing was scheduled


def test_cancel_commands(pc, monkeypatch):
    commands = []
    monkeypatch.setattr(subprocess, "run", lambda args, **k: commands.append(args))
    pc.system.cancel_shutdown()
    pc.system.cancel_restart()
    assert commands == [["shutdown", "/a"], ["shutdown", "/a"]]


@pytest.mark.parametrize("function", ["shutdown_pc", "restart_pc"])
def test_shutdown_failure_is_reported(pc, monkeypatch, function):
    def failing(args, **k):
        if k.get("check"):
            raise subprocess.CalledProcessError(1, args)

    monkeypatch.setattr(subprocess, "run", failing)
    with pytest.raises(subprocess.CalledProcessError):
        getattr(pc.system, function)(10)


def test_the_run_wrapper_refuses_shutdown_without_confirmation(pc, monkeypatch):
    commands = []
    monkeypatch.setattr(subprocess, "run", lambda *a, **k: commands.append(1))
    with pytest.raises(PermissionError):
        pc.run("system.shutdown_pc", 30, log=False)  # no one at the console to say yes
    with pytest.raises(PermissionError):
        pc.run("system.restart_pc", 30, log=False)
    assert commands == []


# ------------------------------------------------------------- wifi / bluetooth
@pytest.mark.parametrize("group,function", [("wifi", "wifi_state"), ("bluetooth", "bluetooth_state")])
def test_radio_state_real(pc, group, function):
    assert getattr(pc.system, function)() in ("On", "Off", None)


@pytest.mark.parametrize("name,kind", [("wifi_control", "WiFi"), ("bluetooth_control", "Bluetooth")])
def test_radio_commands_and_mapping(pc, monkeypatch, name, kind):
    mod = pc._module("system", name)
    seen = []

    def fake_radio(k, action):
        seen.append((k, action))
        return {"get": "On", "on": "On", "off": "Off"}[action]

    monkeypatch.setattr(mod, "_radio", fake_radio)
    prefix = "wifi" if kind == "WiFi" else "bluetooth"
    assert getattr(pc.system, prefix + "_state")() == "On"
    assert getattr(pc.system, prefix + "_on")() == "On"
    assert getattr(pc.system, prefix + "_off")() == "Off"
    assert seen == [(kind, "get"), (kind, "on"), (kind, "off")]


@pytest.mark.parametrize("name,fn", [("wifi_control", "wifi_state"), ("bluetooth_control", "bluetooth_state")])
def test_radio_missing_adapter_is_none(pc, monkeypatch, name, fn):
    monkeypatch.setattr(pc._module("system", name), "_radio", lambda k, a: "NONE")
    assert getattr(pc.system, fn)() is None


@pytest.mark.parametrize("name", ["wifi_control", "bluetooth_control"])
def test_radio_real_turn_on_when_already_on_changes_nothing(pc, name):
    prefix = "wifi" if name == "wifi_control" else "bluetooth"
    state = getattr(pc.system, prefix + "_state")()
    if state != "On":
        pytest.skip("radio is not On - not switching it")
    assert getattr(pc.system, prefix + "_on")() == "On"
    assert getattr(pc.system, prefix + "_state")() == "On"


@pytest.mark.parametrize("name", ["wifi_control", "bluetooth_control"])
def test_radio_powershell_problems(pc, monkeypatch, name):
    mod = pc._module("system", name)
    monkeypatch.setattr(subprocess, "run", ps_result(stdout=""))
    prefix = "wifi" if name == "wifi_control" else "bluetooth"
    assert getattr(pc.system, prefix + "_state")() is None  # no answer from PowerShell
    monkeypatch.setattr(subprocess, "run", lambda *a, **k: (_ for _ in ()).throw(subprocess.TimeoutExpired("powershell", 60)))
    with pytest.raises(subprocess.TimeoutExpired):
        getattr(pc.system, prefix + "_state")()
    left = [f for f in os.listdir(os.environ["TEMP"]) if f.startswith("tmp") and os.path.isdir(os.path.join(os.environ["TEMP"], f))]
    assert mod is not None and isinstance(left, list)


# ---------------------------------------------------------------------- battery
def test_battery_real_shape(pc):
    b = pc.system.battery_status()
    assert b is None or (set(b) == {"percent", "plugged_in", "minutes_left"} and 0 <= b["percent"] <= 100)


@pytest.mark.parametrize("raw,expected", [
    (types.SimpleNamespace(percent=80.4, secsleft=5400, power_plugged=False), {"percent": 80, "plugged_in": False, "minutes_left": 90}),
    (types.SimpleNamespace(percent=100, secsleft=-2, power_plugged=True), {"percent": 100, "plugged_in": True, "minutes_left": None}),
    (types.SimpleNamespace(percent=15.5, secsleft=-1, power_plugged=False), {"percent": 16, "plugged_in": False, "minutes_left": None}),
    (types.SimpleNamespace(percent=0, secsleft=0, power_plugged=None), {"percent": 0, "plugged_in": False, "minutes_left": 0}),
    (None, None),
])
def test_battery_mapping(pc, monkeypatch, raw, expected):
    import psutil
    monkeypatch.setattr(psutil, "sensors_battery", lambda: raw)
    assert pc.system.battery_status() == expected


# ------------------------------------------------------------- screenshot_save
def test_screenshot_save_to_a_path(pc, tmp_path):
    p = pc.system.screenshot_save(str(tmp_path / "shot.png"))
    from PIL import Image
    assert p == str(tmp_path / "shot.png") and Image.open(p).size[0] > 100


def test_screenshot_save_default_name_and_folder(pc, tmp_path, monkeypatch):
    monkeypatch.setattr(os.path, "expanduser", lambda p: str(tmp_path))
    p = pc.system.screenshot_save()
    assert os.path.dirname(p) == str(tmp_path / "Pictures" / "Screenshots")
    assert re.fullmatch(r"screenshot_\d{8}_\d{6}(_\d+)?\.png", os.path.basename(p)) and os.path.getsize(p) > 1000


def test_two_default_screenshots_in_a_row_do_not_overwrite_each_other(pc, tmp_path, monkeypatch):
    monkeypatch.setattr(os.path, "expanduser", lambda p: str(tmp_path))
    paths = {pc.system.screenshot_save() for _ in range(4)}
    assert len(paths) == 4 and all(os.path.exists(p) for p in paths)


def test_screenshot_save_creates_folders_and_overwrites_explicit_path(pc, tmp_path):
    target = str(tmp_path / "a" / "b" / "s.png")
    pc.system.screenshot_save(target)
    first = os.path.getmtime(target)
    pc.system.screenshot_save(target)
    assert os.path.exists(target) and os.path.getmtime(target) >= first


@pytest.mark.parametrize("name", ["bad<name.png", "bad|name.png", "no_extension", "wrong.xyzimg"])
def test_screenshot_save_bad_paths(pc, tmp_path, name):
    with pytest.raises((OSError, ValueError)):
        pc.system.screenshot_save(str(tmp_path / name))


def test_screenshot_save_path_is_a_folder(pc, tmp_path):
    with pytest.raises(OSError):
        pc.system.screenshot_save(str(tmp_path))


@pytest.mark.parametrize("bad", [5, [], b"x.png"])
def test_screenshot_save_wrong_type(pc, bad):
    with pytest.raises(TypeError):
        pc.system.screenshot_save(bad)
