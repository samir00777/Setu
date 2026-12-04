---
title: "Bugs found and fixed"
type: "overview"
tags:
  - "voice-pc-assistant"
  - "overview"
  - "tests"
---
# Bugs found and fixed

> Testing was not only a check at the end; it found real bugs, which were then fixed in the code.

| Area | Problem found | Fix |
|---|---|---|
| [[03 - Folder overviews/Folder - keyboard\|keyboard]] | Typing Hindi or accented text produced the last character repeated. | A run of characters with no key is pasted in one go. |
| [[03 - Folder overviews/Folder - keyboard\|keyboard]] | A character without a key was silently sent as a wrong key (0xFF). | press, hotkey, hold and release now raise ValueError. |
| [[03 - Folder overviews/Folder - window\|window]] | An empty title matched the first window of any program. | Empty titles raise ValueError; titles ignore surrounding spaces. |
| [[03 - Folder overviews/Folder - window\|window]] | focus_window tapped the Alt key, which could swallow the next keystroke. | It now joins the foreground input thread instead. |
| [[03 - Folder overviews/Folder - ui_control\|ui_control]] | Clicking a disabled button reported success and did nothing. | It raises RuntimeError('... is disabled'). |
| [[03 - Folder overviews/Folder - ui_control\|ui_control]] | Checking something that is not a checkbox gave a raw COM error. | A clear RuntimeError names the control. |
| [[03 - Folder overviews/Folder - apps\|apps]] | kill('System') skipped the protected list; a count of 'killed' could include survivors. | The protected check covers names without .exe; the count is of processes really gone. |
| [[03 - Folder overviews/Folder - apps\|apps]] | is_running('explorer.exe') was False and an empty name matched everything. | .exe is ignored; an empty name returns False. |
| [[03 - Folder overviews/Folder - apps\|apps]] | find_app('a') matched every app containing an 'a'. | Names shorter than 3 characters never match by prefix or substring. |
| [[03 - Folder overviews/Folder - apps\|apps]] / [[03 - Folder overviews/Folder - browser\|browser]] | open_url accepted file:, ftp: and other schemes. | Only http and https are allowed. |
| [[03 - Folder overviews/Folder - browser\|browser]] | After new_tab, actions still went to the old tab. | The active tab is remembered by the browser's own tab id. |
| [[03 - Folder overviews/Folder - browser\|browser]] | A timeout of 0 made Playwright wait forever. | 0 is refused, or means 'look once' where that makes sense. |
| [[03 - Folder overviews/Folder - files\|files]] | rename_file('../x') could move a file out of its folder; a bytes path created a stray file. | Plain names only; paths must be text. |
| [[03 - Folder overviews/Folder - system\|system]] | Setting brightness failed with a PowerShell type error. | The WMI call now passes explicitly typed values. |
| [[03 - Folder overviews/Folder - system\|system]] | Two screenshots in one second overwrote each other. | A _1, _2 ... suffix is added. |
| [[03 - Folder overviews/Folder - control\|control]] | Logging from several threads lost about 6% of entries. | A lock around the write. |
| [[03 - Folder overviews/Folder - control\|control]] | retry(times=0) failed with a confusing error; safe_mode crashed with no console. | ValueError before running; no console means No. |
| [[04 - pc_control/open_app\|pc_control]] | Typing a misspelled name of an app that was already open launched a second copy. | open_app also checks for a running window of the resolved app. |

Back to [[02 - Overview/Tests overview]] · Home: [[00 - MAIN INFO]]
