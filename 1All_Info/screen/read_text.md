---
title: "read_text.py"
aliases:
  - "read_text.py"
  - "read_text"
type: "code-file"
project-folder: "screen"
path: "screen/read_text.py"
source: "C:\\Users\\samir\\OneDrive\\Desktop\\BBT\\Voice-Controlled PC Assistant\\screen\\read_text.py"
lines: 145
functions:
  - "check_region"
  - "read_text"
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
# read_text.py

> OCR: reads the text on the screen and tells where every word is.

Part of [[03 - Folder overviews/Folder - screen|the screen folder]] · Project path `screen/read_text.py` · Python 3.11 · 145 lines · **standalone file**: it imports no other project file.

## What it does
OCR: reads the text on the screen and tells where every word is.

## Functions
| Function | Signature | Meaning |
|---|---|---|
| `read_text` | `read_text(region=None, lang=None, scale=1)` | {'text', 'lines': [...]} with word boxes. |

## How it works
The region is captured, saved to a temporary PNG and read by the Windows OCR engine (Windows.Media.Ocr), which is called through a small temporary PowerShell script. The engine returns each word with its rectangle; the code groups the words by line, converts all positions back to screen pixels (adding the region's origin and undoing `scale`) and removes the temporary files. `scale` above 1 enlarges the picture first, which helps with tiny text. The language comes from your Windows language list (English works now); `lang` can choose another installed one.

<!-- concepts:start -->
## Concepts explained

> [!info] What this section is
> It explains, in plain language, every tool, library and Windows idea this file relies on. For each one you get **what it is**, then **exactly how this file uses it**, with the real lines of code. Longer versions with examples and common mistakes are in the concept notes (folder `06 - Concepts`).

**In this file:** [[06 - Concepts/subprocess|subprocess]] · [[06 - Concepts/Windows PowerShell|Windows PowerShell]] · [[06 - Concepts/OCR (Windows built-in)|OCR with the Windows built-in engine]] · [[06 - Concepts/Pillow|Pillow (images and screenshots)]] · [[06 - Concepts/tempfile|tempfile (temporary folders)]] · [[06 - Concepts/Windows API|The Windows API (user32, kernel32, gdi32 ...)]] · [[06 - Concepts/ctypes|ctypes (calling Windows from Python)]] · [[06 - Concepts/Screen coordinates and DPI|Screen coordinates and display scaling (DPI)]] · [[06 - Concepts/os module and paths|os and os.path (files and folders)]] · [[06 - Concepts/try except finally|try / except / finally]] · [[06 - Concepts/Input validation|Input validation]] · [[06 - Concepts/Standalone file and demo guard|The standalone file and its demo guard]]

### 1. subprocess

**What it is.** `subprocess` is the Python module for starting another program from your own program. Python launches the other program as a separate *process*, can wait for it to finish, and can collect what it printed (its *standard output*), what it complained about (its *standard error*) and a number saying how it ended (its *exit code*). It is how a Python file can use tools that Python itself does not have, such as Windows PowerShell or `shutdown.exe`.

**How this file uses it.** Runs the Windows OCR engine through PowerShell: `subprocess.run(["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", ps1, png, lang or ""], capture_output=True, timeout=60)`. The script file `ps1` and the screenshot `png` were just written to a temporary folder; `png` and the language are passed as arguments to the script. The exit code matters: `2` means *no OCR language installed* (`RuntimeError`); any other non-zero code means the engine failed. The printed lines (word, x, y, width, height) are decoded from UTF-8 bytes and parsed.

**The call on line 95, explained** (`subprocess.run`):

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

**How this file uses it.** The `OCR_SCRIPT` text is written to a temporary `ps1` file (with a UTF-8 byte-order mark, so PowerShell reads it as UTF-8) and run with `-File`. It loads the Windows Runtime types, converts asynchronous calls with `AsTask`, opens the PNG with `BitmapDecoder`, runs `OcrEngine.RecognizeAsync` and prints one line per word: line number, text, x, y, width, height separated by TABs. `-ExecutionPolicy Bypass` lets this temporary script run without changing any setting of the PC.

**In the code:**

```python
# line 41
[void][Windows.Media.Ocr.OcrEngine,Windows.Foundation.UniversalApiContract,ContentType=WindowsRuntime]

# line 44
    $engine = [Windows.Media.Ocr.OcrEngine]::TryCreateFromLanguage([Windows.Globalization.Language]::new($Lang))

# line 46
    $engine = [Windows.Media.Ocr.OcrEngine]::TryCreateFromUserProfileLanguages()
```

*Full explanation with example and common mistakes: [[06 - Concepts/Windows PowerShell|Windows PowerShell]].*

### 3. OCR with the Windows built-in engine

**What it is.** OCR (optical character recognition) means reading text from a picture. Windows 10/11 contains its own OCR engine, `Windows.Media.Ocr.OcrEngine`, which works fully **offline**. The project takes a screenshot, saves it as a PNG in a temporary folder, runs a small PowerShell script that decodes the PNG and gives it to the engine, and gets back every word with its position. Python then converts those positions to real screen pixels, so `find_text` can return a point you can click.

**How this file uses it.** This is the complete OCR pipeline: screenshot (Pillow) -> temporary PNG -> PowerShell script -> `OcrEngine` -> words with rectangles -> Python groups them into lines and converts positions to screen pixels (adds the region's origin, undoes `scale`). The result is `{'text': ..., 'lines': [{'text', 'x', 'y', 'width', 'height', 'words': [...]}]}`.

**In the code:**

```python
# line 41
[void][Windows.Media.Ocr.OcrEngine,Windows.Foundation.UniversalApiContract,ContentType=WindowsRuntime]

# line 42
[void][Windows.Graphics.Imaging.BitmapDecoder,Windows.Graphics.Imaging,ContentType=WindowsRuntime]

# line 44
    $engine = [Windows.Media.Ocr.OcrEngine]::TryCreateFromLanguage([Windows.Globalization.Language]::new($Lang))
```

*Full explanation with example and common mistakes: [[06 - Concepts/OCR (Windows built-in)|OCR (Windows built-in)]].*

### 4. Pillow (images and screenshots)

**What it is.** Pillow is the Python imaging library (imported as `PIL`). `ImageGrab.grab(bbox)` copies the pixels of a rectangle from the screen into an *image object*. That object can be converted (`.convert("RGB")`), resized, saved to a file (the format follows the file extension: `.png`, `.jpg`) or handed to other tools such as OpenCV. All screenshot and OCR features start here.

**How this file uses it.** Takes the screenshot for OCR with `ImageGrab.grab(...).convert("RGB")`, optionally enlarges it with `resize` when `scale` is not 1, and saves it as a PNG in a temporary folder.

**In the code:**

```python
# line 20
from PIL import ImageGrab

# line 85
    image = ImageGrab.grab(bbox=(rx, ry, rx + rw, ry + rh), all_screens=True).convert("RGB")

# line 87
        image = image.resize((int(rw * scale), int(rh * scale)))

# line 91
    image.save(png)
```

*Full explanation with example and common mistakes: [[06 - Concepts/Pillow|Pillow]].*

### 5. tempfile (temporary folders)

**What it is.** `tempfile.mkdtemp()` creates a brand-new, uniquely named empty folder in Windows' temporary area and returns its path. The project uses it when a helper needs a place for short-lived files - the screenshot that OCR reads, or the PowerShell script file - and then deletes those files and the folder again in a `finally` block.

**How this file uses it.** `folder = tempfile.mkdtemp()` creates a unique empty folder. Inside it go `shot.png` (the screenshot) and `ocr.ps1` (the OCR script). The `finally` block deletes both files and the folder, even if OCR fails.

**In the code:**

```python
# line 89
    folder = tempfile.mkdtemp()

# line 106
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
# line 22
user32 = ctypes.windll.user32

# line 24
    ctypes.windll.shcore.SetProcessDpiAwareness(2)  # real pixels on high-DPI screens
```

*Full explanation with example and common mistakes: [[06 - Concepts/ctypes|ctypes]].*

### 8. Screen coordinates and display scaling (DPI)

**What it is.** Positions on the screen are counted in **pixels** from the top-left corner: x grows to the right, y grows **down**. On a PC with display scaling (for example 125 %), Windows can lie to a program and report "scaled" coordinates. The files in this project therefore call `SetProcessDpiAwareness(2)` first, which tells Windows: *give me the real pixels*. After that, every number from `GetSystemMetrics`, `GetCursorPos`, `GetWindowRect` or a screenshot refers to the same real pixel grid.

**How this file uses it.** At load time it calls `SetProcessDpiAwareness(2)` (inside `try/except`, because it can only be set once), so every position it reads or uses is a real pixel. `GetSystemMetrics` gives the size or position of the screen (0 and 1: main screen width and height; 76-79: the whole multi-monitor desktop).

**In the code:**

```python
# line 24
    ctypes.windll.shcore.SetProcessDpiAwareness(2)  # real pixels on high-DPI screens

# line 82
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
# line 90
    png, ps1 = os.path.join(folder, "shot.png"), os.path.join(folder, "ocr.ps1")

# line 102
                os.remove(p)

# line 106
            os.rmdir(folder)
```

*Full explanation with example and common mistakes: [[06 - Concepts/os module and paths|os module and paths]].*

### 10. try / except / finally

**What it is.** `try` runs code that might fail. `except` catches a failure, and `finally` is a block that runs **no matter what** - whether the code succeeded, failed or returned early. This project relies on `finally` for one important promise: *whatever you pressed, you let go*. A key, a mouse button, a clipboard, a temporary file or a browser connection is always released, even if an error happens in the middle.

**How this file uses it.** The `try ... finally` blocks below make sure something is always put back or cleaned up - a pressed key or button, a clipboard, a temporary file, a debugging session - even when an error happens in the middle.

```python
# line 94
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

- line 71: `TypeError` - region must be (x, y, width, height), got ...
- line 73: `ValueError` - region width and height must be above 0, got ...
- line 79: `ValueError` - scale must be a number above 0, got ...
- line 110: `RuntimeError` - No OCR language installed. Add one in Windows Settings &gt; Language.
- line 112: `RuntimeError` - OCR failed: 

*Full explanation with example and common mistakes: [[06 - Concepts/Input validation|Input validation]].*

### 12. The standalone file and its demo guard

**What it is.** Every project file ends with `if __name__ == "__main__":` followed by a small demo. Python sets the special name `__name__` to `"__main__"` only when the file is **run directly** (`python click.py`). When another program loads the file, `__name__` is the module's name and the block is skipped. So one file can be both a **library** (other code calls its functions) and a **runnable demo**.

**How this file uses it.** The file ends with a demo that runs only when you start the file directly. Because the file imports no other project file, it works alone.

```python
# line 142
if __name__ == "__main__":
    result = read_text()
    print(result["text"][:1500])
    print("---", len(result["lines"]), "lines found")
```

*Full explanation with example and common mistakes: [[06 - Concepts/Standalone file and demo guard|Standalone file and demo guard]].*

<!-- concepts:end -->

## Windows API and libraries used
- **Windows functions called** (through Python's built-in `ctypes`): `GetSystemMetrics`, `SetProcessDpiAwareness`
- **Third-party libraries:** `PIL`
- **Programs it runs:** Windows PowerShell
- No network call is made by the code in this file.

## Errors it handles
No OCR language installed or a failing engine raises RuntimeError; a bad region raises TypeError or ValueError; scale of 0, negative or non-numeric raises ValueError. Text in a language without an installed pack (for example Hindi) is not read but does not crash.

## How to call it
```python
r = pc.screen.read_text(region=(0, 0, 800, 600))
print(r['text'])
for w in r['lines'][0]['words']:
    print(w['text'], w['x'], w['y'])
```

Names in [[04 - pc_control/pc_control|pc_control.py]]:

| Direct call | Guarded call with logging | Function in this file |
|---|---|---|
| `pc.screen.read_text(...)` | `pc.run("screen.read_text", ...)` | `read_text()` |

## Run this file alone
```powershell
cd screen
python read_text.py
```
Most demos wait 3 seconds first, so you can click into a text box; the demo then uses the real mouse, keyboard or screen.

## Core code
```python
def read_text(region=None, lang=None, scale=1):
    if isinstance(scale, bool) or not isinstance(scale, (int, float)) or scale <= 0:
        raise ValueError("scale must be a number above 0, got %r" % (scale,))
    check_region(region)
    if region is None:
        region = (user32.GetSystemMetrics(76), user32.GetSystemMetrics(77),
                  user32.GetSystemMetrics(78), user32.GetSystemMetrics(79))
    rx, ry, rw, rh = region
    image = ImageGrab.grab(bbox=(rx, ry, rx + rw, ry + rh), all_screens=True).convert("RGB")
    if scale != 1:
        image = image.resize((int(rw * scale), int(rh * scale)))

    folder = tempfile.mkdtemp()
    png, ps1 = os.path.join(folder, "shot.png"), os.path.join(folder, "ocr.ps1")
    image.save(png)
    with open(ps1, "w", encoding="utf-8-sig") as f:
        f.write(OCR_SCRIPT)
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
        try:
            os.rmdir(folder)
        except OSError:
            pass
    if run.returncode == 2:
        raise RuntimeError("No OCR language installed. Add one in Windows Settings > Language.")
    if run.returncode != 0:
        raise RuntimeError("OCR failed: " + run.stderr.decode("utf-8", "replace")[:300])

    lines = {}
    for row in run.stdout.decode("utf-8", "replace").splitlines():
        parts = row.split("\t")
        if len(parts) != 6:
            continue
        idx, text, x, y, w, h = parts
        word = {
            "text": text,
            "x": rx + round(int(x) / scale), "y": ry + round(int(y) / scale),
            "width": round(int(w) / scale), "height": round(int(h) / scale),
        }
        lines.setdefault(int(idx), []).append(word)

    out = []
    # ... (the rest of the code is in the full file below)
```

> [!example]- Full code of read_text.py (145 lines)
> ```python
> """read_text.py - OCR: read the text on the screen, with the position of every word.
>
> Standalone file. Run it with:  python read_text.py
> Fully offline: uses the OCR engine that is built into Windows 10/11 (no install,
> no internet, no API). Needs Pillow (already installed).
> The OCR language is taken from your Windows language list (English works now).
> To add one: Settings > Time & language > Language & region > add a language.
>
> read_text()                              -> whole screen
> read_text(region=(x, y, width, height))  -> only that rectangle
> Returns {'text': 'all text', 'lines': [ {'text', 'x', 'y', 'width', 'height',
>          'words': [ {'text', 'x', 'y', 'width', 'height'}, ... ]}, ... ]}
> x, y are SCREEN pixels of the top-left corner, so they can be used with click().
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
> if __name__ == "__main__":
>     result = read_text()
>     print(result["text"][:1500])
>     print("---", len(result["lines"]), "lines found")
> ```

## Tests
Checked by [[tests/test_screen|test_screen.py]], [[tests/test_pc_control|test_pc_control.py]]. See [[02 - Overview/Tests overview]].

## Related
- [[screen/find_text]] - search the OCR result
- [[screen/wait_for_text]] - wait for text to appear
- Same folder: [[screen/get_screen_size]], [[screen/screenshot]], [[screen/get_pixel_color]], [[screen/find_text]], [[screen/find_image]], [[screen/wait_for_text]], [[screen/wait_for_image]]
- Folder overview: [[03 - Folder overviews/Folder - screen]] · Home: [[00 - MAIN INFO]]
