---
title: "Smooth movement (the smoothstep curve)"
aliases:
  - "Smooth movement (the smoothstep curve)"
  - "Smoothstep movement"
type: "concept"
kind: "Maths"
used-in-files: 2
tags:
  - "voice-pc-assistant"
  - "concept"
---
# Smooth movement (the smoothstep curve)

> A human hand does not move at constant speed: it starts slowly, is fastest in the middle and slows down at the end.

*Maths* · used by **2** files of this project · [[06 - Concepts/Concepts index|all concepts]] · Home: [[00 - MAIN INFO]]

## What it is
A human hand does not move at constant speed: it starts slowly, is fastest in the middle and slows down at the end. To look and behave the same way, `move` and `drag` do not step the cursor in equal jumps. They bend the progress value `t` (which goes from 0 to 1) with the **smoothstep** formula `t*t*(3 - 2*t)`. Drag-and-drop, hover menus and sliders only react correctly when they see the cursor *travel*, not jump.

Example with `t` going 0, 0.25, 0.5, 0.75, 1: the bent values are 0, 0.156, 0.5, 0.844, 1. The curve is flat at both ends (slow start, slow stop) and steepest in the middle.

At each step the point is `start + (target - start) * bent_t`. About 100 steps per second are used, with a short sleep between them.

## A small example
```python
def smoothstep(t):
    return t * t * (3 - 2 * t)

for t in (0, 0.25, 0.5, 0.75, 1):
    print(t, round(smoothstep(t), 3))     # 0 0.0 / 0.25 0.156 / 0.5 0.5 / 0.75 0.844 / 1 1.0
```

## Key things to know
| t | smoothstep(t) |
|---|---|
| 0 | 0 |
| 0.25 | 0.156 |
| 0.5 | 0.5 |
| 0.75 | 0.844 |
| 1 | 1 |

## Common mistakes and limits
- A very short duration gives few steps (minimum 2), so the movement can look like a jump.

## How this project uses it
| File | How it uses it |
|---|---|
| [[mouse/drag\|drag.py]] | The drag uses the same smooth movement as `move`: about 100 steps per second with `t = t * t * (3 - 2 * t)` between the press and the release. |
| [[mouse/move\|move.py]] | With `duration > 0`: `steps = max(2, int(duration * 100))`, and in each step `t = i / steps; t = t * t * (3 - 2 * t)` bends the progress. |

## Related concepts
[[06 - Concepts/Mouse events|Mouse events (mouse_event)]] · [[06 - Concepts/time - pausing and polling|time: pausing and polling]]

## Where to learn more
Search: smoothstep interpolation. (Search for that name; the official documentation is the reference.)
