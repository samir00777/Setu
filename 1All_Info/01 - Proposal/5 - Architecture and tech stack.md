---
title: "Architecture and tech stack"
type: "proposal"
order: 5
tags:
  - "voice-pc-assistant"
  - "proposal"
---
# Architecture and tech stack

> Part of the project proposal, split from the Complete Project Document. Home: [[00 - MAIN INFO]]

The client is one local program with five layers. Each layer can be replaced without touching the others, so we can swap in a better speech model or add a new resolver source later.

![[attachments/proposal-diagram-2.png]]

**Architecture · 5 layers, 4 resolver sources**

*The resolver uses the same four sources and order as the YouTube flow above. The tech choices below are suggestions for a Windows PC and should be confirmed in the Phase 1 prototype.*

| Layer | Suggested tech | Why |
|---|---|---|
| Input | Global hotkey; offline speech model such as Whisper or Vosk | Works without internet and keeps audio on the PC |
| Understanding | Rule-based parser plus fuzzy matching (for example RapidFuzz); small local alias file | Fast, predictable, easy to debug; no cloud model needed for "open X" |
| Resolver | Windows window list, Start Menu and registry scan, browser bookmarks and history files | Covers apps and websites with no per-app code |
| Executor | Windows UI Automation and Win32 APIs; default-browser launch by URL | Finds controls by name, not screen position, so it survives layout changes |
| Feedback | Text-to-speech, small overlay window, local log file | User always sees what the assistant heard and did |
| App shell | Python or C# (.NET) tray app | Quick to build, easy to package as one installer |

---
Previous: [[01 - Proposal/4 - Making it work for all apps and websites]] · Next: [[01 - Proposal/6 - Security, privacy and safety]]
