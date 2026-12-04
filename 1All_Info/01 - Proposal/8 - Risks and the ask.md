---
title: "Risks and the ask"
type: "proposal"
order: 8
tags:
  - "voice-pc-assistant"
  - "proposal"
---
# Risks and the ask

> Part of the project proposal, split from the Complete Project Document. Home: [[00 - MAIN INFO]]

| Risk | Likelihood | Impact | Mitigation |
|---|---|---|---|
| Speech accuracy is poor with accents or noise | Medium | High | Typed fallback, aliases, choose a stronger model, test early in Phase 2 |
| Some apps block UI automation | Medium | Medium | Use window and launch APIs first; mark those apps as "open only" |
| OS updates change behavior | Low | Medium | Small adapters, automated tests, pin supported OS versions |
| Users distrust a mic that is always on | Medium | High | Hotkey default, local processing, visible indicator, public privacy statement |
| Scope grows to "do everything" | High | High | Fixed version 1 scope: open, switch, search. New actions only after the Phase 4 gate. |

**The ask.**
1. Approve Phase 1 (2 weeks, one developer) as a low-cost proof of concept.
2. Pick 10 apps and 10 websites our team uses daily as the test set.
3. Review the demo at the end of week 2 and decide whether to fund Phases 2–4.

---
Previous: [[01 - Proposal/7 - Roadmap and success metrics]]
