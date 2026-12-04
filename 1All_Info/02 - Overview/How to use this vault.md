---
title: "How to use this vault"
type: "overview"
tags:
  - "voice-pc-assistant"
  - "overview"
  - "howto"
---
# How to use this vault

1. Start Obsidian and choose **Open folder as vault**, then pick the `1All_Info` folder.
2. Open [[00 - MAIN INFO]]. Every note in the vault can be reached from it.
3. Use **Graph view** (left bar) to see how the notes connect: each code note links to its folder overview, its tests, its related files and [[04 - pc_control/pc_control]].
4. Use the **Search** box with a function name, a Windows function (for example `SetCursorPos`) or an error name.
5. In the **Properties** panel of a code note you can see the functions, the Windows functions it calls, the libraries and the tests that check it.
6. The `> [!example]- Full code ...` boxes are collapsed; click the title to open the complete source file.
7. Every code note has a **Concepts explained** section: it explains each tool the file uses (for example what `subprocess` is) and shows the real lines of code that use it. The longer versions are in `06 - Concepts`.

## Why the notes end in .md and not .py
Obsidian reads Markdown notes, so every Python file is described in a note with the same name (`click.py` is the note `click`). The real source files stay untouched in the project folders; each note shows its path, line count and the full code.

## Folder layout of the vault

| Vault folder | Contains |
|---|---|
| `00 - MAIN INFO.md` | The home page: the map of everything |
| `01 - Proposal` | The proposal, split into 8 notes |
| `02 - Overview` | What was built, structure, how to run, limits, tests overview, bugs, glossary, change log |
| `03 - Folder overviews` | One note per code folder, explaining the idea behind it |
| `04 - pc_control` | The connecting file, open_app and run() |
| `05 - Other files and folders` | Every other item in the project folder |
| `06 - Concepts` | One note for each tool, library and Windows idea the code relies on (subprocess, ctypes, UI Automation, Playwright ...) |
| `mouse`, `keyboard`, `screen`, `window`, `ui_control`, `apps`, `browser`, `clipboard`, `system`, `files`, `control` | One note per standalone file - the same names as the project folders |
| `tests` | One note per test file, plus conftest |
| `attachments` | The two proposal diagrams |

Home: [[00 - MAIN INFO]]
