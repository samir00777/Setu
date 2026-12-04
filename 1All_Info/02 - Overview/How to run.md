---
title: "How to run"
type: "overview"
tags:
  - "voice-pc-assistant"
  - "overview"
  - "howto"
---
# How to run

Open a terminal in the project folder first:

```powershell
cd "C:\Users\samir\OneDrive\Desktop\BBT\Voice-Controlled PC Assistant"
```

## Use the functions

```powershell
python pc_control.py                                   # prints all 130 actions
python -c "import pc_control as pc; print(pc.open_app('calculator'))"
python -c "import pc_control as pc; print(pc.system.get_volume())"
```

Or write your own script in the same folder and start it with `python my_script.py`:

```python
import pc_control as pc

pc.open_app("youtube")
pc.keyboard.type_text("hello")
pc.run("mouse.click", 500, 300)
```

## Run one file's demo

```powershell
cd mouse
python move.py        # most demos wait 3 seconds first so you can click into a text box
```

> [!warning] A few demos act at once: `system/lock_pc.py` locks the PC and `system/sleep_pc.py` puts it to sleep.

## Run the tests

```powershell
python -B -m pytest tests/test_files.py          # one file (recommended)
python -B -m pytest -m "not real"                # skip tests that use real windows, apps and the browser
python -B -m pytest                              # everything, several minutes; needs plenty of free memory
```

> [!note] The mouse, keyboard and window tests move the real cursor and type into test windows. Do not touch the mouse or keyboard while they run. A single run of everything was once stopped by Windows because the PC ran low on memory, so running one file at a time is best.

## Libraries

```powershell
pip install pywinauto psutil pycaw playwright pillow numpy opencv-python send2trash pytest
```
The assistant uses your installed Edge, Chrome or Brave, so `playwright install` is only needed if you want Playwright's own browsers.

## Updating this vault
This vault was generated from the real source files. After the code changes, the notes must be refreshed too; every change is recorded in [[02 - Overview/Change log]].

Home: [[00 - MAIN INFO]] · See also: [[02 - Overview/Tests overview]]
