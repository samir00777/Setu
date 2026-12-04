---
title: "actions.log"
type: "runtime-file"
tags:
  - "voice-pc-assistant"
  - "other-files"
---
# actions.log

> The action log. Project path `control/logs/actions.log`. Written by [[control/action_log]]; one JSON line per action.

## Format
```json
{"time": "2026-12-01 17:46:35", "action": "add", "details": {"args": [2, 3], "kwargs": {}}, "result": 5}
```

## What it holds now
1 line(s). The entry is the demo of `action_log.py` (`add(2, 3)` giving `5`).
```json
{"time": "2026-12-01 17:46:35", "action": "add", "details": {"args": [2, 3], "kwargs": {}}, "result": 5}
```

`pc.run()` writes here for every call (see [[04 - pc_control/run]]). The tests write to temporary logs instead, so they do not fill this file. Read it with `pc.control.read_log(20)`.

Home: [[00 - MAIN INFO]] · All items: [[02 - Overview/Project structure]]
