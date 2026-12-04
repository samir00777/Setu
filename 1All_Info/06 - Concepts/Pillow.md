---
title: "Pillow (images and screenshots)"
aliases:
  - "Pillow (images and screenshots)"
  - "Pillow"
type: "concept"
kind: "Third-party library (`PIL`)"
used-in-files: 9
tags:
  - "voice-pc-assistant"
  - "concept"
---
# Pillow (images and screenshots)

> Pillow is the Python imaging library (imported as `PIL`).

*Third-party library (`PIL`)* · used by **9** files of this project · [[06 - Concepts/Concepts index|all concepts]] · Home: [[00 - MAIN INFO]]

## What it is
Pillow is the Python imaging library (imported as `PIL`). `ImageGrab.grab(bbox)` copies the pixels of a rectangle from the screen into an *image object*. That object can be converted (`.convert("RGB")`), resized, saved to a file (the format follows the file extension: `.png`, `.jpg`) or handed to other tools such as OpenCV. All screenshot and OCR features start here.

**`bbox` means two corners.** Pillow expects `(left, top, right, bottom)`, not `(x, y, width, height)`; the project converts: `(x, y, x + w, y + h)`.

**`all_screens=True`** includes every monitor, so a region on a second monitor works and negative coordinates are allowed.

**Modes.** `"RGB"` is three colour channels (red, green, blue), 8 bits each; the project converts every capture to RGB so later code sees one format.

**Saving.** `image.save(path)` picks the format from the extension; an unknown extension raises `ValueError`, a missing folder raises `FileNotFoundError`.

## A small example
```python
from PIL import ImageGrab

image = ImageGrab.grab(bbox=(0, 0, 400, 300), all_screens=True).convert("RGB")
print(image.size)             # (400, 300)
image.save("part.png")
```

## Common mistakes and limits
- Coordinates must be real pixels (the files make the process DPI-aware first).
- Protected video windows may appear black in a screenshot.

## How this project uses it
| File | How it uses it |
|---|---|
| [[screen/find_image\|find_image.py]] | `ImageGrab.grab(...)` provides the screen picture that OpenCV searches; `np.array(shot)` turns it into numbers. |
| [[screen/find_text\|find_text.py]] | Takes the screenshot for OCR with `ImageGrab.grab(...).convert("RGB")`, optionally enlarges it with `resize` when `scale` is not 1, and saves it as a PNG for the OCR script. |
| [[screen/read_text\|read_text.py]] | Takes the screenshot for OCR with `ImageGrab.grab(...).convert("RGB")`, optionally enlarges it with `resize` when `scale` is not 1, and saves it as a PNG in a temporary folder. |
| [[screen/screenshot\|screenshot.py]] | `ImageGrab.grab(bbox=(x, y, x + w, y + h), all_screens=True).convert("RGB")` captures the chosen rectangle; `save_path` (if given) is written with `image.save`. |
| [[screen/wait_for_image\|wait_for_image.py]] | `ImageGrab.grab(...)` provides a new screen picture for every check in the waiting loop. |
| [[screen/wait_for_text\|wait_for_text.py]] | Takes a fresh screenshot with `ImageGrab.grab(...)` for every OCR check in the loop. |
| [[system/screenshot_save\|screenshot_save.py]] | `ImageGrab.grab(bbox=..., all_screens=True).convert("RGB").save(path)` captures the whole desktop and writes a PNG. Without a path the file goes to `Pictures/Screenshots` named by date and time; `_1`, `_2` ... are added when two are taken ... |
| [[tests/test_screen\|test_screen.py]] | Uses Pillow to grab a known test picture, to save a template image for `find_image`, and to open saved files and check their size. |
| [[tests/test_system\|test_system.py]] | Opens the saved screenshot with `Image.open` to check it is a real picture of the right size. |

## Related concepts
[[06 - Concepts/Screen coordinates and DPI|Screen coordinates and display scaling (DPI)]] · [[06 - Concepts/OpenCV and NumPy|OpenCV and NumPy (finding a picture on the screen)]] · [[06 - Concepts/OCR (Windows built-in)|OCR with the Windows built-in engine]]

## Where to learn more
Pillow documentation: `ImageGrab`, `Image`. (Search for that name; the official documentation is the reference.)
