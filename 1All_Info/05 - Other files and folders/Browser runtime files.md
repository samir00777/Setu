---
title: "Browser runtime files"
type: "runtime-file"
tags:
  - "voice-pc-assistant"
  - "other-files"
---
# Browser runtime files

> Two items in the `browser/` folder that are **created while the assistant runs** and are not source code.

- **`browser/browser_profile/`** - the profile folder of the assistant's own browser, given to Chrome/Edge/Brave with `--user-data-dir` by [[browser/start_browser]]. It keeps logins (for example WhatsApp Web or Gmail), cookies and settings between runs, and it is separate from your normal browser. It holds your sign-in sessions, so **do not share or copy it**.
- **`browser/active_tab.txt`** - the browser's own id of the tab the assistant works on, written by [[browser/new_tab]] and [[browser/switch_tab]] and read by every browser file, so that clicks and reads keep going to the same tab.

Both can be deleted while the assistant browser is closed; deleting the profile signs you out of those sites in the assistant browser.

Home: [[00 - MAIN INFO]] · All items: [[02 - Overview/Project structure]]
