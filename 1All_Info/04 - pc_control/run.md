---
title: "run"
type: "function"
defined-in: "pc_control.py"
tests:
  - "[[tests/test_pc_control]]"
tags:
  - "voice-pc-assistant"
  - "pc_control"
  - "safety"
---
# run - the guarded way

> `pc.run(action, *args, confirm=True, log=True, **kwargs)` calls any action by its name, asks before dangerous ones, and logs every call.

Defined in [[04 - pc_control/pc_control]]. Tested by [[tests/test_pc_control]].

## What it does, step by step
1. **Find the action.** An unknown name raises `KeyError` with a *did you mean ...* hint (`difflib`).
2. **Ask if needed.** The short name (the part after the dot) is looked up in [[control/safe_mode]]. Dangerous actions ask for a clear *yes* at the console. With nobody to answer, `PermissionError` is raised and **nothing is executed**. `confirm=False` skips the question.
3. **Run it.** The action is called with your arguments.
4. **Log it.** The call, its arguments and its result (or the error, which is then re-raised) are written to `control/logs/actions.log` by [[control/action_log]]. `log=False` skips this.

## Safety levels

| Level | Actions | Behaviour |
|---|---|---|
| dangerous | `close_window`, `delete_file`, `format_disk`, `kill`, `restart_pc`, `shutdown_pc` | always ask (normal and strict mode) |
| medium | `move_file`, `paste_text`, `rename_file`, `send_message`, `set_text`, `type_text`, `write_file` | ask only in strict mode |
| safe | everything else | never ask |

## Direct call versus run()

|  | `pc.files.delete_file(p)` | `pc.run("files.delete_file", p)` |
|---|---|---|
| Asks first | no | yes |
| Logged | no | yes |
| Use for | your own code that already decided | the planner / anything that came from a sentence |

## Core code
```python
def run(action, *args, confirm=True, log=True, **kwargs):
    if action not in ACTIONS:
        close = difflib.get_close_matches(action, ACTIONS, n=3)
        raise KeyError("unknown action %r%s" % (action, ("; did you mean " + ", ".join(close)) if close else ""))
    short = action.split(".")[-1]
    if confirm:
        safe = _module("control", "safe_mode")
        if not safe.confirm_action(short, "Run %s?" % action):
            raise PermissionError("%s was not confirmed" % action)
    try:
        result = ACTIONS[action](*args, **kwargs)
    except Exception as error:
        if log:
            _module("control", "action_log").log_action(action, {"args": args, "kwargs": kwargs}, "ERROR: %s" % error)
        raise
    if log:
        _module("control", "action_log").log_action(action, {"args": args, "kwargs": kwargs}, result)
    return result
```

## Related
- [[control/safe_mode]] · [[control/action_log]] · [[control/kill_switch]]
- Home: [[00 - MAIN INFO]]
