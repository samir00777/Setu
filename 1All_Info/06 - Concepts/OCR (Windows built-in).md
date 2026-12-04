---
title: "OCR with the Windows built-in engine"
aliases:
  - "OCR with the Windows built-in engine"
  - "OCR (Windows built-in)"
type: "concept"
kind: "Windows"
used-in-files: 3
tags:
  - "voice-pc-assistant"
  - "concept"
---
# OCR with the Windows built-in engine

> OCR (optical character recognition) means reading text from a picture.

*Windows* · used by **3** files of this project · [[06 - Concepts/Concepts index|all concepts]] · Home: [[00 - MAIN INFO]]

## What it is
OCR (optical character recognition) means reading text from a picture. Windows 10/11 contains its own OCR engine, `Windows.Media.Ocr.OcrEngine`, which works fully **offline**. The project takes a screenshot, saves it as a PNG in a temporary folder, runs a small PowerShell script that decodes the PNG and gives it to the engine, and gets back every word with its position. Python then converts those positions to real screen pixels, so `find_text` can return a point you can click.

The engine's language comes from your Windows language list (`TryCreateFromUserProfileLanguages`) or from the `lang` argument (`TryCreateFromLanguage`). English works now; add a Windows language pack for Hindi.

The script prints one line per word: line number, word, x, y, width, height separated by TAB characters. Python groups the words by line and adds the region's origin (and undoes `scale`).

`scale` above 1 enlarges the picture first, which helps with tiny text.

Temporary files are always deleted in `finally`.

## How it fits together
```mermaid
flowchart LR
    A["Screenshot (Pillow)"] --> B["Temporary PNG file"]
    B --> C["PowerShell script"]
    C --> D["Windows OcrEngine"]
    D --> E["words + positions (tab separated text)"]
    E --> F["Python: lines, boxes, screen pixels"]
```

## A small example
```python
import pc_control as pc

result = pc.screen.read_text(region=(0, 0, 800, 600))
print(result["text"])
x, y = pc.screen.find_text("Send")      # the centre of the word, ready for pc.mouse.click(x, y)
```

## Common mistakes and limits
- Text in a language without an installed pack is not read (but does not crash).
- Very small or low-contrast text is read badly; use `scale=2` or a larger font.

## How this project uses it
| File | How it uses it |
|---|---|
| [[screen/find_text\|find_text.py]] | Uses the OCR result to search: `find_all_text` goes through every line, tries every run of neighbouring words and compares it with the wanted text (ignoring case unless asked). |
| [[screen/read_text\|read_text.py]] | This is the complete OCR pipeline: screenshot (Pillow) -&gt; temporary PNG -&gt; PowerShell script -&gt; `OcrEngine` -&gt; words with rectangles -&gt; Python groups them into lines and converts positions to screen pixels (adds the region's origin, undoes ... |
| [[screen/wait_for_text\|wait_for_text.py]] | Repeats the OCR search every `interval` seconds until the text is found or the timeout is over. |

## Related concepts
[[06 - Concepts/Windows PowerShell|Windows PowerShell]] · [[06 - Concepts/subprocess|subprocess]] · [[06 - Concepts/Pillow|Pillow (images and screenshots)]] · [[06 - Concepts/tempfile|tempfile (temporary folders)]] · [[06 - Concepts/Screen coordinates and DPI|Screen coordinates and display scaling (DPI)]]

## Where to learn more
Microsoft Learn: Windows.Media.Ocr.OcrEngine. (Search for that name; the official documentation is the reference.)
