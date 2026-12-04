---
title: "Real-world problems and solutions"
type: "proposal"
order: 3
tags:
  - "voice-pc-assistant"
  - "proposal"
---
# Real-world problems and solutions

> Part of the project proposal, split from the Complete Project Document. Home: [[00 - MAIN INFO]]

Each row is a situation that will happen on a real PC when a user says "open YouTube", with the fix we build for it.

| # | Problem (what goes wrong) | Example | Solution |
|---|---|---|---|
| 1 | Speech is misheard | "Open YouTube" heard as "open you tube" or "open YT" | Offline speech model plus a fuzzy-match step and an alias list (YT = YouTube, FB = Facebook). Users can also type the command. |
| 2 | Command is unclear | "Open it", "open Chrome or Edge" | Parse into verb + target. If the target is missing, ask one short question and show 2–3 buttons to pick from. |
| 3 | Target is already open | YouTube is already running in a tab or app window | Check running windows and browser tabs first. Bring that one to the front instead of opening a duplicate. |
| 4 | Target is not on screen | The icon is hidden, the window is minimized, or another window covers it | Do not rely on clicking by screen position. Use the OS window list and UI Automation to find and focus the right control. |
| 5 | App is not installed | User says "open Spotify" but only the website exists | Fallback chain: installed apps, then Start Menu, then website, then ask. Offer to open the web version. |
| 6 | Name is ambiguous | "Open Code" could be VS Code, Code::Blocks, or a folder | Rank matches by how often the user opens them. If scores are close, ask. Remember the choice. |
| 7 | App name differs from what people say | "Word" = WINWORD.EXE, "Paint" = mspaint.exe | Build an app index from the Start Menu, registry, and package list. Store friendly names and common aliases per app. |
| 8 | Website has no known URL | "Open my college portal" | Check bookmarks and history first. Then a built-in list of popular sites. Last, a web search for the first result and ask the user to confirm. |
| 9 | Several browsers installed | Chrome, Edge, and Firefox all exist | Use the user's default browser, or the one they choose in settings. Allow "open YouTube in Chrome". |
| 10 | Wrong site opened (look-alike or phishing) | A search result leads to a fake site | Prefer a verified list and bookmarks. For search fallbacks, show the URL and ask before opening. Never auto-enter passwords. |
| 11 | Needs admin rights | Opening a tool that asks for administrator approval | Pass the request to the OS prompt. The user approves it. The assistant never bypasses or fakes UAC. |
| 12 | App is slow to start | App opens but the window is not ready, so the next step fails | Wait until the window actually appears (with a timeout). Report "still starting" instead of clicking blindly. |
| 13 | Action fails silently | Nothing opened and the user does not know | Check the result after every step. Reply with a clear message and a retry or alternative. |
| 14 | Dangerous command | "Delete all files", "format drive" | Allow-list of safe actions in version 1 (open, switch, close, search). Anything risky needs confirmation or is blocked. |
| 15 | Always-listening privacy concern | Users worry the mic is always recording | Wake word or hotkey only. Speech is processed on the PC. No audio is stored by default. Clear on-screen mic indicator. |
| 16 | Different languages and accents | Hindi, English, or mixed speech | Multilingual offline model. Language set in settings. Typed commands always work as a backup. |
| 17 | Screen scale, multiple monitors, dark mode | Click targets move on a second monitor | Use OS accessibility APIs by control name and role, not pixel coordinates. Pixel and image matching only as a last fallback. |
| 18 | OS and app updates break things | A new app version changes its layout | Keep logic in small per-app adapters. Fallbacks mean one broken adapter does not stop the whole command. Add automated tests. |
| 19 | Background load | Assistant slows down the PC | Lightweight idle state. Index apps once and refresh on change. Target: under 150 MB RAM and under 2% CPU when idle. |
| 20 | User repeats the same fix | User always corrects "Code" to VS Code | Learn from corrections. Save them locally as new aliases and preferences so the next time needs no question. |

---
Previous: [[01 - Proposal/2 - Core use case - Open YouTube]] · Next: [[01 - Proposal/4 - Making it work for all apps and websites]]
