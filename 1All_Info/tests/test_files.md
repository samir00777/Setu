---
title: "test_files.py"
aliases:
  - "test_files.py"
  - "test_files"
type: "test-file"
path: "tests/test_files.py"
source: "C:\\Users\\samir\\OneDrive\\Desktop\\BBT\\Voice-Controlled PC Assistant\\tests\\test_files.py"
lines: 394
tests: 97
covers: "files"
concepts:
  - "[[06 - Concepts/Unicode and UTF-16]]"
  - "[[06 - Concepts/pytest]]"
  - "[[06 - Concepts/Fakes spies monkeypatch]]"
  - "[[06 - Concepts/os module and paths]]"
tags:
  - "voice-pc-assistant"
  - "tests"
  - "folder/files"
---
# test_files.py

> Every file operation in a temporary folder: odd names, overwrite protection, folders, rename escapes, Recycle Bin delete, search patterns and limits.

**97 tests.** Run just this file with `python -B -m pytest tests/test_files.py`.

## What it covers
Every file operation in a temporary folder: odd names, overwrite protection, folders, rename escapes, Recycle Bin delete, search patterns and limits.

## Fixtures and helpers
| Name | What it is |
|---|---|
| `tree` | - |

## Test functions
A function with several cases (written as `parametrize`) runs once per case, so the number of cases can be larger than the number of functions.

| Test | Cases | Note |
|---|---|---|
| `test_create_file_with_odd_names` | 10 |  |
| `test_create_file_empty_and_default_content` | 1 |  |
| `test_create_file_makes_missing_folders` | 1 |  |
| `test_create_file_returns_absolute_path` | 1 |  |
| `test_create_file_refuses_to_overwrite` | 1 |  |
| `test_create_file_where_a_folder_exists` | 1 |  |
| `test_create_file_illegal_windows_names` | 7 |  |
| `test_create_file_bad_path_type` | 4 |  |
| `test_create_file_bad_content_type` | 1 |  |
| `test_create_folder_nested_and_twice` | 1 |  |
| `test_create_folder_where_a_file_exists` | 1 |  |
| `test_create_folder_names` | 3 |  |
| `test_create_folder_bad_type` | 1 |  |
| `test_write_then_read` | 7 |  |
| `test_write_replaces_and_append_adds` | 1 |  |
| `test_append_to_a_new_file_creates_it` | 1 |  |
| `test_write_returns_absolute_path` | 1 |  |
| `test_write_bad_arguments` | 1 |  |
| `test_read_missing_file_and_folder` | 1 |  |
| `test_read_max_chars` | 1 |  |
| `test_read_binary_file_does_not_crash` | 1 |  |
| `test_read_other_encodings` | 1 |  |
| `test_empty_file_reads_as_empty` | 1 |  |
| `test_copy_file_to_folder_and_to_new_name` | 1 |  |
| `test_copy_folder_tree` | 1 |  |
| `test_copy_never_overwrites` | 1 |  |
| `test_copy_creates_missing_destination_folders` | 1 |  |
| `test_copy_missing_source` | 1 |  |
| `test_copy_bad_types` | 1 |  |
| `test_move_file_into_folder_and_rename` | 1 |  |
| `test_move_folder` | 1 |  |
| `test_move_never_overwrites_and_keeps_source` | 1 |  |
| `test_move_missing_source` | 1 |  |
| `test_move_a_folder_into_itself_is_refused` | 1 |  |
| `test_rename` | 1 |  |
| `test_rename_a_folder` | 1 |  |
| `test_rename_refuses_to_overwrite` | 1 |  |
| `test_rename_cannot_move_the_file_elsewhere` | 8 | new_name must be a plain name: no folders, no '..', so a rename can never move a file. |
| `test_rename_empty_or_bad_name` | 4 |  |
| `test_rename_missing_file` | 1 |  |
| `test_delete_goes_to_recycle_bin` | 1 |  |
| `test_delete_a_folder_with_contents` | 1 |  |
| `test_delete_missing` | 1 |  |
| `test_delete_twice` | 1 |  |
| `test_delete_relative_path` | 1 |  |
| `test_delete_leaves_neighbours_alone` | 1 |  |
| `test_delete_bad_type` | 2 |  |
| `test_search_by_part_of_name_any_case` | 1 |  |
| `test_search_wildcards` | 1 |  |
| `test_search_kind_filter` | 1 |  |
| `test_search_unicode` | 1 |  |
| `test_search_skips_junk_folders` | 1 |  |
| `test_search_no_match_and_missing_root` | 1 |  |
| `test_search_max_results` | 1 |  |
| `test_search_timeout_returns_what_it_has` | 1 |  |
| `test_search_empty_or_bad_name` | 4 |  |
| `test_search_results_are_real_existing_paths` | 1 |  |

<!-- concepts:start -->
## Concepts explained

> [!info] What this section is
> It explains, in plain language, every tool, library and Windows idea this file relies on. For each one you get **what it is**, then **exactly how this file uses it**, with the real lines of code. Longer versions with examples and common mistakes are in the concept notes (folder `06 - Concepts`).

**In this file:** [[06 - Concepts/Unicode and UTF-16|Unicode and UTF-16]] · [[06 - Concepts/pytest|pytest (the test framework)]] · [[06 - Concepts/Fakes spies monkeypatch|Fakes, spies and monkeypatching]] · [[06 - Concepts/os module and paths|os and os.path (files and folders)]]

### 1. Unicode and UTF-16

**What it is.** Python text is *Unicode*: every letter of every language has a number. Windows' own text functions expect **UTF-16**, where most letters take 2 bytes and rarer characters such as emoji take 4 (a *surrogate pair*). `text.encode("utf-16-le")` converts Python text to those bytes; Windows also wants a final two zero bytes (a *null terminator*) at the end.

**How this file uses it.** Tests that files with Hindi and emoji names and contents work, and that `read_file(..., encoding="utf-16")` can read a file saved in UTF-16 (and that an unknown encoding raises `LookupError`).

**In the code:**

```python
# line 152
    p.write_text("\u0928\u092e\u0938\u094d\u0924\u0947", encoding="utf-16")

# line 153
    assert pc.files.read_file(str(p), encoding="utf-16") == "\u0928\u092e\u0938\u094d\u0924\u0947"
```

*Full explanation with example and common mistakes: [[06 - Concepts/Unicode and UTF-16|Unicode and UTF-16]].*

### 2. pytest (the test framework)

**What it is.** pytest finds every function whose name starts with `test_` and runs it; a test passes if it finishes without a failed `assert` or an unexpected error. Around that simple idea it offers **fixtures** (prepared things a test can ask for by name), **parametrize** (run one test with many inputs), **monkeypatch** (temporarily replace something), `tmp_path` (a fresh temporary folder) and **marks** (labels such as `real`).

**How this file uses it.** 97 tests: `tmp_path` (a fresh temporary folder for every test) holds every file the tests create; `parametrize` for odd names and texts; `pytest.raises` for the error cases.

**In the code:**

```python
# line 11
@pytest.mark.parametrize("name", NAMES)

# line 27
def test_create_file_returns_absolute_path(pc, tmp_path, monkeypatch):

# line 28
    monkeypatch.chdir(tmp_path)

# line 35
    with pytest.raises(FileExistsError):
```

*Full explanation with example and common mistakes: [[06 - Concepts/pytest|pytest]].*

### 3. Fakes, spies and monkeypatching

**What it is.** Some actions are too dangerous or disturbing to run for real in a test (lock the PC, shut down, switch Wi-Fi off, press keys in someone else's window). A *test double* is a stand-in that records what *would* have happened. A **spy** (`Spy` in `conftest.py`) replaces the Windows API object and records each `keybd_event` or `mouse_event` call instead of sending it. A **fake** (`FakeEndpoint`, `FakeUser32`) imitates a small part of something. **Monkeypatching** (`monkeypatch.setattr`) temporarily replaces a function or object for one test.

**How this file uses it.** `monkeypatch.chdir(tmp_path)` moves the working folder into a temporary folder, so tests of relative paths never touch your real folders.

*Full explanation with example and common mistakes: [[06 - Concepts/Fakes spies monkeypatch|Fakes spies monkeypatch]].*

### 4. os and os.path (files and folders)

**What it is.** The `os` module talks to the operating system about files, folders and processes. `os.path` builds and checks file paths. The project uses it to create folders, walk through a folder tree, open a file with its default program, test whether a path exists, expand `~` to your user folder, and remove temporary files.

**How this file uses it.** Functions used in this file: `os.path.exists`, `os.path.getsize`, `os.path.isdir`, `os.path.isfile`, `os.path.relpath`.

| Function | What it does |
|---|---|
| `os.path.exists` | True if the path exists. |
| `os.path.getsize` | Size of a file in bytes. |
| `os.path.isdir` | True if the path is an existing folder. |
| `os.path.isfile` | True if the path is an existing file. |
| `os.path.relpath` | A path relative to another folder. |

**In the code:**

```python
# line 14
    assert os.path.isfile(path) and pc.files.read_file(path) == "content"

# line 19
    assert os.path.getsize(p) == 0

# line 24
    assert os.path.isfile(p)

# line 30
    assert os.path.isabs(p) and p == str(tmp_path / "relative.txt")
```

*Full explanation with example and common mistakes: [[06 - Concepts/os module and paths|os module and paths]].*

<!-- concepts:end -->

## What it tests
The functions in the files folder - see [[03 - Folder overviews/Folder - files|Folder - files]].

> [!example]- Full code of test_files.py (394 lines)
> ```python
> """Files: create, read, write, copy, move, rename, delete, search - normal and error cases."""
> import os
>
> import pytest
>
> NAMES = ["plain.txt", "with space.txt", "UPPER.TXT", "dots.in.name.txt", "unicode_\u0928\u092e\u0938\u094d\u0924\u0947.txt",
>          "emoji_\U0001F600.txt", "caf\u00e9.txt", "no_extension", ".hidden", "a" * 100 + ".txt"]
>
>
> # -------------------------------------------------------------------- create_file
> @pytest.mark.parametrize("name", NAMES)
> def test_create_file_with_odd_names(pc, tmp_path, name):
>     path = pc.files.create_file(str(tmp_path / name), "content")
>     assert os.path.isfile(path) and pc.files.read_file(path) == "content"
>
>
> def test_create_file_empty_and_default_content(pc, tmp_path):
>     p = pc.files.create_file(str(tmp_path / "empty.txt"))
>     assert os.path.getsize(p) == 0
>
>
> def test_create_file_makes_missing_folders(pc, tmp_path):
>     p = pc.files.create_file(str(tmp_path / "a" / "b" / "c" / "f.txt"), "x")
>     assert os.path.isfile(p)
>
>
> def test_create_file_returns_absolute_path(pc, tmp_path, monkeypatch):
>     monkeypatch.chdir(tmp_path)
>     p = pc.files.create_file("relative.txt", "x")
>     assert os.path.isabs(p) and p == str(tmp_path / "relative.txt")
>
>
> def test_create_file_refuses_to_overwrite(pc, tmp_path):
>     pc.files.create_file(str(tmp_path / "x.txt"), "original")
>     with pytest.raises(FileExistsError):
>         pc.files.create_file(str(tmp_path / "x.txt"), "new")
>     assert pc.files.read_file(str(tmp_path / "x.txt")) == "original"
>     pc.files.create_file(str(tmp_path / "x.txt"), "new", overwrite=True)
>     assert pc.files.read_file(str(tmp_path / "x.txt")) == "new"
>
>
> def test_create_file_where_a_folder_exists(pc, tmp_path):
>     (tmp_path / "folder").mkdir()
>     with pytest.raises(FileExistsError):
>         pc.files.create_file(str(tmp_path / "folder"))
>     with pytest.raises(OSError):
>         pc.files.create_file(str(tmp_path / "folder"), "x", overwrite=True)
>
>
> @pytest.mark.parametrize("bad", ['a<b.txt', 'a>b.txt', 'a|b.txt', 'a?b.txt', 'a*b.txt', 'a"b.txt', "con:"])
> def test_create_file_illegal_windows_names(pc, tmp_path, bad):
>     with pytest.raises(OSError):
>         pc.files.create_file(str(tmp_path / bad), "x")
>
>
> @pytest.mark.parametrize("bad", [None, 5, [], b"x"])
> def test_create_file_bad_path_type(pc, bad):
>     with pytest.raises(TypeError):
>         pc.files.create_file(bad)
>
>
> def test_create_file_bad_content_type(pc, tmp_path):
>     with pytest.raises(TypeError):
>         pc.files.create_file(str(tmp_path / "x.txt"), 123)
>
>
> # ------------------------------------------------------------------ create_folder
> def test_create_folder_nested_and_twice(pc, tmp_path):
>     p = pc.files.create_folder(str(tmp_path / "a" / "b" / "c"))
>     assert os.path.isdir(p)
>     assert pc.files.create_folder(str(tmp_path / "a" / "b" / "c")) == p  # already there: fine
>
>
> def test_create_folder_where_a_file_exists(pc, tmp_path):
>     (tmp_path / "f").write_text("x")
>     with pytest.raises(OSError):
>         pc.files.create_folder(str(tmp_path / "f"))
>
>
> @pytest.mark.parametrize("name", ["with space", "unicode_\u0928\u092e\u0938\u094d\u0924\u0947", "dots.dots"])
> def test_create_folder_names(pc, tmp_path, name):
>     assert os.path.isdir(pc.files.create_folder(str(tmp_path / name)))
>
>
> def test_create_folder_bad_type(pc):
>     with pytest.raises(TypeError):
>         pc.files.create_folder(None)
>
>
> # ----------------------------------------------------------------- read / write
> @pytest.mark.parametrize("text", ["", "hello", "line1\nline2\n", "\u0928\u092e\u0938\u094d\u0924\u0947", "\U0001F600", "x" * 200000, "tab\tx"],
>                          ids=lambda t: "len%d" % len(t))
> def test_write_then_read(pc, tmp_path, text):
>     p = str(tmp_path / "f.txt")
>     pc.files.write_file(p, text)
>     assert pc.files.read_file(p) == text.replace("\n", os.linesep).replace(os.linesep, "\n") or pc.files.read_file(p) == text
>
>
> def test_write_replaces_and_append_adds(pc, tmp_path):
>     p = str(tmp_path / "f.txt")
>     pc.files.write_file(p, "one")
>     pc.files.write_file(p, "two")
>     assert pc.files.read_file(p) == "two"
>     pc.files.write_file(p, "+three", append=True)
>     pc.files.write_file(p, "+four", append=True)
>     assert pc.files.read_file(p) == "two+three+four"
>
>
> def test_append_to_a_new_file_creates_it(pc, tmp_path):
>     p = str(tmp_path / "new" / "f.txt")
>     pc.files.write_file(p, "x", append=True)
>     assert pc.files.read_file(p) == "x"
>
>
> def test_write_returns_absolute_path(pc, tmp_path, monkeypatch):
>     monkeypatch.chdir(tmp_path)
>     assert os.path.isabs(pc.files.write_file("rel.txt", "x"))
>
>
> def test_write_bad_arguments(pc, tmp_path):
>     with pytest.raises(TypeError):
>         pc.files.write_file(str(tmp_path / "x.txt"), None)
>     with pytest.raises(TypeError):
>         pc.files.write_file(None, "x")
>     with pytest.raises(OSError):
>         pc.files.write_file(str(tmp_path), "x")  # a folder, not a file
>
>
> def test_read_missing_file_and_folder(pc, tmp_path):
>     with pytest.raises(FileNotFoundError):
>         pc.files.read_file(str(tmp_path / "nope.txt"))
>     with pytest.raises(OSError):
>         pc.files.read_file(str(tmp_path))
>
>
> def test_read_max_chars(pc, tmp_path):
>     p = pc.files.write_file(str(tmp_path / "f.txt"), "0123456789")
>     assert pc.files.read_file(p, max_chars=4) == "0123"
>     assert pc.files.read_file(p, max_chars=0) == ""
>     assert pc.files.read_file(p, max_chars=999) == "0123456789"
>
>
> def test_read_binary_file_does_not_crash(pc, tmp_path):
>     p = tmp_path / "bin.dat"
>     p.write_bytes(bytes(range(256)) * 10)
>     text = pc.files.read_file(str(p))
>     assert isinstance(text, str) and len(text) > 0
>
>
> def test_read_other_encodings(pc, tmp_path):
>     p = tmp_path / "u16.txt"
>     p.write_text("\u0928\u092e\u0938\u094d\u0924\u0947", encoding="utf-16")
>     assert pc.files.read_file(str(p), encoding="utf-16") == "\u0928\u092e\u0938\u094d\u0924\u0947"
>     with pytest.raises(LookupError):
>         pc.files.read_file(str(p), encoding="not-an-encoding")
>
>
> def test_empty_file_reads_as_empty(pc, tmp_path):
>     p = tmp_path / "e.txt"
>     p.write_text("")
>     assert pc.files.read_file(str(p)) == ""
>
>
> # -------------------------------------------------------------------- copy_file
> def test_copy_file_to_folder_and_to_new_name(pc, tmp_path):
>     src = pc.files.create_file(str(tmp_path / "a.txt"), "data")
>     (tmp_path / "dest").mkdir()
>     assert pc.files.copy_file(src, str(tmp_path / "dest")) == str(tmp_path / "dest" / "a.txt")
>     assert pc.files.copy_file(src, str(tmp_path / "b.txt")) == str(tmp_path / "b.txt")
>     assert pc.files.read_file(src) == "data"  # the original is untouched
>     assert pc.files.read_file(str(tmp_path / "b.txt")) == "data"
>
>
> def test_copy_folder_tree(pc, tmp_path):
>     pc.files.create_file(str(tmp_path / "src" / "sub" / "f.txt"), "deep")
>     pc.files.copy_file(str(tmp_path / "src"), str(tmp_path / "copy"))
>     assert pc.files.read_file(str(tmp_path / "copy" / "sub" / "f.txt")) == "deep"
>
>
> def test_copy_never_overwrites(pc, tmp_path):
>     a = pc.files.create_file(str(tmp_path / "a.txt"), "A")
>     b = pc.files.create_file(str(tmp_path / "b.txt"), "B")
>     with pytest.raises(FileExistsError):
>         pc.files.copy_file(a, b)
>     assert pc.files.read_file(b) == "B"
>     (tmp_path / "d").mkdir()
>     pc.files.create_file(str(tmp_path / "d" / "a.txt"), "other")
>     with pytest.raises(FileExistsError):
>         pc.files.copy_file(a, str(tmp_path / "d"))
>
>
> def test_copy_creates_missing_destination_folders(pc, tmp_path):
>     a = pc.files.create_file(str(tmp_path / "a.txt"), "A")
>     assert os.path.isfile(pc.files.copy_file(a, str(tmp_path / "x" / "y" / "z.txt")))
>
>
> def test_copy_missing_source(pc, tmp_path):
>     with pytest.raises(FileNotFoundError):
>         pc.files.copy_file(str(tmp_path / "nope"), str(tmp_path / "x"))
>
>
> def test_copy_bad_types(pc, tmp_path):
>     with pytest.raises(TypeError):
>         pc.files.copy_file(None, str(tmp_path))
>     with pytest.raises(TypeError):
>         pc.files.copy_file(str(tmp_path), None)
>
>
> # -------------------------------------------------------------------- move_file
> def test_move_file_into_folder_and_rename(pc, tmp_path):
>     src = pc.files.create_file(str(tmp_path / "a.txt"), "data")
>     (tmp_path / "dest").mkdir()
>     moved = pc.files.move_file(src, str(tmp_path / "dest"))
>     assert moved == str(tmp_path / "dest" / "a.txt") and not os.path.exists(src)
>     again = pc.files.move_file(moved, str(tmp_path / "renamed.txt"))
>     assert pc.files.read_file(again) == "data" and not os.path.exists(moved)
>
>
> def test_move_folder(pc, tmp_path):
>     pc.files.create_file(str(tmp_path / "src" / "f.txt"), "x")
>     pc.files.move_file(str(tmp_path / "src"), str(tmp_path / "dst"))
>     assert os.path.isfile(tmp_path / "dst" / "f.txt") and not (tmp_path / "src").exists()
>
>
> def test_move_never_overwrites_and_keeps_source(pc, tmp_path):
>     a = pc.files.create_file(str(tmp_path / "a.txt"), "A")
>     b = pc.files.create_file(str(tmp_path / "b.txt"), "B")
>     with pytest.raises(FileExistsError):
>         pc.files.move_file(a, b)
>     assert os.path.exists(a) and pc.files.read_file(b) == "B"
>
>
> def test_move_missing_source(pc, tmp_path):
>     with pytest.raises(FileNotFoundError):
>         pc.files.move_file(str(tmp_path / "nope"), str(tmp_path / "x"))
>
>
> def test_move_a_folder_into_itself_is_refused(pc, tmp_path):
>     (tmp_path / "f").mkdir()
>     with pytest.raises((OSError, ValueError)):
>         pc.files.move_file(str(tmp_path / "f"), str(tmp_path / "f" / "inner"))
>     assert (tmp_path / "f").exists()
>
>
> # ------------------------------------------------------------------- rename_file
> def test_rename(pc, tmp_path):
>     src = pc.files.create_file(str(tmp_path / "old.txt"), "x")
>     new = pc.files.rename_file(src, "new name.txt")
>     assert new == str(tmp_path / "new name.txt") and os.path.isfile(new) and not os.path.exists(src)
>
>
> def test_rename_a_folder(pc, tmp_path):
>     (tmp_path / "old").mkdir()
>     assert os.path.isdir(pc.files.rename_file(str(tmp_path / "old"), "new"))
>
>
> def test_rename_refuses_to_overwrite(pc, tmp_path):
>     a = pc.files.create_file(str(tmp_path / "a.txt"), "A")
>     pc.files.create_file(str(tmp_path / "b.txt"), "B")
>     with pytest.raises(FileExistsError):
>         pc.files.rename_file(a, "b.txt")
>
>
> @pytest.mark.parametrize("sneaky", ["../escape.txt", "..\\escape.txt", "sub/inner.txt", "sub\\inner.txt", "..", ".", "C:\\x.txt", "/abs.txt"])
> def test_rename_cannot_move_the_file_elsewhere(pc, tmp_path, sneaky):
>     """new_name must be a plain name: no folders, no '..', so a rename can never move a file."""
>     src = pc.files.create_file(str(tmp_path / "keep" / "a.txt"), "x")
>     with pytest.raises(ValueError):
>         pc.files.rename_file(src, sneaky)
>     assert os.path.exists(src)
>     assert not (tmp_path / "escape.txt").exists()
>
>
> @pytest.mark.parametrize("empty", ["", "  ", None, 5])
> def test_rename_empty_or_bad_name(pc, tmp_path, empty):
>     src = pc.files.create_file(str(tmp_path / "a.txt"), "x")
>     with pytest.raises((ValueError, TypeError)):
>         pc.files.rename_file(src, empty)
>
>
> def test_rename_missing_file(pc, tmp_path):
>     with pytest.raises(FileNotFoundError):
>         pc.files.rename_file(str(tmp_path / "nope.txt"), "x.txt")
>
>
> # ------------------------------------------------------------------- delete_file
> def test_delete_goes_to_recycle_bin(pc, tmp_path):
>     p = pc.files.create_file(str(tmp_path / "gone.txt"), "x")
>     assert pc.files.delete_file(p) is True
>     assert not os.path.exists(p)
>
>
> def test_delete_a_folder_with_contents(pc, tmp_path):
>     pc.files.create_file(str(tmp_path / "dir" / "sub" / "f.txt"), "x")
>     pc.files.delete_file(str(tmp_path / "dir"))
>     assert not (tmp_path / "dir").exists()
>
>
> def test_delete_missing(pc, tmp_path):
>     with pytest.raises(FileNotFoundError):
>         pc.files.delete_file(str(tmp_path / "nope.txt"))
>
>
> def test_delete_twice(pc, tmp_path):
>     p = pc.files.create_file(str(tmp_path / "x.txt"), "x")
>     pc.files.delete_file(p)
>     with pytest.raises(FileNotFoundError):
>         pc.files.delete_file(p)
>
>
> def test_delete_relative_path(pc, tmp_path, monkeypatch):
>     monkeypatch.chdir(tmp_path)
>     pc.files.create_file("rel.txt", "x")
>     pc.files.delete_file("rel.txt")
>     assert not (tmp_path / "rel.txt").exists()
>
>
> def test_delete_leaves_neighbours_alone(pc, tmp_path):
>     pc.files.create_file(str(tmp_path / "a.txt"), "A")
>     pc.files.create_file(str(tmp_path / "b.txt"), "B")
>     pc.files.delete_file(str(tmp_path / "a.txt"))
>     assert (tmp_path / "b.txt").exists()
>
>
> @pytest.mark.parametrize("bad", [None, 5])
> def test_delete_bad_type(pc, bad):
>     with pytest.raises(TypeError):
>         pc.files.delete_file(bad)
>
>
> # ------------------------------------------------------------------ search_file
> @pytest.fixture
> def tree(pc, tmp_path):
>     for rel in ("report.pdf", "Report2.PDF", "notes.txt", "sub/deep/report_final.docx", "sub/image.PNG",
>                 "sub/\u0928\u092e\u0938\u094d\u0924\u0947.txt", "node_modules/skip_me.txt", ".git/skip_too.txt", "empty_folder/.keep"):
>         pc.files.create_file(str(tmp_path / rel), "x")
>     (tmp_path / "report_folder").mkdir()
>     return tmp_path
>
>
> def names(results, root):
>     return sorted(os.path.relpath(r, root).replace("\\", "/") for r in results)
>
>
> def test_search_by_part_of_name_any_case(pc, tree):
>     found = names(pc.files.search_file("report", root=str(tree)), tree)
>     assert found == ["Report2.PDF", "report.pdf", "report_folder", "sub/deep/report_final.docx"]
>
>
> def test_search_wildcards(pc, tree):
>     assert names(pc.files.search_file("*.pdf", root=str(tree)), tree) == ["Report2.PDF", "report.pdf"]
>     assert names(pc.files.search_file("report?.pdf", root=str(tree)), tree) == ["Report2.PDF"]
>     assert names(pc.files.search_file("*.PNG", root=str(tree)), tree) == ["sub/image.PNG"]
>
>
> def test_search_kind_filter(pc, tree):
>     assert names(pc.files.search_file("report", root=str(tree), kind="folder"), tree) == ["report_folder"]
>     assert "report_folder" not in names(pc.files.search_file("report", root=str(tree), kind="file"), tree)
>
>
> def test_search_unicode(pc, tree):
>     assert names(pc.files.search_file("\u0928\u092e\u0938\u094d\u0924\u0947", root=str(tree)), tree) == ["sub/\u0928\u092e\u0938\u094d\u0924\u0947.txt"]
>
>
> def test_search_skips_junk_folders(pc, tree):
>     assert pc.files.search_file("skip", root=str(tree)) == []
>
>
> def test_search_no_match_and_missing_root(pc, tree, tmp_path):
>     assert pc.files.search_file("zzzqqq", root=str(tree)) == []
>     assert pc.files.search_file("x", root=str(tmp_path / "does not exist")) == []
>
>
> def test_search_max_results(pc, tree):
>     assert len(pc.files.search_file("*", root=str(tree), max_results=3)) == 3
>     assert len(pc.files.search_file("*", root=str(tree), max_results=1)) == 1
>     assert pc.files.search_file("*", root=str(tree), max_results=0) == []
>     assert pc.files.search_file("*", root=str(tree), max_results=-5) == []
>
>
> def test_search_timeout_returns_what_it_has(pc, tree):
>     assert isinstance(pc.files.search_file("*", root=str(tree), timeout=0), list)  # no crash with no time
>     assert pc.files.search_file("*", root=str(tree), timeout=-1) == []  # time already over: nothing, no crash
>
>
> @pytest.mark.parametrize("empty", ["", "  ", None, 5])
> def test_search_empty_or_bad_name(pc, tree, empty):
>     with pytest.raises(ValueError):
>         pc.files.search_file(empty, root=str(tree))
>
>
> def test_search_results_are_real_existing_paths(pc, tree):
>     for p in pc.files.search_file("*", root=str(tree)):
>         assert os.path.exists(p) and os.path.isabs(p)
> ```

See also: [[02 - Overview/Tests overview]] · [[02 - Overview/How to run]] · [[00 - MAIN INFO]]
