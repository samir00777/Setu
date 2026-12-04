---
title: "Change log"
type: "overview"
tags:
  - "voice-pc-assistant"
  - "overview"
  - "log"
---
# Change log

> Everything that is done to this project is recorded here, newest first. The Word document *Complete Project Document* has the same log.

## Dec 2, 2026
- Added a **Concepts explained** section to 109 notes (every code note, the test notes, `pc_control`, the experiment scripts and `open_yt.bat`) and a new folder `06 - Concepts` with 45 concept notes plus an index. Each section explains every tool the file relies on - for example what `subprocess` is and exactly how `scan_apps.py` uses it - and shows the real lines of code. Nothing that was already in the notes was removed; the new text was added in place. The full-code boxes of `find_app` and `scan_apps` were refreshed because their demo lines had been edited.
- Built this Obsidian vault in `1All_Info`: the Complete Project Document was split into small notes - 8 proposal notes, 9 overview notes, 11 folder overviews, one note for each of the 90 standalone files (each in a folder with the same name as the project folder), the 14 test files, 3 `pc_control` notes, 13 notes for every other item in the project folder, and the main info note.
- Merged the original proposal and its *(updated)* version into the Complete Project Document. The two differed only in the Mouse section, so nothing from either was lost.
- Added to that document: the execution-layer overview, project structure, the `pc_control.py` explanation, a section for each of the 90 files, the tests section, how to run, known limits, a note on how the code implements the security rules, and a status note in the roadmap.
- Corrected the test counts: open_app 120, system 123, ui_control 56; 1,156 tests in total.
- Deleted the two source files *Project Proposal.docx* and *Project Proposal (updated).docx* at the owner's request. Safety copies remain in the BBT folder: `proposal_backup.docx` (the proposal before the parts list was added) and `proposal_backup2.docx` (identical to the deleted original).

## Dec 1, 2026
- Built the execution layer: 11 folders with 90 standalone files, all plain functions with no classes.
- Built [[04 - pc_control/pc_control]]: 130 actions, the smart [[04 - pc_control/open_app]] workflow and the guarded [[04 - pc_control/run]] wrapper.
- Wrote the test suite in the `tests` folder: every function tested for normal and error cases, `open_app` tested in depth. Testing found and fixed the bugs listed in [[02 - Overview/Bugs found and fixed]].
- Added a parts list and a detailed Mouse explanation to the proposal; both are now folded into the notes of this vault.

## Nov 30, 2026
- Wrote the first requirements document ([[05 - Other files and folders/PROJECT_DOC]]): the offline rule, the technology stack, the tool list, the workflow and the roadmap.

Home: [[00 - MAIN INFO]]
