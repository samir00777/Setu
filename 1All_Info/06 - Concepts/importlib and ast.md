---
title: "importlib and ast (loading and reading Python files)"
aliases:
  - "importlib and ast (loading and reading Python files)"
  - "importlib and ast"
type: "concept"
kind: "Python standard library"
used-in-files: 3
tags:
  - "voice-pc-assistant"
  - "concept"
---
# importlib and ast (loading and reading Python files)

> `importlib` can load a Python file *by its path* under a name you choose, and `ast` can read a Python file's structure *without running it*.

*Python standard library* · used by **3** files of this project · [[06 - Concepts/Concepts index|all concepts]] · Home: [[00 - MAIN INFO]]

## What it is
`importlib` can load a Python file *by its path* under a name you choose, and `ast` can read a Python file's structure *without running it*. `pc_control.py` uses `importlib` to load each of the 90 standalone files only when first needed, and `ast` to read each file's first docstring line for the catalogue of actions. The tests use `ast` to check project rules (no classes, no imports between files).

`spec_from_file_location(name, path)` -> `module_from_spec(spec)` -> `spec.loader.exec_module(module)` runs the file and gives a module object, exactly as if it had been imported.

Because the files are loaded under names like `pc_mouse_click`, their `if __name__ == "__main__":` demo block never runs when loaded this way.

`ast.parse(source)` turns source text into a tree; `ast.get_docstring(tree)` returns the module's docstring; `ast.walk` visits every node.

## A small example
```python
import importlib.util

spec = importlib.util.spec_from_file_location("pc_mouse_click", "mouse/click.py")
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)       # runs the file
module.click(500, 300)
```

## Common mistakes and limits
- Loading by path skips the normal import search, so a missing file must be reported clearly (the project raises `FileNotFoundError`).

## How this project uses it
| File | How it uses it |
|---|---|
| [[04 - pc_control/pc_control\|pc_control.py]] | `_module(folder, file)` loads a project file the first time it is needed: `importlib.util.spec_from_file_location("pc_<folder>_<file>", path)`, `module_from_spec`, then `spec.loader.exec_module(module)`; the module is kept in a dictionary. |
| [[tests/test_control\|test_control.py]] | The helper `fresh(pc, name)` loads a brand-new copy of one control file with `importlib`, so tests of safe mode, the log and the kill switch start with clean global state. |
| [[tests/test_pc_control\|test_pc_control.py]] | Uses `ast.parse` and `ast.walk` to enforce project rules: no classes anywhere, no file imports another project file, every file has a docstring and a demo guard, and every exported function really exists in its file. |

## Related concepts
[[06 - Concepts/Standalone file and demo guard|The standalone file and its demo guard]] · [[06 - Concepts/pytest|pytest (the test framework)]]

## Where to learn more
Python documentation: `importlib.util`, `ast`. (Search for that name; the official documentation is the reference.)
