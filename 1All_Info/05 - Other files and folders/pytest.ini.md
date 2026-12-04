---
title: "pytest.ini"
type: "config-file"
tags:
  - "voice-pc-assistant"
  - "other-files"
---
# pytest.ini

> Test settings for the whole project. Project path `pytest.ini` (5 lines).

## What each line does
- `addopts = -p no:cacheprovider -p no:faulthandler -q` - no `.pytest_cache` folder is created; a harmless Windows crash-style message that the UI Automation library can print at the end of a run (it appeared during the ui_control tests) is hidden; output is short (`-q`).
- `testpaths = tests` - running `pytest` with no argument looks only in the `tests` folder.
- `markers = real: ...` - declares the marker `real` for tests that touch real windows, apps or the browser, so `pytest -m "not real"` can skip them.

## Full file
```ini
[pytest]
addopts = -p no:cacheprovider -p no:faulthandler -q
testpaths = tests
markers =
    real: touches real windows, apps or the browser on this PC
```

Used by: [[02 - Overview/Tests overview]] · [[02 - Overview/How to run]]

Home: [[00 - MAIN INFO]] · All items: [[02 - Overview/Project structure]]
