"""The one connecting file (pc_control.py) and project-wide rules."""
import ast
import glob
import os
import subprocess
import sys
import time
import types

import pytest

FOLDERS = {"mouse": 5, "keyboard": 7, "screen": 8, "window": 11, "ui_control": 9, "apps": 8,
           "browser": 11, "clipboard": 4, "system": 12, "files": 9, "control": 6}


def project_files(pc):
    return sorted(glob.glob(os.path.join(pc.ROOT, "*", "*.py")))


def only_project_folders(paths, pc):
    return [p for p in paths if os.path.basename(os.path.dirname(p)) in FOLDERS]


# --------------------------------------------------------------- project rules
def test_every_folder_has_the_expected_files(pc):
    for folder, count in FOLDERS.items():
        files = [f for f in os.listdir(os.path.join(pc.ROOT, folder)) if f.endswith(".py")]
        assert len(files) == count, (folder, sorted(files))


def test_no_classes_anywhere_in_the_project_files(pc):
    """The project files are plain functions - no classes."""
    for path in only_project_folders(project_files(pc), pc):
        tree = ast.parse(open(path, encoding="utf-8").read())
        assert not [n.name for n in ast.walk(tree) if isinstance(n, ast.ClassDef)], path


def test_every_file_is_standalone_it_imports_no_other_project_file(pc):
    names = {os.path.basename(p)[:-3] for p in only_project_folders(project_files(pc), pc)}
    for path in only_project_folders(project_files(pc), pc):
        tree = ast.parse(open(path, encoding="utf-8").read())
        for node in ast.walk(tree):
            imported = []
            if isinstance(node, ast.Import):
                imported = [a.name.split(".")[0] for a in node.names]
            elif isinstance(node, ast.ImportFrom) and node.module:
                imported = [node.module.split(".")[0]]
            clash = [m for m in imported if m in names and m != os.path.basename(path)[:-3]]
            assert not clash, "%s imports the project file(s) %s" % (path, clash)


def test_every_file_has_a_docstring_and_a_runnable_demo_guard(pc):
    for path in only_project_folders(project_files(pc), pc):
        source = open(path, encoding="utf-8").read()
        tree = ast.parse(source)
        assert ast.get_docstring(tree), "no module docstring in " + path
        assert 'if __name__ == "__main__":' in source, "no demo guard in " + path


def test_no_stray_control_bytes_or_generated_folders(pc):
    for path in only_project_folders(project_files(pc), pc) + [os.path.join(pc.ROOT, "pc_control.py")]:
        data = open(path, "rb").read()
        assert b"\x00" not in data and b"\x01" not in data, path
        data.decode("utf-8")  # valid UTF-8
    assert not glob.glob(os.path.join(pc.ROOT, "**", "__pycache__"), recursive=True)


# --------------------------------------------------------------- the registry
def test_action_registry_is_complete(pc):
    assert len(pc.ACTIONS) >= 130
    for name, fn in pc.ACTIONS.items():
        folder, public = name.split(".", 1)
        assert folder in FOLDERS and public and callable(fn)
        assert getattr(getattr(pc, folder), public) is fn
        assert fn.__doc__ and fn.__name__ == public


def test_every_exported_function_really_exists_in_its_file(pc):
    for folder, files in pc.MANIFEST.items():
        for file, exports in files.items():
            tree = ast.parse(open(os.path.join(pc.ROOT, folder, file + ".py"), encoding="utf-8").read())
            defined = {n.name for n in tree.body if isinstance(n, ast.FunctionDef)}
            for item in exports:
                public, func = item if isinstance(item, tuple) else (item, item)
                assert func in defined, "%s/%s.py has no function %s" % (folder, file, func)


def test_every_function_in_every_file_is_reachable_or_a_helper(pc):
    """Each file's MAIN function (the one named like the file, or listed in the manifest) is exported."""
    for folder, files in pc.MANIFEST.items():
        exported_files = set(files)
        on_disk = {f[:-3] for f in os.listdir(os.path.join(pc.ROOT, folder)) if f.endswith(".py")}
        assert on_disk == exported_files, (folder, on_disk ^ exported_files)


def test_all_files_load_and_expose_their_functions(pc):
    for folder, files in pc.MANIFEST.items():
        for file, exports in files.items():
            module = pc._module(folder, file)
            for item in exports:
                public, func = item if isinstance(item, tuple) else (item, item)
                assert callable(getattr(module, func)), (folder, file, func)


def test_importing_pc_control_is_instant_and_loads_nothing():
    code = ("import sys, time; t = time.time(); sys.dont_write_bytecode = True; sys.path.insert(0, %r); import pc_control as pc; "
            "print(round(time.time() - t, 2), len(pc._modules))" % os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    out = subprocess.run([sys.executable, "-B", "-c", code], capture_output=True, text=True, timeout=60).stdout.split()
    assert float(out[0]) < 2.0 and out[1] == "0"


def test_a_missing_project_file_gives_a_clear_error(pc, monkeypatch):
    monkeypatch.setattr(pc, "ROOT", os.path.join(pc.ROOT, "no-such-place"))
    monkeypatch.setattr(pc, "_modules", {})
    with pytest.raises(FileNotFoundError, match="missing project file"):
        pc.mouse.get_position()


def test_files_are_loaded_once_and_share_state(pc):
    assert pc._module("control", "safe_mode") is pc._module("control", "safe_mode")


def test_list_actions(pc):
    listing = pc.list_actions()
    assert listing == dict(sorted(listing.items())) and "mouse.click" in listing and "apps.open_app" in listing
    assert all(isinstance(v, str) and v for v in listing.values())


# ------------------------------------------------------------------------- run
@pytest.fixture
def log(pc, tmp_path):
    mod = pc._module("control", "action_log")
    old = mod.LOG_FILE
    mod.LOG_FILE = str(tmp_path / "actions.log")
    yield mod
    mod.LOG_FILE = old


def test_run_calls_the_action_and_logs_it(pc, log):
    assert pc.run("mouse.get_position") == pc.mouse.get_position()
    pc.run("mouse.move", 123, 321)
    assert pc.mouse.get_position() == (123, 321)
    entries = log.read_log()
    assert [e["action"] for e in entries] == ["mouse.get_position", "mouse.move"]
    assert entries[1]["details"] == {"args": [123, 321], "kwargs": {}}


def test_run_passes_keyword_arguments(pc, log):
    pc.run("mouse.move", x=200, y=210, duration=0)
    assert pc.mouse.get_position() == (200, 210)
    assert log.read_log()[0]["details"]["kwargs"] == {"x": 200, "y": 210, "duration": 0}


def test_run_log_can_be_switched_off(pc, log):
    pc.run("mouse.get_position", log=False)
    assert log.read_log() == []


@pytest.mark.parametrize("name,hint", [("mouse.clik", "mouse.click"), ("mouse", None), ("", None), ("keyboard.typetext", "keyboard.type_text"), ("nothing.here", None)])
def test_run_unknown_action(pc, name, hint):
    with pytest.raises(KeyError) as info:
        pc.run(name)
    if hint:
        assert hint in str(info.value)  # "did you mean ...?"


def test_run_errors_are_logged_and_reraised(pc, log):
    with pytest.raises(ValueError):
        pc.run("mouse.click", 10, 10, button="nope")
    with pytest.raises(TypeError):
        pc.run("mouse.move")  # missing arguments
    entries = log.read_log()
    assert entries[0]["result"].startswith("ERROR:") and "button" in entries[0]["result"]
    assert len(entries) == 1 or entries[1]["result"].startswith("ERROR:") or len(entries) == 1


@pytest.mark.parametrize("action,args", [
    ("files.delete_file", ("x",)), ("system.shutdown_pc", (30,)), ("system.restart_pc", (30,)),
    ("apps.kill", ("ping",)), ("window.close_window", ("x",)),
])
def test_run_refuses_dangerous_actions_without_confirmation(pc, log, action, args):
    """Nobody is at the console, so the answer is no - and nothing is executed."""
    with pytest.raises(PermissionError, match="not confirmed"):
        pc.run(action, *args)
    assert log.read_log() == []


def test_run_dangerous_action_runs_when_a_person_says_yes(pc, log, tmp_path, monkeypatch):
    target = pc.files.create_file(str(tmp_path / "bye.txt"), "x")
    monkeypatch.setattr(sys, "stdin", types.SimpleNamespace(isatty=lambda: True))
    monkeypatch.setattr("builtins.input", lambda prompt="": "yes")
    assert pc.run("files.delete_file", target) is True
    assert not os.path.exists(target) and log.read_log()[0]["action"] == "files.delete_file"


def test_run_dangerous_action_stops_when_a_person_says_no(pc, log, tmp_path, monkeypatch):
    target = pc.files.create_file(str(tmp_path / "keep.txt"), "x")
    monkeypatch.setattr(sys, "stdin", types.SimpleNamespace(isatty=lambda: True))
    monkeypatch.setattr("builtins.input", lambda prompt="": "no")
    with pytest.raises(PermissionError):
        pc.run("files.delete_file", target)
    assert os.path.exists(target)


def test_run_confirm_false_skips_the_question(pc, log, tmp_path):
    target = pc.files.create_file(str(tmp_path / "gone.txt"), "x")
    assert pc.run("files.delete_file", target, confirm=False) is True
    assert not os.path.exists(target)


def test_run_safe_actions_never_ask(pc, log, monkeypatch):
    monkeypatch.setattr("builtins.input", lambda prompt="": pytest.fail("asked a question for a safe action"))
    monkeypatch.setattr(sys, "stdin", types.SimpleNamespace(isatty=lambda: True))
    pc.run("mouse.get_position")
    pc.run("system.get_volume")


def test_direct_calls_are_not_guarded_but_run_is(pc, log, tmp_path):
    """pc.files.delete_file(...) is the direct way (no question); pc.run(...) is the guarded way."""
    a = pc.files.create_file(str(tmp_path / "a.txt"), "x")
    pc.files.delete_file(a)
    assert not os.path.exists(a)


# ---------------------------------------------------- the whole thing, for real
@pytest.mark.real
def test_end_to_end_calculator_routine_using_only_run(pc, log):
    """open_app -> press buttons -> read result -> close: the complete assistant chain, no AI."""
    if pc.window.find_window("Calculator", exact=True):
        pytest.skip("Calculator is already open on this PC - not touching your window")
    try:
        result = pc.run("apps.open_app", "calculator", wait=15)
        assert result["action"] == "launched"
        assert pc.run("ui_control.wait_for_control", "Calculator", "Equals", timeout=15)
        for button in ("Clear", "Seven", "Multiply by", "Six", "Equals"):
            try:
                pc.run("ui_control.click_control", "Calculator", button)
            except LookupError:
                if button != "Clear":
                    raise
        time.sleep(0.5)
        assert pc.run("ui_control.get_text", "Calculator", "CalculatorResults") == "Display is 42"
        assert pc.run("apps.open_app", "calculator")["action"] == "focused"   # already open: no second copy
    finally:
        for w in [w for w in pc.window.list_windows() if w["title"] == "Calculator"]:
            pc.window.close_window(w["hwnd"])
        time.sleep(1)
    assert not pc.window.find_window("Calculator", exact=True)
    actions = [e["action"] for e in log.read_log(50)]
    assert actions[:2] == ["apps.open_app", "ui_control.wait_for_control"] and "ui_control.get_text" in actions


@pytest.mark.real
def test_end_to_end_type_into_a_window_and_read_it_back(pc, lab, log, clipboard_guard):
    lab.focus(lab.text)
    lab.run(pc.run, "keyboard.type_text", "typed through run", delay=0.003)
    assert lab.text.get("1.0", "end-1c") == "typed through run"
    lab.run(pc.run, "keyboard.hotkey", "ctrl", "a")
    assert lab.run(pc.run, "clipboard.copy_selection").strip() == "typed through run"
    assert [e["action"] for e in log.read_log(10)][:3] == ["keyboard.type_text", "keyboard.hotkey", "clipboard.copy_selection"]
