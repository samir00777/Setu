---
title: "Roadmap and success metrics"
type: "proposal"
order: 7
tags:
  - "voice-pc-assistant"
  - "proposal"
---
# Roadmap and success metrics

> Part of the project proposal, split from the Complete Project Document. Home: [[00 - MAIN INFO]]

We build in four phases. Each phase ends with a working demo, so the boss can stop or redirect at any gate.

| Phase | Weeks | What is delivered | Gate to continue |
|---|---|---|---|
| 1. Prototype | 1–2 | Typed command "open &lt;name&gt;" opens installed apps and websites using the fallback chain | Opens 9 of 10 test names correctly |
| 2. Voice | 3–5 | Hotkey or wake word, offline speech to text, spoken replies, clarification questions | Correct on 90% of spoken commands in a quiet room |
| 3. Smart | 6–8 | Focus running windows and tabs, learn aliases, handle ambiguity, multiple browsers | Under 2 seconds from command to action for 95% of requests |
| 4. Polish | 9–10 | Settings screen, safety rules, logs, installer, test on 3 PCs | No crashes in 3 days of daily use by 5 testers |

**Success metrics.** Task success rate above 90%. Time to open an app under 2 seconds. Questions asked per command under 0.2 after one week of use. Idle memory under 150 MB.

*Weeks are an estimate for one developer and should be confirmed after the Phase 1 prototype.*

**Status on Dec 2, 2026.** The execution layer (everything under 'Execution layer: what has been built') is built and tested ahead of the four phases above. For Phase 1, the fallback chain already exists as pc.open_app: focus a running window, else launch an installed app, else open the known website, else search the web. Still to build: the typed-command parser and small overlay (Phase 1), speech and spoken replies (Phase 2), learned aliases and ambiguity questions (Phase 3), and settings, logs UI and the installer (Phase 4). The Phase 1 gate (9 of 10 test names) has not been measured yet.

---
Previous: [[01 - Proposal/6 - Security, privacy and safety]] · Next: [[01 - Proposal/8 - Risks and the ask]]
