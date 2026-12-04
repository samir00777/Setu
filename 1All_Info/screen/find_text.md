---
title: "find_text.py"
aliases:
  - "find_text.py"
  - "find_text"
type: "code-file"
project-folder: "screen"
path: "screen/find_text.py"
source: "C:\\Users\\samir\\OneDrive\\Desktop\\BBT\\Voice-Controlled PC Assistant\\screen\\find_text.py"
lines: 182
functions:
  - "check_region"
  - "read_text"
  - "find_all_text"
  - "find_text"
windows-api:
  - "GetSystemMetrics"
  - "SetProcessDpiAwareness"
libraries:
  - "PIL"
tested-by:
  - "[[tests/test_screen]]"
  - "[[tests/test_pc_control]]"
concepts:
  - "[[06 - Concepts/subprocess]]"
  - "[[06 - Concepts/Windows PowerShell]]"
  - "[[06 - Concepts/OCR (Windows built-in)]]"
  - "[[06 - Concepts/Pillow]]"
  - "[[06 - Concepts/tempfile]]"
  - "[[06 - Concepts/Windows API]]"
  - "[[06 - Concepts/ctypes]]"
  - "[[06 - Concepts/Screen coordinates and DPI]]"
  - "[[06 - Concepts/os module and paths]]"
  - "[[06 - Concepts/try except finally]]"
  - "[[06 - Concepts/Input validation]]"
  - "[[06 - Concepts/Standalone file and demo guard]]"
tags:
  - "voice-pc-assistant"
  - "code"
  - "folder/screen"
---
# find_text.py

> Finds a word or phrase on the screen and returns the spot to click.

Part of [[03 - Folder overviews/Folder - screen|the screen folder]] · Project path `screen/find_text.py` · Python 3.11 · 182 lines · **standalone file**: it imports no other project file.

## What it does
Finds a word or phrase on the screen and returns the spot to click.

## Functions
| Function | Signature | Meaning |
|---|---|---|
| `find_text` | `find_text(text, region=None, case_sensitive=False, lang=None, scale=1)` | (x, y) of the centre of the first match, or None. |
| `find_all_text` | `find_all_text(text, region=None, case_sensitive=False, lang=None, scale=1)` | every match as {'text', 'x', 'y', 'left', 'top', 'width', 'height'}. |

## How it works
Runs the same OCR as read_text (the file carries its own copy so it works alone) and searches each line for the text. A phrase of several words is matched across neighbouring words and its box covers all of them. Matching ignores case unless case_sensitive=True and also finds parts of words ('Mess' finds 'Message').

<!-- concepts:start -->
## Concepts explained

> [!info] What this section is
> It explains, in plain language, every tool, library and Windows idea this file relies on. For each one you get **what it is**, then **exactly how this file uses it**, with the real lines of code. Longer versions with examples and common mistakes are in the concept notes (folder `06 - Concepts`).

**In this file:** [[06 - Concepts/subprocess|subprocess]] · [[06 - Concepts/Windows PowerShell|Windows PowerShell]] · [[06 - Concepts/OCR (Windows built-in)|OCR with the Windows built-in engine]] · [[06 - Concepts/Pillow|Pillow (images and screenshots)]] · [[06 - Concepts/tempfile|tempfile (temporary folders)]] · [[06 - Concepts/Windows API|The Windows API (user32, kernel32, gdi32 ...)]] · [[06 - Concepts/ctypes|ctypes (calling Windows from Python)]] · [[06 - Concepts/Screen coordinates and DPI|Screen coordinates and display scaling (DPI)]] · [[06 - Concepts/os module and paths|os and os.path (files and folders)]] · [[06 - Concepts/try except finally|try / except / finally]] · [[06 - Concepts/Input validation|Input validation]] · [[06 - Concepts/Standalone file and demo guard|The standalone file and its demo guard]]

### 1. subprocess

**What it is.** `subprocess` is the Python module for starting another program from your own program. Python launches the other program as a separate *process*, can wait for it to finish, and can collect what it printed (its *standard output*), what it complained about (its *standard error*) and a number saying how it ended (its *exit code*). It is how a Python file can use tools that Python itself does not have, such as Windows PowerShell or `shutdown.exe`.

**How this file uses it.** Carries its own copy of the OCR reader: `subprocess.run(["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", ps1, png, lang or ""], capture_output=True, timeout=60)` starts PowerShell with the OCR script on a temporary screenshot. Exit code `2` = no OCR language; other non-zero = failure. `find_text` then searches the words that came back.

**The call on line 93, explained** (`subprocess.run`):

| Part of the command | Meaning |
|---|---|
| `powershell` | the program to start: Windows PowerShell. |
| `-NoProfile` | do not load the user's PowerShell start-up script (faster, same on every PC). |
| `-ExecutionPolicy` | sets the script-execution policy for this one run... |
| `Bypass` | ...to `Bypass`, so the temporary script is allowed to run (no setting on the PC is changed). |
| `-File` | the next argument is a script file to run. |
| `capture_output=True` | collect what the program prints (stdout) and its errors (stderr) in memory so Python can read them. |
| `timeout=60` | stop waiting after this many seconds and raise `subprocess.TimeoutExpired`. |

*Full explanation with example and common mistakes: [[06 - Concepts/subprocess|subprocess]].*

### 2. Windows PowerShell

**What it is.** Windows PowerShell is the command-line program (`powershell.exe`) that ships with Windows. Python cannot reach some Windows features directly - the list of Start menu apps, screen brightness, Wi-Fi and Bluetooth switches, the built-in text reader (OCR) - but PowerShell can, because it can call the Windows Management and Windows Runtime interfaces. So these files start PowerShell with `subprocess`, give it a small command or script, and read back the text it prints.

**How this file uses it.** Uses the same temporary OCR script as `read_text` (see the OCR concept): PowerShell turns the screenshot into word positions, one TAB-separated line per word.

**In the code:**

```python
# line 39
[void][Windows.Media.Ocr.OcrEngine,Windows.Foundation.UniversalApiContract,ContentType=WindowsRuntime]

# line 42
    $engine = [Windows.Media.Ocr.OcrEngine]::TryCreateFromLanguage([Windows.Globalization.Language]::new($Lang))

# line 44
    $engine = [Windows.Media.Ocr.OcrEngine]::TryCreateFromUserProfileLanguages()
```

*Full explanation with example and common mistakes: [[06 - Concepts/Windows PowerShell|Windows PowerShell]].*

### 3. OCR with the Windows built-in engine

**What it is.** OCR (optical character recognition) means reading text from a picture. Windows 10/11 contains its own OCR engine, `Windows.Media.Ocr.OcrEngine`, which works fully **offline**. The project takes a screenshot, saves it as a PNG in a temporary folder, runs a small PowerShell script that decodes the PNG and gives it to the engine, and gets back every word with its position. Python then converts those positions to real screen pixels, so `find_text` can return a point you can click.

**How this file uses it.** Uses the OCR result to search: `find_all_text` goes through every line, tries every run of neighbouring words and compares it with the wanted text (ignoring case unless asked). The box of a phrase covers all its words; `find_text` returns the centre of the first match as `(x, y)`.

**In the code:**

```python
# line 39
[void][Windows.Media.Ocr.OcrEngine,Windows.Foundation.UniversalApiContract,ContentType=WindowsRuntime]

# line 40
[void][Windows.Graphics.Imaging.BitmapDecoder,Windows.Graphics.Imaging,ContentType=WindowsRuntime]

# line 42
    $engine = [Windows.Media.Ocr.OcrEngine]::TryCreateFromLanguage([Windows.Globalization.Language]::new($Lang))
```

*Full explanation with example and common mistakes: [[06 - Concepts/OCR (Windows built-in)|OCR (Windows built-in)]].*

### 4. Pillow (images and screenshots)

**What it is.** Pillow is the Python imaging library (imported as `PIL`). `ImageGrab.grab(bbox)` copies the pixels of a rectangle from the screen into an *image object*. That object can be converted (`.convert("RGB")`), resized, saved to a file (the format follows the file extension: `.png`, `.jpg`) or handed to other tools such as OpenCV. All screenshot and OCR features start here.

**How this file uses it.** Takes the screenshot for OCR with `ImageGrab.grab(...).convert("RGB")`, optionally enlarges it with `resize` when `scale` is not 1, and saves it as a PNG for the OCR script.

**In the code:**

```python
# line 18
from PIL import ImageGrab

# line 83
    image = ImageGrab.grab(bbox=(rx, ry, rx + rw, ry + rh), all_screens=True).convert("RGB")

# line 85
        image = image.resize((int(rw * scale), int(rh * scale)))

# line 89
    image.save(png)
```

*Full explanation with example and common mistakes: [[06 - Concepts/Pillow|Pillow]].*

### 5. tempfile (temporary folders)

**What it is.** `tempfile.mkdtemp()` creates a brand-new, uniquely named empty folder in Windows' temporary area and returns its path. The project uses it when a helper needs a place for short-lived files - the screenshot that OCR reads, or the PowerShell script file - and then deletes those files and the folder again in a `finally` block.

**How this file uses it.** Same as `read_text`: a temporary folder holds the screenshot and the OCR script, and `finally` removes them.

**In the code:**

```python
# line 87
    folder = tempfile.mkdtemp()

# line 104
            os.rmdir(folder)
```

*Full explanation with example and common mistakes: [[06 - Concepts/tempfile|tempfile]].*

### 6. The Windows API (user32, kernel32, gdi32 ...)

**What it is.** The *Windows API* (also called Win32) is the set of thousands of functions Windows offers to programs: open windows, read keys, draw pixels, query processes, change power state. They live in system libraries. This project calls only the handful it needs, always through `ctypes`, and every call is explained in the table of each file.

**How this file uses it.** This file calls the Windows functions listed below (libraries: `shcore`, `user32`). Each call goes through `ctypes`; the table says what every function does.

| Windows function | Library | What it does |
|---|---|---|
| `GetSystemMetrics` | user32 | Reads a system number: 0 and 1 are the main screen width and height; 76-79 are the position and size of the whole multi-monitor desktop. |
| `SetProcessDpiAwareness` | shcore | Tells Windows this program wants real pixels, not scaled ones (value 2 = aware of each monitor's scaling). |

*Full explanation with example and common mistakes: [[06 - Concepts/Windows API|Windows API]].*

### 7. ctypes (calling Windows from Python)

**What it is.** `ctypes` lets Python call functions that live in Windows' own system libraries (DLL files such as `user32.dll`) without installing anything. `ctypes.windll.user32` loads `user32.dll`; after that `user32.SetCursorPos(100, 200)` is an ordinary-looking Python call that moves the real cursor. This is how the mouse, keyboard, window, clipboard and screen files work.

**How this file uses it.** The file loads `shcore`, `user32` with `ctypes.windll` and calls their functions like Python functions.

**In the code:**

```python
# line 20
user32 = ctypes.windll.user32

# line 22
    ctypes.windll.shcore.SetProcessDpiAwareness(2)  # real pixels on high-DPI screens
```

*Full explanation with example and common mistakes: [[06 - Concepts/ctypes|ctypes]].*

### 8. Screen coordinates and display scaling (DPI)

**What it is.** Positions on the screen are counted in **pixels** from the top-left corner: x grows to the right, y grows **down**. On a PC with display scaling (for example 125 %), Windows can lie to a program and report "scaled" coordinates. The files in this project therefore call `SetProcessDpiAwareness(2)` first, which tells Windows: *give me the real pixels*. After that, every number from `GetSystemMetrics`, `GetCursorPos`, `GetWindowRect` or a screenshot refers to the same real pixel grid.

**How this file uses it.** At load time it calls `SetProcessDpiAwareness(2)` (inside `try/except`, because it can only be set once), so every position it reads or uses is a real pixel. `GetSystemMetrics` gives the size or position of the screen (0 and 1: main screen width and height; 76-79: the whole multi-monitor desktop).

**In the code:**

```python
# line 22
    ctypes.windll.shcore.SetProcessDpiAwareness(2)  # real pixels on high-DPI screens

# line 80
        region = (user32.GetSystemMetrics(76), user32.GetSystemMetrics(77),
                  user32.GetSystemMetrics(78), user32.GetSystemMetrics(79))
```

*Full explanation with example and common mistakes: [[06 - Concepts/Screen coordinates and DPI|Screen coordinates and DPI]].*

### 9. os and os.path (files and folders)

**What it is.** The `os` module talks to the operating system about files, folders and processes. `os.path` builds and checks file paths. The project uses it to create folders, walk through a folder tree, open a file with its default program, test whether a path exists, expand `~` to your user folder, and remove temporary files.

**How this file uses it.** Functions used in this file: `os.path.join`, `os.remove`, `os.rmdir`.

| Function | What it does |
|---|---|
| `os.path.join` | Joins path parts with the correct separator. |
| `os.remove` | Deletes a file permanently (used only for the project's own temporary files). |
| `os.rmdir` | Deletes an empty folder. |

**In the code:**

```python
# line 88
    png, ps1 = os.path.join(folder, "shot.png"), os.path.join(folder, "ocr.ps1")

# line 100
                os.remove(p)

# line 104
            os.rmdir(folder)
```

*Full explanation with example and common mistakes: [[06 - Concepts/os module and paths|os module and paths]].*

### 10. try / except / finally

**What it is.** `try` runs code that might fail. `except` catches a failure, and `finally` is a block that runs **no matter what** - whether the code succeeded, failed or returned early. This project relies on `finally` for one important promise: *whatever you pressed, you let go*. A key, a mouse button, a clipboard, a temporary file or a browser connection is always released, even if an error happens in the middle.

**How this file uses it.** The `try ... finally` blocks below make sure something is always put back or cleaned up - a pressed key or button, a clipboard, a temporary file, a debugging session - even when an error happens in the middle.

```python
# line 92
    try:
        run = subprocess.run(
            ["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", ps1, png, lang or ""],
            capture_output=True, timeout=60,
        )
    finally:
        for p in (png, ps1):
            try:
                os.remove(p)
            except OSError:
                pass
    ...
```

*Full explanation with example and common mistakes: [[06 - Concepts/try except finally|try except finally]].*

### 11. Input validation

**What it is.** *Check first, act second.* Before a function presses a key, moves the cursor, deletes a file or starts a program, it checks that every argument makes sense. A wrong command then stops with a clear error message instead of doing something half-way or something unwanted. The checks use `isinstance(...)` and `raise TypeError(...)` / `raise ValueError(...)`.

**How this file uses it.** Before anything is done, the file checks its arguments and raises a clear error for a wrong one. The errors it can raise by itself are listed below.

- line 69: `TypeError` - region must be (x, y, width, height), got ...
- line 71: `ValueError` - region width and height must be above 0, got ...
- line 77: `ValueError` - scale must be a number above 0, got ...
- line 108: `RuntimeError` - No OCR language installed. Add one in Windows Settings &gt; Language.
- line 110: `RuntimeError` - OCR failed: 
- line 145: `ValueError` - text to find is empty

*Full explanation with example and common mistakes: [[06 - Concepts/Input validation|Input validation]].*

### 12. The standalone file and its demo guard

**What it is.** Every project file ends with `if __name__ == "__main__":` followed by a small demo. Python sets the special name `__name__` to `"__main__"` only when the file is **run directly** (`python click.py`). When another program loads the file, `__name__` is the module's name and the block is skipped. So one file can be both a **library** (other code calls its functions) and a **runnable demo**.

**How this file uses it.** The file ends with a demo that runs only when you start the file directly. Because the file imports no other project file, it works alone.

```python
# line 179
if __name__ == "__main__":
    word = "File"
    print("Looking for %r on screen..." % word)
    print("found at:", find_text(word))
```

*Full explanation with example and common mistakes: [[06 - Concepts/Standalone file and demo guard|Standalone file and demo guard]].*

<!-- concepts:end -->

## Windows API and libraries used
- **Windows functions called** (through Python's built-in `ctypes`): `GetSystemMetrics`, `SetProcessDpiAwareness`
- **Third-party libraries:** `PIL`
- **Programs it runs:** Windows PowerShell
- No network call is made by the code in this file.

## Errors it handles
Empty or non-text search text raises ValueError; OCR problems raise RuntimeError; a text that is not on screen returns None (not an error).

## How to call it
```python
x, y = pc.screen.find_text('Send')
pc.mouse.click(x, y)
```

Names in [[04 - pc_control/pc_control|pc_control.py]]:

| Direct call | Guarded call with logging | Function in this file |
|---|---|---|
| `pc.screen.find_text(...)` | `pc.run("screen.find_text", ...)` | `find_text()` |
| `pc.screen.find_all_text(...)` | `pc.run("screen.find_all_text", ...)` | `find_all_text()` |

## Run this file alone
```powershell
cd screen
python find_text.py
```
Most demos wait 3 seconds first, so you can click into a text box; the demo then uses the real mouse, keyboard or screen.

## Core code
```python
def find_all_text(text, region=None, case_sensitive=False, lang=None, scale=1):
    if not isinstance(text, str) or not text.strip():
        raise ValueError("text to find is empty")
    fold = (lambda s: s) if case_sensitive else (lambda s: s.lower())
    needle = fold(text.strip())
    matches = []
    for line in read_text(region=region, lang=lang, scale=scale)["lines"]:
        words = line["words"]
        for i in range(len(words)):
            for j in range(i, len(words)):
                joined = fold(" ".join(w["text"] for w in words[i:j + 1]))
                if needle not in joined:
                    continue
                rest = fold(" ".join(w["text"] for w in words[i + 1:j + 1]))
                if needle not in rest:  # this span really starts at word i
                    span = words[i:j + 1]
                    left = min(w["x"] for w in span)
                    top = min(w["y"] for w in span)
                    right = max(w["x"] + w["width"] for w in span)
                    bottom = max(w["y"] + w["height"] for w in span)
                    matches.append({
                        "text": " ".join(w["text"] for w in span),
                        "x": (left + right) // 2, "y": (top + bottom) // 2,
                        "left": left, "top": top,
                        "width": right - left, "height": bottom - top,
                    })
                break
    return matches

def find_text(text, region=None, case_sensitive=False, lang=None, scale=1):
    found = find_all_text(text, region, case_sensitive, lang, scale)
    return (found[0]["x"], found[0]["y"]) if found else None
```

> [!example]- Full code of find_text.py (182 lines)
> ```python
> """find_text.py - find a word or phrase on the screen and return where it is.
>
> Standalone file. Run it with:  python find_text.py
> Fully offline: uses the OCR engine built into Windows 10/11 (no install, no internet).
>
> find_text("Send")                      -> (x, y) centre of the first match, or None
> find_text("Send", region=(x, y, w, h)) -> search only inside that rectangle
> find_all_text("Send")                  -> every match as a list of dicts
>                                           {'text', 'x', 'y', 'left', 'top', 'width', 'height'}
> x, y are SCREEN pixels, ready for click(x, y).
> Matching ignores upper/lower case unless case_sensitive=True. A phrase can have several words.
> """
> import ctypes
> import os
> import subprocess
> import tempfile
>
> from PIL import ImageGrab
>
> user32 = ctypes.windll.user32
> try:
>     ctypes.windll.shcore.SetProcessDpiAwareness(2)  # real pixels on high-DPI screens
> except Exception:
>     pass
>
> OCR_SCRIPT = r"""
> param([string]$Path, [string]$Lang)
> [Console]::OutputEncoding = [System.Text.Encoding]::UTF8
> Add-Type -AssemblyName System.Runtime.WindowsRuntime
> $asTask = ([System.WindowsRuntimeSystemExtensions].GetMethods() | Where-Object {
>     $_.Name -eq 'AsTask' -and $_.GetParameters().Count -eq 1 -and
>     $_.GetParameters()[0].ParameterType.Name -eq 'IAsyncOperation`1' })[0]
> function Await($op, $type) {
>     $task = $asTask.MakeGenericMethod($type).Invoke($null, @($op))
>     $task.Wait(-1) | Out-Null
>     $task.Result
> }
> [void][Windows.Storage.StorageFile,Windows.Storage,ContentType=WindowsRuntime]
> [void][Windows.Media.Ocr.OcrEngine,Windows.Foundation.UniversalApiContract,ContentType=WindowsRuntime]
> [void][Windows.Graphics.Imaging.BitmapDecoder,Windows.Graphics.Imaging,ContentType=WindowsRuntime]
> if ($Lang) {
>     $engine = [Windows.Media.Ocr.OcrEngine]::TryCreateFromLanguage([Windows.Globalization.Language]::new($Lang))
> } else {
>     $engine = [Windows.Media.Ocr.OcrEngine]::TryCreateFromUserProfileLanguages()
> }
> if (-not $engine) { [Console]::Error.WriteLine('NO_OCR_LANGUAGE'); exit 2 }
> $file = Await ([Windows.Storage.StorageFile]::GetFileFromPathAsync($Path)) ([Windows.Storage.StorageFile])
> $stream = Await ($file.OpenAsync([Windows.Storage.FileAccessMode]::Read)) ([Windows.Storage.Streams.IRandomAccessStream])
> $decoder = Await ([Windows.Graphics.Imaging.BitmapDecoder]::CreateAsync($stream)) ([Windows.Graphics.Imaging.BitmapDecoder])
> $bitmap = Await ($decoder.GetSoftwareBitmapAsync()) ([Windows.Graphics.Imaging.SoftwareBitmap])
> $result = Await ($engine.RecognizeAsync($bitmap)) ([Windows.Media.Ocr.OcrResult])
> $i = 0
> foreach ($line in $result.Lines) {
>     foreach ($w in $line.Words) {
>         $r = $w.BoundingRect
>         Write-Output ("{0}`t{1}`t{2}`t{3}`t{4}`t{5}" -f $i, $w.Text, [int]$r.X, [int]$r.Y, [int]$r.Width, [int]$r.Height)
>     }
>     $i++
> }
> """
>
>
>
> def check_region(region):
>     if region is None:
>         return
>     if (not isinstance(region, (tuple, list)) or len(region) != 4
>             or not all(isinstance(v, (int, float)) and not isinstance(v, bool) for v in region)):
>         raise TypeError("region must be (x, y, width, height), got %r" % (region,))
>     if region[2] <= 0 or region[3] <= 0:
>         raise ValueError("region width and height must be above 0, got %r" % (region,))
>
>
> def read_text(region=None, lang=None, scale=1):
>     """OCR the screen. `scale` > 1 enlarges the picture first (helps with tiny text)."""
>     if isinstance(scale, bool) or not isinstance(scale, (int, float)) or scale <= 0:
>         raise ValueError("scale must be a number above 0, got %r" % (scale,))
>     check_region(region)
>     if region is None:
>         region = (user32.GetSystemMetrics(76), user32.GetSystemMetrics(77),
>                   user32.GetSystemMetrics(78), user32.GetSystemMetrics(79))
>     rx, ry, rw, rh = region
>     image = ImageGrab.grab(bbox=(rx, ry, rx + rw, ry + rh), all_screens=True).convert("RGB")
>     if scale != 1:
>         image = image.resize((int(rw * scale), int(rh * scale)))
>
>     folder = tempfile.mkdtemp()
>     png, ps1 = os.path.join(folder, "shot.png"), os.path.join(folder, "ocr.ps1")
>     image.save(png)
>     with open(ps1, "w", encoding="utf-8-sig") as f:
>         f.write(OCR_SCRIPT)
>     try:
>         run = subprocess.run(
>             ["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", ps1, png, lang or ""],
>             capture_output=True, timeout=60,
>         )
>     finally:
>         for p in (png, ps1):
>             try:
>                 os.remove(p)
>             except OSError:
>                 pass
>         try:
>             os.rmdir(folder)
>         except OSError:
>             pass
>     if run.returncode == 2:
>         raise RuntimeError("No OCR language installed. Add one in Windows Settings > Language.")
>     if run.returncode != 0:
>         raise RuntimeError("OCR failed: " + run.stderr.decode("utf-8", "replace")[:300])
>
>     lines = {}
>     for row in run.stdout.decode("utf-8", "replace").splitlines():
>         parts = row.split("\t")
>         if len(parts) != 6:
>             continue
>         idx, text, x, y, w, h = parts
>         word = {
>             "text": text,
>             "x": rx + round(int(x) / scale), "y": ry + round(int(y) / scale),
>             "width": round(int(w) / scale), "height": round(int(h) / scale),
>         }
>         lines.setdefault(int(idx), []).append(word)
>
>     out = []
>     for idx in sorted(lines):
>         words = lines[idx]
>         left = min(w["x"] for w in words)
>         top = min(w["y"] for w in words)
>         right = max(w["x"] + w["width"] for w in words)
>         bottom = max(w["y"] + w["height"] for w in words)
>         out.append({
>             "text": " ".join(w["text"] for w in words),
>             "x": left, "y": top, "width": right - left, "height": bottom - top,
>             "words": words,
>         })
>     return {"text": "\n".join(l["text"] for l in out), "lines": out}
>
>
>
>
> def find_all_text(text, region=None, case_sensitive=False, lang=None, scale=1):
>     """Return every place `text` appears on screen (top to bottom)."""
>     if not isinstance(text, str) or not text.strip():
>         raise ValueError("text to find is empty")
>     fold = (lambda s: s) if case_sensitive else (lambda s: s.lower())
>     needle = fold(text.strip())
>     matches = []
>     for line in read_text(region=region, lang=lang, scale=scale)["lines"]:
>         words = line["words"]
>         for i in range(len(words)):
>             for j in range(i, len(words)):
>                 joined = fold(" ".join(w["text"] for w in words[i:j + 1]))
>                 if needle not in joined:
>                     continue
>                 rest = fold(" ".join(w["text"] for w in words[i + 1:j + 1]))
>                 if needle not in rest:  # this span really starts at word i
>                     span = words[i:j + 1]
>                     left = min(w["x"] for w in span)
>                     top = min(w["y"] for w in span)
>                     right = max(w["x"] + w["width"] for w in span)
>                     bottom = max(w["y"] + w["height"] for w in span)
>                     matches.append({
>                         "text": " ".join(w["text"] for w in span),
>                         "x": (left + right) // 2, "y": (top + bottom) // 2,
>                         "left": left, "top": top,
>                         "width": right - left, "height": bottom - top,
>                     })
>                 break
>     return matches
>
>
> def find_text(text, region=None, case_sensitive=False, lang=None, scale=1):
>     """Return (x, y) of the centre of the first match, or None if not found."""
>     found = find_all_text(text, region, case_sensitive, lang, scale)
>     return (found[0]["x"], found[0]["y"]) if found else None
>
>
> if __name__ == "__main__":
>     word = "File"
>     print("Looking for %r on screen..." % word)
>     print("found at:", find_text(word))
> ```

## Tests
Checked by [[tests/test_screen|test_screen.py]], [[tests/test_pc_control|test_pc_control.py]]. See [[02 - Overview/Tests overview]].

## Related
- [[screen/read_text]] - the OCR it is built on
- [[mouse/click]] - click the returned point
- [[screen/wait_for_text]] - wait until it appears
- Same folder: [[screen/get_screen_size]], [[screen/screenshot]], [[screen/get_pixel_color]], [[screen/read_text]], [[screen/find_image]], [[screen/wait_for_text]], [[screen/wait_for_image]]
- Folder overview: [[03 - Folder overviews/Folder - screen]] · Home: [[00 - MAIN INFO]]
