---
title: "Known limits and next steps"
type: "overview"
tags:
  - "voice-pc-assistant"
  - "overview"
---
# Known limits and next steps

- **OCR reads English only.** Windows reads text in the languages installed in Settings > Time & language. Add the Hindi pack for Hindi text. See [[screen/read_text]].
- **Abbreviations are not guessed.** `vs code` does not find *Visual Studio Code*. A small alias file (`data/aliases.json`) is the planned answer, and it also serves the proposal's *learned aliases*. See [[apps/find_app]].
- **Fixed coordinates break.** A click at (500, 300) is only right while the window stays where it is. Prefer [[03 - Folder overviews/Folder - ui_control]] (by name), then OCR (by text), and use raw coordinates last.
- **Some apps hide their controls.** Apps that block UI Automation can only be driven by keyboard shortcuts, OCR or the web version.
- **Administrator windows.** A program running as administrator cannot be controlled by a normal-user process.
- **Tests need the screen.** The mouse, keyboard and window tests use the real desktop; run them while you are not using the PC.
- **Not built yet.** Voice input (wake word, speech to text), spoken replies, the local language model that turns a sentence into a list of actions, the typed-command overlay, and settings/installer. They are the proposal's Phases 1-4 and will call [[04 - pc_control/pc_control]]. See [[02 - Overview/Execution layer - what has been built]] and [[01 - Proposal/7 - Roadmap and success metrics]].

Home: [[00 - MAIN INFO]]
