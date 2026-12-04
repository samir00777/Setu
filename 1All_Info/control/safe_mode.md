---
title: "safe_mode.py"
aliases:
  - "safe_mode.py"
  - "safe_mode"
type: "code-file"
project-folder: "control"
path: "control/safe_mode.py"
source: "C:\\Users\\samir\\OneDrive\\Desktop\\BBT\\Voice-Controlled PC Assistant\\control\\safe_mode.py"
lines: 50
functions:
  - "set_safe_mode"
  - "level_of"
  - "confirm_action"
windows-api: []
libraries: []
tested-by:
  - "[[tests/test_control]]"
  - "[[tests/test_pc_control]]"
concepts:
  - "[[06 - Concepts/Input validation]]"
  - "[[06 - Concepts/Standalone file and demo guard]]"
tags:
  - "voice-pc-assistant"
  - "code"
  - "folder/control"
---
# safe_mode.py

> Asks for confirmation before dangerous actions.

Part of [[03 - Folder overviews/Folder - control|the control folder]] · Project path `control/safe_mode.py` · Python 3.11 · 50 lines · **standalone file**: it imports no other project file.

## What it does
Asks for confirmation before dangerous actions.

## Functions
| Function | Signature | Meaning |
|---|---|---|
| `level_of` | `level_of(action)` | 'safe', 'medium' or 'dangerous'. |
| `confirm_action` | `confirm_action(action, question=None)` | True only if the action may run. |
| `set_safe_mode` | `set_safe_mode(mode)` | set_safe_mode('normal' \| 'strict' \| 'off'). |

## How it works
Dangerous: delete_file, shutdown_pc, restart_pc, kill, close_window, format_disk. Medium: send_message, type_text, paste_text, set_text, write_file, move_file, rename_file. Everything else is safe. Safe actions never ask; medium actions ask only in 'strict' mode; dangerous actions ask in 'normal' and 'strict' and need a clear 'y' or 'yes' at the console. In 'off' mode nothing asks. If nobody can answer (no console, end of input, Ctrl+C) the answer is No.

<!-- concepts:start -->
## Concepts explained

> [!info] What this section is
> It explains, in plain language, every tool, library and Windows idea this file relies on. For each one you get **what it is**, then **exactly how this file uses it**, with the real lines of code. Longer versions with examples and common mistakes are in the concept notes (folder `06 - Concepts`).

**In this file:** [[06 - Concepts/Input validation|Input validation]] · [[06 - Concepts/Standalone file and demo guard|The standalone file and its demo guard]]

### 1. Input validation

**What it is.** *Check first, act second.* Before a function presses a key, moves the cursor, deletes a file or starts a program, it checks that every argument makes sense. A wrong command then stops with a clear error message instead of doing something half-way or something unwanted. The checks use `isinstance(...)` and `raise TypeError(...)` / `raise ValueError(...)`.

**How this file uses it.** Before anything is done, the file checks its arguments and raises a clear error for a wrong one. The errors it can raise by itself are listed below.

- line 23: `ValueError` - mode must be 'normal', 'strict' or 'off'

*Full explanation with example and common mistakes: [[06 - Concepts/Input validation|Input validation]].*

### 2. The standalone file and its demo guard

**What it is.** Every project file ends with `if __name__ == "__main__":` followed by a small demo. Python sets the special name `__name__` to `"__main__"` only when the file is **run directly** (`python click.py`). When another program loads the file, `__name__` is the module's name and the block is skipped. So one file can be both a **library** (other code calls its functions) and a **runnable demo**.

**How this file uses it.** The file ends with a demo that runs only when you start the file directly. Because the file imports no other project file, it works alone.

```python
# line 48
if __name__ == "__main__":
    print("level of delete_file:", level_of("delete_file"))
    print("allowed:", confirm_action("delete_file", "Delete report.docx?"))
```

*Full explanation with example and common mistakes: [[06 - Concepts/Standalone file and demo guard|Standalone file and demo guard]].*

<!-- concepts:end -->

## Windows API and libraries used
- Only the Python 3.11 standard library; no Windows API call and no third-party library.
- No network call is made by the code in this file.

## Errors it handles
An invalid mode raises ValueError and the old mode stays.

## How to call it
```python
print(pc.control.level_of('delete_file'))   # 'dangerous'
```

Names in [[04 - pc_control/pc_control|pc_control.py]]:

| Direct call | Guarded call with logging | Function in this file |
|---|---|---|
| `pc.control.set_safe_mode(...)` | `pc.run("control.set_safe_mode", ...)` | `set_safe_mode()` |
| `pc.control.level_of(...)` | `pc.run("control.level_of", ...)` | `level_of()` |
| `pc.control.confirm_action(...)` | `pc.run("control.confirm_action", ...)` | `confirm_action()` |

## Run this file alone
```powershell
cd control
python safe_mode.py
```
Most demos wait 3 seconds first, so you can click into a text box; the demo then uses the real mouse, keyboard or screen.

## Core code
```python
def level_of(action):
    if action in DANGEROUS:
        return "dangerous"
    if action in MEDIUM:
        return "medium"
    return "safe"

def confirm_action(action, question=None):
    level = level_of(action)
    if _mode == "off" or level == "safe" or (level == "medium" and _mode != "strict"):
        return True
    if not sys.stdin or not sys.stdin.isatty():
        return False
    try:
        answer = input("[%s] %s (yes/no): " % (level.upper(), question or "Run %s?" % action))
    except (EOFError, KeyboardInterrupt):
        return False
    return answer.strip().lower() in ("y", "yes")
```

> [!example]- Full code of safe_mode.py (50 lines)
> ```python
> """safe_mode.py - ask for confirmation before dangerous actions.
>
> Standalone file. Run it with:  python safe_mode.py
> level_of("delete_file")                 -> 'safe', 'medium' or 'dangerous'
> confirm_action("delete_file", "Delete report.docx?")   -> True only if the user agrees
>    safe       -> runs without asking
>    medium     -> asks only when safe mode is 'strict'
>    dangerous  -> ALWAYS asks (type yes), unless safe mode is 'off'
> set_safe_mode("normal" | "strict" | "off")
> If nobody can answer (no console), the answer is No.
> """
> import sys
>
> DANGEROUS = {"delete_file", "shutdown_pc", "restart_pc", "kill", "close_window", "format_disk"}
> MEDIUM = {"send_message", "type_text", "paste_text", "set_text", "write_file", "move_file", "rename_file"}
>
> _mode = "normal"
>
>
> def set_safe_mode(mode):
>     global _mode
>     if mode not in ("normal", "strict", "off"):
>         raise ValueError("mode must be 'normal', 'strict' or 'off'")
>     _mode = mode
>
>
> def level_of(action):
>     if action in DANGEROUS:
>         return "dangerous"
>     if action in MEDIUM:
>         return "medium"
>     return "safe"
>
>
> def confirm_action(action, question=None):
>     level = level_of(action)
>     if _mode == "off" or level == "safe" or (level == "medium" and _mode != "strict"):
>         return True
>     if not sys.stdin or not sys.stdin.isatty():
>         return False
>     try:
>         answer = input("[%s] %s (yes/no): " % (level.upper(), question or "Run %s?" % action))
>     except (EOFError, KeyboardInterrupt):
>         return False
>     return answer.strip().lower() in ("y", "yes")
>
>
> if __name__ == "__main__":
>     print("level of delete_file:", level_of("delete_file"))
>     print("allowed:", confirm_action("delete_file", "Delete report.docx?"))
> ```

## Tests
Checked by [[tests/test_control|test_control.py]], [[tests/test_pc_control|test_pc_control.py]]. See [[02 - Overview/Tests overview]].

## Related
- [[04 - pc_control/run]] - run() calls confirm_action
- Same folder: [[control/wait]], [[control/wait_until]], [[control/retry]], [[control/kill_switch]], [[control/action_log]]
- Folder overview: [[03 - Folder overviews/Folder - control]] · Home: [[00 - MAIN INFO]]
