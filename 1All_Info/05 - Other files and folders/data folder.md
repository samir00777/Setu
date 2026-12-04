---
title: "data folder"
type: "folder"
tags:
  - "voice-pc-assistant"
  - "other-files"
---
# data folder

> Your own data for the assistant. Project path `data/`. It is **empty for now**.

## What can go in it
- `websites.json` (optional) - extra site names for [[04 - pc_control/open_app]]. Your entries override the built-in list. A damaged or wrongly shaped file is ignored, never an error.
```json
{
  "my blog": "https://blog.example.com",
  "work mail": "https://mail.example.com"
}
```
- `aliases.json` (planned, not built) - names the user teaches the assistant, such as `vs code` for *Visual Studio Code* (see [[02 - Overview/Known limits and next steps]]).

The path is set by `WEBSITES_FILE` in [[04 - pc_control/pc_control]].

Home: [[00 - MAIN INFO]] · All items: [[02 - Overview/Project structure]]
