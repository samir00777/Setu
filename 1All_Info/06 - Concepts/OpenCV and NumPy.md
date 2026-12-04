---
title: "OpenCV and NumPy (finding a picture on the screen)"
aliases:
  - "OpenCV and NumPy (finding a picture on the screen)"
  - "OpenCV and NumPy"
type: "concept"
kind: "Third-party libraries (`cv2`, `numpy`)"
used-in-files: 2
tags:
  - "voice-pc-assistant"
  - "concept"
---
# OpenCV and NumPy (finding a picture on the screen)

> `find_image` searches the screen for a small picture (an icon or a button) using OpenCV's *template matching*.

*Third-party libraries (`cv2`, `numpy`)* · used by **2** files of this project · [[06 - Concepts/Concepts index|all concepts]] · Home: [[00 - MAIN INFO]]

## What it is
`find_image` searches the screen for a small picture (an icon or a button) using OpenCV's *template matching*. The screen and the template are turned into arrays of numbers by NumPy; `cv2.matchTemplate` slides the template over every position of the screenshot and scores how well they match (0 = no match, 1 = perfect); `cv2.minMaxLoc` finds the best position. If the best score reaches the `threshold` (default 0.8) the centre of that spot is returned.

**Method `TM_CCOEFF_NORMED`:** a normalised correlation score, which does not change when the whole picture is slightly brighter or darker.

**Colour order.** Pillow gives RGB, OpenCV expects BGR, so the screenshot is converted with `cv2.cvtColor`.

**Reading the template file.** `np.fromfile` + `cv2.imdecode` is used instead of `cv2.imread` so paths with spaces or non-English letters work.

**Limits.** The template must be the same size as it appears on screen; different scaling or rotation will not match. A template bigger than the region simply returns `None`.

## A small example
```python
import cv2, numpy as np
from PIL import ImageGrab

screen = cv2.cvtColor(np.array(ImageGrab.grab()), cv2.COLOR_RGB2BGR)
template = cv2.imdecode(np.fromfile("icon.png", dtype=np.uint8), cv2.IMREAD_COLOR)
scores = cv2.matchTemplate(screen, template, cv2.TM_CCOEFF_NORMED)
_, best, _, (left, top) = cv2.minMaxLoc(scores)
print(best, left, top)        # best score and the top-left corner of the match
```

## Common mistakes and limits
- Take the template with `screenshot()` on the same PC and the same display scaling.
- Animated or semi-transparent icons match poorly.

## How this project uses it
| File | How it uses it |
|---|---|
| [[screen/find_image\|find_image.py]] | Reads the template with `cv2.imdecode(np.fromfile(path, dtype=np.uint8), cv2.IMREAD_COLOR)`, converts the screenshot to BGR with `cv2.cvtColor`, runs `cv2.matchTemplate(screen, template, cv2.TM_CCOEFF_NORMED)` and `cv2.minMaxLoc` to get ... |
| [[screen/wait_for_image\|wait_for_image.py]] | Contains the same `find_image` code and repeats it every `interval` seconds until the picture is found or the timeout ends. |

## Related concepts
[[06 - Concepts/Pillow|Pillow (images and screenshots)]] · [[06 - Concepts/Screen coordinates and DPI|Screen coordinates and display scaling (DPI)]]

## Where to learn more
OpenCV documentation: template matching; NumPy documentation: `numpy.array`. (Search for that name; the official documentation is the reference.)
