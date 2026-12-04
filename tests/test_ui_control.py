"""UI control (press buttons inside apps): list, click, set/get text, select, check, expand, wait."""
import os
import subprocess
import time

import pytest

FORM = r'''
Add-Type -AssemblyName System.Windows.Forms
$f = New-Object Windows.Forms.Form; $f.Text = "%(title)s"; $f.Width = 460; $f.Height = 420
$f.StartPosition = "Manual"; $f.Left = 700; $f.Top = 120; $f.TopMost = $true
$t = New-Object Windows.Forms.TextBox; $t.Name = "txtInput"; $t.Left = 20; $t.Top = 20; $t.Width = 300; $f.Controls.Add($t)
$c = New-Object Windows.Forms.CheckBox; $c.Name = "chkAgree"; $c.Text = "Agree"; $c.Left = 20; $c.Top = 60; $f.Controls.Add($c)
$d = New-Object Windows.Forms.ComboBox; $d.Name = "cmbColor"; $d.Left = 20; $d.Top = 100; $d.DropDownStyle = "DropDownList"
[void]$d.Items.AddRange(@("Red","Green","Blue")); $f.Controls.Add($d)
$l = New-Object Windows.Forms.Label; $l.Name = "lblStatus"; $l.Text = "idle"; $l.Left = 20; $l.Top = 250; $l.Width = 400; $f.Controls.Add($l)
$b = New-Object Windows.Forms.Button; $b.Name = "btnGo"; $b.Text = "Go"; $b.Left = 20; $b.Top = 140
$b.Add_Click({ $l.Text = "clicked:" + $t.Text + ":" + $c.Checked + ":" + $d.Text }); $f.Controls.Add($b)
$b2 = New-Object Windows.Forms.Button; $b2.Name = "btnFast"; $b2.Text = "Go Faster"; $b2.Left = 120; $b2.Top = 140; $b2.Width = 100
$b2.Add_Click({ $l.Text = "fast clicked" }); $f.Controls.Add($b2)
$b3 = New-Object Windows.Forms.Button; $b3.Name = "btnOff"; $b3.Text = "Disabled"; $b3.Left = 20; $b3.Top = 180; $b3.Enabled = $false
$b3.Add_Click({ $l.Text = "SHOULD NOT HAPPEN" }); $f.Controls.Add($b3)
if ("%(late)s" -eq "yes") {
    $timer = New-Object Windows.Forms.Timer; $timer.Interval = 3500
    $timer.Add_Tick({ $timer.Stop(); $x = New-Object Windows.Forms.Button; $x.Name = "btnLate"; $x.Text = "LateButton"; $x.Left = 20; $x.Top = 300; $f.Controls.Add($x) })
    $timer.Start()
}
[void]$f.ShowDialog()
'''


@pytest.fixture
def make_form(pc, tmp_path):
    procs = []

    def make(late=False):
        title = "UIFORM_%d_%d" % (os.getpid(), int(time.time() * 1000) % 1000000)
        script = tmp_path / ("form_%s.ps1" % title)
        script.write_text(FORM % {"title": title, "late": "yes" if late else "no"}, encoding="utf-8")
        procs.append(subprocess.Popen(["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", str(script)]))
        assert pc.window.wait_for_window(title, timeout=20), "test form did not open"
        time.sleep(1.0)
        return title

    yield make
    for p in procs:
        if p.poll() is None:
            p.kill()


@pytest.fixture(scope="module")
def module_form(pc, tmp_path_factory):
    title = "UIFORM_MOD_%d" % os.getpid()
    script = tmp_path_factory.mktemp("ui") / "form.ps1"
    script.write_text(FORM % {"title": title, "late": "no"}, encoding="utf-8")
    proc = subprocess.Popen(["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", str(script)])
    assert pc.window.wait_for_window(title, timeout=20), "test form did not open"
    time.sleep(1.5)
    yield title
    proc.kill()


@pytest.fixture
def form(module_form, pc):
    """Shared form, reset to a known state before each test."""
    pc.ui_control.set_text(module_form, "txtInput", "")
    pc.ui_control.uncheck_control(module_form, "Agree")
    return module_form


# ---------------------------------------------------------------- list_controls
def test_list_controls_contents(pc, form):
    controls = pc.ui_control.list_controls(form)
    names = {c["name"] for c in controls}
    ids = {c["automation_id"] for c in controls}
    assert {"Go", "Go Faster", "Agree", "Disabled"} <= names
    assert {"txtInput", "chkAgree", "cmbColor", "btnGo", "lblStatus"} <= ids
    for c in controls:
        assert set(c) == {"name", "control_type", "automation_id", "enabled", "x", "y", "width", "height"}
        assert c["width"] >= 0 and c["height"] >= 0


def test_list_controls_filter_by_type(pc, form):
    buttons = pc.ui_control.list_controls(form, control_type="Button")
    assert {"Go", "Go Faster", "Disabled"} <= {b["name"] for b in buttons}
    assert all(b["control_type"] == "Button" for b in buttons)
    assert not any(b["name"] == "Agree" for b in buttons)


def test_list_controls_limit(pc, form):
    assert len(pc.ui_control.list_controls(form, max_controls=2)) == 2
    assert pc.ui_control.list_controls(form, max_controls=0) == []


def test_list_controls_reports_disabled(pc, form):
    by_name = {c["name"]: c for c in pc.ui_control.list_controls(form)}
    assert by_name["Disabled"]["enabled"] is False and by_name["Go"]["enabled"] is True


def test_list_controls_unknown_type_is_a_clear_error(pc, form):
    with pytest.raises((ValueError, LookupError)):
        pc.ui_control.list_controls(form, control_type="NotARealType")


def test_every_function_with_a_missing_window(pc):
    gone = "no such window %d" % time.time()
    with pytest.raises(LookupError):
        pc.ui_control.list_controls(gone)
    with pytest.raises(LookupError):
        pc.ui_control.click_control(gone, "x")
    with pytest.raises(LookupError):
        pc.ui_control.set_text(gone, "x", "y")
    with pytest.raises(LookupError):
        pc.ui_control.get_text(gone, "x")
    with pytest.raises(LookupError):
        pc.ui_control.check_control(gone, "x")
    assert pc.ui_control.wait_for_control(gone, "x", timeout=0.5) is None


@pytest.mark.parametrize("bad", ["", "  ", None, 5])
def test_empty_or_wrong_window_title(pc, bad):
    with pytest.raises(ValueError):
        pc.ui_control.list_controls(bad)
    with pytest.raises(ValueError):
        pc.ui_control.click_control(bad, "x")


# ---------------------------------------------------------------- click_control
def test_click_by_name(pc, form):
    pc.ui_control.set_text(form, "txtInput", "abc")
    assert pc.ui_control.click_control(form, "Go") is True
    assert pc.ui_control.get_text(form, "lblStatus") == "clicked:abc:False:"


@pytest.mark.parametrize("name", ["Go", "go", "GO", "btnGo", "  Go  "])
def test_click_name_variants_prefer_the_exact_control(pc, form, name):
    pc.ui_control.click_control(form, name)
    assert pc.ui_control.get_text(form, "lblStatus").startswith("clicked:")  # "Go", not "Go Faster"


def test_click_partial_name_and_automation_id(pc, form):
    pc.ui_control.click_control(form, "Faster")
    assert pc.ui_control.get_text(form, "lblStatus") == "fast clicked"
    pc.ui_control.click_control(form, "btnGo")
    assert pc.ui_control.get_text(form, "lblStatus").startswith("clicked:")


def test_click_with_real_mouse_and_type_filter(pc, form):
    assert pc.ui_control.click_control(form, "Go Faster", use_mouse=True) is True
    assert pc.ui_control.get_text(form, "lblStatus") == "fast clicked"
    assert pc.ui_control.click_control(form, "Go", control_type="Button") is True


def test_click_missing_control(pc, form):
    with pytest.raises(LookupError):
        pc.ui_control.click_control(form, "Nonexistent Button")
    with pytest.raises(LookupError):
        pc.ui_control.click_control(form, "Go", control_type="CheckBox")  # exists, but not as that type


@pytest.mark.parametrize("bad", ["", "   ", None])
def test_click_empty_control_name(pc, form, bad):
    with pytest.raises(ValueError):
        pc.ui_control.click_control(form, bad)


def test_click_disabled_control_is_refused(pc, form):
    """Before the fix this 'succeeded' silently without doing anything."""
    with pytest.raises(RuntimeError, match="disabled"):
        pc.ui_control.click_control(form, "Disabled")
    with pytest.raises(RuntimeError, match="disabled"):
        pc.ui_control.click_control(form, "Disabled", use_mouse=True)
    assert pc.ui_control.get_text(form, "lblStatus") != "SHOULD NOT HAPPEN"


# ------------------------------------------------------------ set_text / get_text
@pytest.mark.parametrize("text", [
    "hello", "", " ", "  spaces  inside  ", "\u0928\u092e\u0938\u094d\u0924\u0947", "\U0001F600 emoji", "+^%~(){}[]",
    "C:\\path\\to\\file.txt", "quotes \"double\" 'single'", "x" * 500, "line1\nline2"[:5],
])
def test_set_then_get_text(pc, form, text):
    assert pc.ui_control.set_text(form, "txtInput", text) is True
    assert pc.ui_control.get_text(form, "txtInput") == text


def test_set_text_replaces_old_text(pc, form):
    pc.ui_control.set_text(form, "txtInput", "first")
    pc.ui_control.set_text(form, "txtInput", "second")
    assert pc.ui_control.get_text(form, "txtInput") == "second"


def test_set_text_goes_into_the_right_box_and_is_used_by_a_button(pc, form):
    pc.ui_control.set_text(form, "txtInput", "typed by assistant")
    pc.ui_control.click_control(form, "Go")
    assert "typed by assistant" in pc.ui_control.get_text(form, "lblStatus")


def test_set_text_errors(pc, form):
    with pytest.raises(LookupError):
        pc.ui_control.set_text(form, "no such box", "x")
    with pytest.raises(ValueError):
        pc.ui_control.set_text(form, "", "x")


@pytest.mark.parametrize("control,expected", [("lblStatus", "idle"), ("Go", "Go"), ("Agree", "Agree")])
def test_get_text_of_other_controls(pc, module_form, control, expected):
    pc.ui_control.click_control(module_form, "Go Faster")  # puts a known text in the label
    value = pc.ui_control.get_text(module_form, control)
    assert value == ("fast clicked" if control == "lblStatus" else expected)


def test_get_text_missing(pc, form):
    with pytest.raises(LookupError):
        pc.ui_control.get_text(form, "nothing here")


# ------------------------------------------------------------- check / uncheck
def test_check_uncheck_cycle_is_idempotent(pc, form):
    assert pc.ui_control.is_checked(form, "Agree") is False
    assert pc.ui_control.check_control(form, "Agree") is True
    assert pc.ui_control.check_control(form, "Agree") is True  # again: stays ticked, not toggled off
    assert pc.ui_control.is_checked(form, "Agree") is True
    assert pc.ui_control.uncheck_control(form, "Agree") is True
    assert pc.ui_control.uncheck_control(form, "Agree") is True
    assert pc.ui_control.is_checked(form, "Agree") is False


def test_checkbox_state_is_seen_by_the_app(pc, form):
    pc.ui_control.check_control(form, "Agree")
    pc.ui_control.click_control(form, "Go")
    assert pc.ui_control.get_text(form, "lblStatus").split(":")[2] == "True"


@pytest.mark.parametrize("function", ["check_control", "uncheck_control", "is_checked"])
def test_check_functions_on_things_that_are_not_checkboxes(pc, form, function):
    with pytest.raises((TypeError, RuntimeError)):
        getattr(pc.ui_control, function)(form, "Go")  # a button is not a checkbox
    with pytest.raises(LookupError):
        getattr(pc.ui_control, function)(form, "no such checkbox")


# ------------------------------------------------------------------ select_item
@pytest.mark.parametrize("item", ["Red", "Green", "Blue"])
def test_select_each_item(pc, form, item):
    assert pc.ui_control.select_item(form, "cmbColor", item) is True
    pc.ui_control.click_control(form, "Go")
    assert pc.ui_control.get_text(form, "lblStatus").endswith(":" + item)


def test_select_unknown_item(pc, form):
    with pytest.raises((LookupError, ValueError)):
        pc.ui_control.select_item(form, "cmbColor", "Purple")


def test_select_in_a_missing_dropdown(pc, form):
    with pytest.raises(LookupError):
        pc.ui_control.select_item(form, "no such dropdown", "Red")


# ------------------------------------------------------------ expand / collapse
def test_expand_then_collapse_dropdown(pc, form):
    assert pc.ui_control.expand_control(form, "cmbColor") is True
    time.sleep(0.4)
    assert pc.ui_control.collapse_control(form, "cmbColor") is True


def test_expand_something_that_cannot_expand(pc, form):
    with pytest.raises((TypeError, RuntimeError)):
        pc.ui_control.expand_control(form, "Go")
    with pytest.raises(LookupError):
        pc.ui_control.expand_control(form, "no such thing")


# -------------------------------------------------------------- wait_for_control
def test_wait_for_existing_control(pc, form):
    start = time.time()
    info = pc.ui_control.wait_for_control(form, "Go", timeout=10)
    assert info["name"] == "Go" and info["control_type"] == "Button" and time.time() - start < 5


def test_wait_for_missing_control_times_out(pc, form):
    start = time.time()
    assert pc.ui_control.wait_for_control(form, "never appears", timeout=1.5, interval=0.2) is None
    assert 1.4 <= time.time() - start < 10


def test_wait_for_control_that_appears_later(pc, make_form):
    form = make_form(late=True)
    assert pc.ui_control.wait_for_control(form, "LateButton", timeout=0.3) is None  # not there yet
    info = pc.ui_control.wait_for_control(form, "LateButton", timeout=20, interval=0.5)
    assert info and info["name"] == "LateButton"
