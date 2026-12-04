---
title: "subprocess"
aliases:
  - "subprocess"
type: "concept"
kind: "Python standard library"
used-in-files: 20
tags:
  - "voice-pc-assistant"
  - "concept"
---
# subprocess

> `subprocess` is the Python module for starting another program from your own program.

*Python standard library* · used by **20** files of this project · [[06 - Concepts/Concepts index|all concepts]] · Home: [[00 - MAIN INFO]]

## What it is
`subprocess` is the Python module for starting another program from your own program. Python launches the other program as a separate *process*, can wait for it to finish, and can collect what it printed (its *standard output*), what it complained about (its *standard error*) and a number saying how it ended (its *exit code*). It is how a Python file can use tools that Python itself does not have, such as Windows PowerShell or `shutdown.exe`.

**Process.** Every running program is a process. When you double-click Notepad, Windows creates a process. `subprocess` lets Python ask Windows to create a new process too, and then talk to it.

**Two main tools.** `subprocess.run(...)` starts the program and *waits* until it ends, then hands back a result object with `.stdout`, `.stderr` and `.returncode`. `subprocess.Popen(...)` starts the program and returns *immediately* without waiting - used when the program should keep running on its own (for example a browser).

**Why a list and not one long string.** The project always passes the command as a *list* such as `["powershell", "-NoProfile", "-Command", text]`. Each item is one argument, so spaces and quotes inside an item can never be mixed up with the next argument. The project never uses `shell=True`, which would hand the text to a shell that re-interprets it.

**Bytes versus text.** What the other program prints arrives as *bytes*. The code either decodes it itself (`.decode("utf-8", "replace")`, where `replace` means a bad byte becomes a placeholder instead of crashing) or asks Python to do it with `text=True`.

**Timeouts and exit codes.** `timeout=60` means: if the program has not finished after 60 seconds, stop waiting and raise `TimeoutExpired`. An exit code of `0` normally means success; `check=True` turns any other code into a `CalledProcessError`.

## How it fits together
```mermaid
flowchart LR
    A["Your Python file"] -->|"subprocess.run([...])"| B["New process: powershell.exe"]
    B -->|"prints text to stdout"| A
    B -->|"exit code"| A
```

## A small example
```python
import subprocess

result = subprocess.run(
    ["python", "-c", "print(2 + 3)"],   # the program and its arguments, as a list
    capture_output=True,                # collect stdout and stderr instead of printing them
    timeout=10,                         # never wait longer than 10 seconds
)
print(result.returncode)                # 0  -> it ended normally
print(result.stdout.decode().strip())   # 5  -> what the program printed
```

## Key things to know
| Name | Meaning |
|---|---|
| `subprocess.run(args, ...)` | Start a program, wait for it, return a result object. |
| `subprocess.Popen(args, ...)` | Start a program and do NOT wait. |
| `capture_output=True` | Collect stdout and stderr in memory (otherwise the program prints straight to the console). |
| `text=True` | Decode the collected output to text automatically (the project mostly decodes by hand). |
| `timeout=N` | Give up after N seconds and raise `subprocess.TimeoutExpired`. |
| `check=True` | Raise `subprocess.CalledProcessError` if the exit code is not 0. |
| `.stdout` / `.stderr` / `.returncode` | The program's output, its error output, and its exit code. |

## Common mistakes and limits
- The program may not exist: Python then raises `FileNotFoundError` (a kind of `OSError`).
- Starting a program costs time (PowerShell takes a fraction of a second to start), so it is used only when no direct Python or Windows call can do the job.
- Output encoding: a Windows console may use a different text encoding than UTF-8, so the project asks PowerShell to print UTF-8 explicitly.
- Never build the command by gluing user text into one string; always pass a list.

## How this project uses it
| File | How it uses it |
|---|---|
| [[apps/find_app\|find_app.py]] | Contains its own copy of `scan_apps()`, so it can work alone. |
| [[apps/launch\|launch.py]] | Uses `subprocess` twice. First, a copy of `scan_apps()` runs PowerShell (`subprocess.run`, `capture_output=True`, `timeout=60`) to read the installed apps. |
| [[apps/scan_apps\|scan_apps.py]] | This is the heart of the file. Python cannot read the list of Start menu apps by itself, but Windows PowerShell can (`Get-StartApps`). |
| [[browser/start_browser\|start_browser.py]] | `subprocess.Popen([...])` starts the browser (Chrome, Edge or Brave) with the flags `--remote-debugging-port=9222`, `--user-data-dir=<profile folder>`, `--no-first-run`, `--no-default-browser-check` and `--disable-sync`, followed by the ... |
| [[05 - Other files and folders/hello.py\|hello.py]] | `subprocess.run([bat_path], shell=True)` runs the batch file `open_yt.bat` that the script just wrote. |
| [[screen/find_text\|find_text.py]] | Carries its own copy of the OCR reader: `subprocess.run(["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", ps1, png, lang or ""], capture_output=True, timeout=60)` starts PowerShell with the OCR script on a temporary ... |
| [[screen/read_text\|read_text.py]] | Runs the Windows OCR engine through PowerShell: `subprocess.run(["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", ps1, png, lang or ""], capture_output=True, timeout=60)`. |
| [[screen/wait_for_text\|wait_for_text.py]] | Carries its own copy of the OCR reader, so each check inside the waiting loop runs `subprocess.run(["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", ps1, png, lang or ""], capture_output=True, timeout=60)`. |
| [[system/bluetooth_control\|bluetooth_control.py]] | `_radio(kind, action)` runs a temporary PowerShell script with `subprocess.run(["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", ps1, kind, action], capture_output=True, text=True, timeout=60)`. |
| [[system/brightness_control\|brightness_control.py]] | The helper `_powershell(command)` runs `subprocess.run(["powershell", "-NoProfile", "-Command", command], capture_output=True, text=True, timeout=30)`. |
| [[system/restart_pc\|restart_pc.py]] | `subprocess.run(["shutdown", "/r", "/t", str(int(delay))], check=True)` schedules a restart with `shutdown.exe` (`/r` = restart). |
| [[system/shutdown_pc\|shutdown_pc.py]] | `subprocess.run(["shutdown", "/s", "/t", str(int(delay))], check=True)` starts Windows' own `shutdown.exe` to schedule a shutdown. |
| [[system/wifi_control\|wifi_control.py]] | `_radio(kind, action)` runs a temporary PowerShell script with `subprocess.run(["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", ps1, kind, action], capture_output=True, text=True, timeout=60)`. |
| [[tests/conftest\|conftest.py]] | The `tk_app` fixture starts a small test window in its own process: `subprocess.Popen([sys.executable, "-c", code])`, where `sys.executable` is the running Python and `code` is a few lines that open a window. |
| [[tests/test_apps\|test_apps.py]] | Two uses. (1) Tests of `kill` start harmless long-running programs with `subprocess.Popen(["ping", "-n", "60", "127.0.0.1"])` and check they are ended. |
| [[tests/test_clipboard\|test_clipboard.py]] | One test puts a \*picture\* (not text) on the clipboard by running a short PowerShell command with `subprocess.run`, then checks that `get_clipboard()` returns `''` for it. |
| [[tests/test_pc_control\|test_pc_control.py]] | Starts a fresh Python with `subprocess.run([sys.executable, "-B", "-c", code], capture_output=True, text=True, timeout=60)` to prove that importing `pc_control` is fast and loads no project file - which can only be measured in a brand-new ... |
| [[tests/test_system\|test_system.py]] | Replaces `subprocess.run` with a recorder (`monkeypatch`) so the tests can check the exact command that shutdown, restart, brightness and the radios would send - for example `["shutdown", "/s", "/t", "60"]` - without anything really ... |
| [[tests/test_ui_control\|test_ui_control.py]] | Starts a real Windows Forms test window by running a PowerShell script: `subprocess.Popen(["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", script])`. |
| [[tests/test_window\|test_window.py]] | Starts separate Python processes with a `tkinter` window (`subprocess.Popen([sys.executable, "-c", code])`), including one that opens its window after a delay, to test `wait_for_window`. |

## Related concepts
[[06 - Concepts/Windows PowerShell|Windows PowerShell]] · [[06 - Concepts/try except finally|try / except / finally]] · [[06 - Concepts/Input validation|Input validation]]

## Where to learn more
Python documentation: the `subprocess` module. (Search for that name; the official documentation is the reference.)
