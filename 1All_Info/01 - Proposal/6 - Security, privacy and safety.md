---
title: "Security, privacy and safety"
type: "proposal"
order: 6
tags:
  - "voice-pc-assistant"
  - "proposal"
---
# Security, privacy and safety

> Part of the project proposal, split from the Complete Project Document. Home: [[00 - MAIN INFO]]

A tool that controls the PC must be trusted. These rules are built in from day one.
- **Local first.** Speech recognition, app index, and aliases stay on the PC. No cloud account is needed.
- **Safe actions only.** Version 1 allows open, switch, minimize, close, and search. Delete, install, send, and pay are blocked or need explicit confirmation.
- **Confirm risky steps.** Anything that sends data, spends money, or changes settings shows a confirm card first.
- **No credentials.** The assistant never reads, stores, or types passwords. The user signs in themselves.
- **Visible and stoppable.** A clear mic indicator, a hotkey to cancel at once, and a log of every action the assistant took.
- **Least permission.** Runs as the normal user, not as administrator. Admin prompts are left to the OS.

**How the execution layer implements these rules.**
- **Local first.** OCR, fuzzy matching, the app index and the log all run on the PC; no API or cloud service is called.
- **Confirm risky steps.** pc.run() asks for a clear 'yes' before delete, shutdown, restart, kill and close window; with nobody to answer, the answer is No.
- **Visible and stoppable.** Ctrl+Alt+Esc (control/kill_switch.py) stops the program and releases all keys and mouse buttons; every action is written to control/logs/actions.log.
- **Safe by design.** Deleting uses the Recycle Bin, Windows core processes cannot be killed, only http/https addresses open, a rename cannot move a file, and nothing is overwritten silently.
- **No credentials.** No file reads, stores or types passwords; the user signs in to sites in the assistant browser themselves.
- **Least permission.** Everything runs as the normal user, not as administrator.

---
Previous: [[01 - Proposal/5 - Architecture and tech stack]] · Next: [[01 - Proposal/7 - Roadmap and success metrics]]
