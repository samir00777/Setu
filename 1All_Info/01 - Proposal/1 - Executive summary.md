---
title: "Executive summary"
type: "proposal"
order: 1
tags:
  - "voice-pc-assistant"
  - "proposal"
---
# Executive summary

> Part of the project proposal, split from the Complete Project Document. Home: [[00 - MAIN INFO]]

We propose a single on-PC assistant, like Siri for the desktop: the user says or types "open YouTube" and the PC does it, whether YouTube is an app, a website, or not open yet. The same flow works for any installed app and any website.

**The problem today.** To open one thing a user must find the icon, remember the app name, pick a browser, type the URL, and click. This takes 5–15 seconds and breaks focus. Existing assistants (Windows Search, Siri on Mac) either cover only some apps, need the internet, or send data to a cloud.

**Our solution.** One local client that follows a fixed fallback chain:
1. Look for the target on screen and in running windows, then click or focus it.
2. If not found, search installed apps and open the match.
3. If still not found, open the default browser and go to the website.
4. If still unclear, ask the user one short question.

**Why it is worth building.**
- Saves time on a task done dozens of times a day.
- Helps users who cannot easily use a mouse or keyboard (accessibility).
- Runs on one PC with no server, so it is cheap to run and private by default.
- The same engine can later grow into typing, file search, and system settings.

---
Next: [[01 - Proposal/2 - Core use case - Open YouTube]]
