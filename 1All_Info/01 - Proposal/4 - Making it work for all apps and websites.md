---
title: "Making it work for all apps and websites"
type: "proposal"
order: 4
tags:
  - "voice-pc-assistant"
  - "proposal"
---
# Making it work for all apps and websites

> Part of the project proposal, split from the Complete Project Document. Home: [[00 - MAIN INFO]]

YouTube is only the first example. The engine never has a hard-coded rule for "YouTube"; it resolves any name through four general sources, so a new app or site needs no new code.

| Source | What it covers | How we build it | Example |
|---|---|---|---|
| Running windows and tabs | Anything already open | Read the OS window list and browser tab titles | "Open YouTube" focuses the existing tab |
| Installed app index | Every desktop app | Scan Start Menu, registry, and installed packages at startup, refresh on change | "Open Word" finds WINWORD.EXE |
| Website directory | Any website | Bookmarks, browser history, a built-in list of top sites, and a domain guess (name + .com) | "Open Flipkart" goes to flipkart.com |
| Web search fallback | Anything unknown | Search the name, show the top result, ask the user to confirm | "Open my college portal" |

**How a new name becomes known.** The first time the user corrects the assistant or confirms a result, it saves that name as an alias in a local file. After that, the same command works without any question. Over time the assistant fits the way this one person speaks.

**What is not covered in version 1.** Actions inside apps (for example "play the second video") and apps that block UI automation. These come in later phases.

---
Previous: [[01 - Proposal/3 - Real-world problems and solutions]] · Next: [[01 - Proposal/5 - Architecture and tech stack]]
