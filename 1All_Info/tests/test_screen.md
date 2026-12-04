---
title: "test_screen.py"
aliases:
  - "test_screen.py"
  - "test_screen"
type: "test-file"
path: "tests/test_screen.py"
source: "C:\\Users\\samir\\OneDrive\\Desktop\\BBT\\Voice-Controlled PC Assistant\\tests\\test_screen.py"
lines: 375
tests: 96
covers: "screen"
concepts:
  - "[[06 - Concepts/Pillow]]"
  - "[[06 - Concepts/pytest]]"
  - "[[06 - Concepts/time - pausing and polling]]"
tags:
  - "voice-pc-assistant"
  - "tests"
  - "folder/screen"
---
# test_screen.py

> Draws a known picture (a red square and text) and checks screenshots, pixel colours, OCR words and boxes, find_text, find_image, the wait functions with late-appearing content, and all region/threshold errors.

**96 tests.** Run just this file with `python -B -m pytest tests/test_screen.py`.

## What it covers
Draws a known picture (a red square and text) and checks screenshots, pixel colours, OCR words and boxes, find_text, find_image, the wait functions with late-appearing content, and all region/threshold errors.

## Fixtures and helpers
| Name | What it is |
|---|---|
| `template` | - |

## Test functions
A function with several cases (written as `parametrize`) runs once per case, so the number of cases can be larger than the number of functions.

| Test | Cases | Note |
|---|---|---|
| `test_screen_size_structure` | 1 |  |
| `test_monitors_list` | 1 |  |
| `test_screenshot_full_screen` | 1 |  |
| `test_screenshot_region_and_monitor` | 1 |  |
| `test_screenshot_region_partly_off_screen_does_not_crash` | 1 |  |
| `test_screenshot_saves_png` | 1 |  |
| `test_screenshot_save_errors` | 1 |  |
| `test_screenshot_missing_monitor` | 3 |  |
| `test_screenshot_monitor_must_be_a_number` | 1 |  |
| `test_bad_region_shape` | 7 |  |
| `test_empty_region` | 5 |  |
| `test_pixel_colour_of_known_square` | 1 |  |
| `test_pixel_colours` | 4 |  |
| `test_pixel_outside_screen_is_none` | 4 |  |
| `test_pixel_bad_coordinates` | 3 |  |
| `test_read_text_finds_the_words_with_positions` | 1 |  |
| `test_read_text_blank_area` | 1 |  |
| `test_read_text_scale` | 1 |  |
| `test_read_text_two_lines` | 1 |  |
| `test_read_text_mixed_hindi_text_does_not_crash` | 1 | The English OCR engine cannot read Hindi (add the Hindi language pack to Windows for that). |
| `test_read_text_bad_scale` | 5 |  |
| `test_read_text_bad_language` | 1 |  |
| `test_read_text_tiny_region` | 1 |  |
| `test_find_text_returns_clickable_centre` | 1 |  |
| `test_find_text_variants_case_insensitive_and_partial` | 8 |  |
| `test_find_text_case_sensitive_option` | 1 |  |
| `test_find_text_not_found_is_none` | 4 |  |
| `test_find_text_empty_or_wrong_type` | 6 |  |
| `test_find_text_phrase_box_covers_all_words` | 1 |  |
| `test_find_all_text_several_matches_in_reading_order` | 1 |  |
| `test_find_text_only_looks_inside_the_region` | 1 |  |
| `test_find_image_finds_the_exact_spot` | 1 |  |
| `test_find_image_inside_region_only` | 1 |  |
| `test_find_image_not_on_screen` | 1 |  |
| `test_find_image_template_bigger_than_region` | 1 |  |
| `test_find_image_thresholds` | 5 |  |
| `test_find_image_bad_threshold` | 6 |  |
| `test_find_image_missing_file` | 1 |  |
| `test_find_image_file_that_is_not_an_image` | 1 |  |
| `test_find_image_folder_instead_of_file` | 1 |  |
| `test_find_image_bad_region` | 1 |  |
| `test_wait_for_text_returns_at_once_when_present` | 1 |  |
| `test_wait_for_text_that_appears_later` | 1 |  |
| `test_wait_for_text_timeout_returns_none` | 1 |  |
| `test_wait_for_text_zero_timeout_checks_once` | 1 |  |
| `test_wait_for_text_bad_arguments` | 1 |  |
| `test_wait_for_image_present_later_and_missing` | 1 |  |
| `test_wait_for_image_bad_arguments` | 1 |  |

<!-- concepts:start -->
## Concepts explained

> [!info] What this section is
> It explains, in plain language, every tool, library and Windows idea this file relies on. For each one you get **what it is**, then **exactly how this file uses it**, with the real lines of code. Longer versions with examples and common mistakes are in the concept notes (folder `06 - Concepts`).

**In this file:** [[06 - Concepts/Pillow|Pillow (images and screenshots)]] · [[06 - Concepts/pytest|pytest (the test framework)]] · [[06 - Concepts/time - pausing and polling|time: pausing and polling]]

### 1. Pillow (images and screenshots)

**What it is.** Pillow is the Python imaging library (imported as `PIL`). `ImageGrab.grab(bbox)` copies the pixels of a rectangle from the screen into an *image object*. That object can be converted (`.convert("RGB")`), resized, saved to a file (the format follows the file extension: `.png`, `.jpg`) or handed to other tools such as OpenCV. All screenshot and OCR features start here.

**How this file uses it.** Uses Pillow to grab a known test picture, to save a template image for `find_image`, and to open saved files and check their size.

**In the code:**

```python
# line 70
    assert Image.open(target).size == img.size == (64, 64)

# line 249
    pc_shot = __import__("PIL.ImageGrab", fromlist=["grab"]).grab(bbox=(x - 5, y - 5, x + w + 5, y + h + 5), all_screens=True)

# line 250
    pc_shot.save(path)

# line 268
    img = Image.new("RGB", (40, 40), (12, 200, 99))
```

*Full explanation with example and common mistakes: [[06 - Concepts/Pillow|Pillow]].*

### 2. pytest (the test framework)

**What it is.** pytest finds every function whose name starts with `test_` and runs it; a test passes if it finishes without a failed `assert` or an unexpected error. Around that simple idea it offers **fixtures** (prepared things a test can ask for by name), **parametrize** (run one test with many inputs), **monkeypatch** (temporarily replace something), `tmp_path` (a fresh temporary folder) and **marks** (labels such as `real`).

**How this file uses it.** 96 tests: `parametrize` over regions, thresholds and queries; `tmp_path` for saved screenshots and template images; `pytest.raises` for every error; the `lab` window draws the known picture.

**In the code:**

```python
# line 74
    with pytest.raises(FileNotFoundError):

# line 76
    with pytest.raises(ValueError):

# line 80
@pytest.mark.parametrize("monitor", [0, -1, 99])

# line 82
    with pytest.raises(ValueError):
```

*Full explanation with example and common mistakes: [[06 - Concepts/pytest|pytest]].*

### 3. time: pausing and polling

**What it is.** `time.sleep(seconds)` pauses the program, and `time.time()` reads the clock. Together they make two patterns used all over this project: a **short pause** so another program has time to react (for example 0.05 s after moving the cursor), and **polling** - checking something again and again until it is true or a deadline passes (for example waiting for a window to open).

**How this file uses it.** This file uses `time.time()` reads the clock to compute a deadline (`end = time.time() + timeout`).

**In the code:**

```python
# line 319
    start = time.time()

# line 321
    assert time.time() - start < 5

# line 329
    start = time.time()

# line 331
    assert found is not None and 1.0 < time.time() - start < 12

# line 337
    start = time.time()
```

*Full explanation with example and common mistakes: [[06 - Concepts/time - pausing and polling|time - pausing and polling]].*

<!-- concepts:end -->

## What it tests
The functions in the screen folder - see [[03 - Folder overviews/Folder - screen|Folder - screen]].

> [!example]- Full code of test_screen.py (375 lines)
> ```python
> """Screen reading: size, screenshot, pixel colour, OCR, find text/image, wait for text/image."""
> import os
> import time
>
> import pytest
>
>
> # ------------------------------------------------------------------ helpers
> def draw(lab, text="Send Message Now", colour="#ff0000"):
>     """Draw a red square and some big black text on the white canvas. Returns screen boxes."""
>     lab.canvas.delete("all")
>     lab.canvas.create_rectangle(10, 10, 60, 60, fill=colour, outline=colour)
>     lab.canvas.create_text(90, 80, text=text, font=("Arial", 26), anchor="w", fill="black")
>     lab.focus(lab.canvas)
>     lab.pump(0.4)
>     left, top = lab.canvas.winfo_rootx(), lab.canvas.winfo_rooty()
>     return {"square": (left + 10, top + 10, 50, 50), "canvas": (left, top, 400, 160), "origin": (left, top)}
>
>
> def canvas_region(lab):
>     lab.canvas.update_idletasks()
>     return (lab.canvas.winfo_rootx(), lab.canvas.winfo_rooty(), lab.canvas.winfo_width(), lab.canvas.winfo_height())
>
>
> # ----------------------------------------------------------- get_screen_size
> def test_screen_size_structure(pc):
>     info = pc.screen.get_screen_size()
>     assert set(info) == {"width", "height", "virtual", "monitors"}
>     assert isinstance(info["width"], int) and info["width"] >= 640
>     assert isinstance(info["height"], int) and info["height"] >= 480
>     assert len(info["virtual"]) == 4 and info["virtual"][2] >= info["width"]
>     assert len(info["monitors"]) >= 1
>
>
> def test_monitors_list(pc):
>     monitors = pc.screen.get_monitors()
>     assert [m["index"] for m in monitors] == list(range(1, len(monitors) + 1))
>     assert sum(1 for m in monitors if m["primary"]) == 1
>     primary = next(m for m in monitors if m["primary"])
>     assert (primary["width"], primary["height"]) == (pc.screen.get_screen_size()["width"], pc.screen.get_screen_size()["height"])
>     for m in monitors:
>         assert m["width"] > 0 and m["height"] > 0
>
>
> # ---------------------------------------------------------------- screenshot
> def test_screenshot_full_screen(pc):
>     img = pc.screen.screenshot()
>     assert img.size == tuple(pc.screen.get_screen_size()["virtual"][2:]) and img.mode == "RGB"
>
>
> def test_screenshot_region_and_monitor(pc):
>     assert pc.screen.screenshot(region=(10, 20, 100, 50)).size == (100, 50)
>     assert pc.screen.screenshot(region=[0, 0, 1, 1]).size == (1, 1)
>     m1 = pc.screen.get_monitors()[0]
>     assert pc.screen.screenshot(monitor=1).size == (m1["width"], m1["height"])
>
>
> def test_screenshot_region_partly_off_screen_does_not_crash(pc):
>     img = pc.screen.screenshot(region=(-50, -50, 200, 200))
>     assert img.size == (200, 200)
>     img = pc.screen.screenshot(region=(pc.screen.get_screen_size()["width"] - 10, 0, 100, 100))
>     assert img.size == (100, 100)
>
>
> def test_screenshot_saves_png(pc, tmp_path):
>     target = tmp_path / "shot.png"
>     img = pc.screen.screenshot(region=(0, 0, 64, 64), save_path=str(target))
>     assert target.exists() and target.stat().st_size > 100
>     from PIL import Image
>     assert Image.open(target).size == img.size == (64, 64)
>
>
> def test_screenshot_save_errors(pc, tmp_path):
>     with pytest.raises(FileNotFoundError):
>         pc.screen.screenshot(region=(0, 0, 10, 10), save_path=str(tmp_path / "missing_folder" / "a.png"))
>     with pytest.raises(ValueError):
>         pc.screen.screenshot(region=(0, 0, 10, 10), save_path=str(tmp_path / "a.notanimage"))
>
>
> @pytest.mark.parametrize("monitor", [0, -1, 99])
> def test_screenshot_missing_monitor(pc, monitor):
>     with pytest.raises(ValueError):
>         pc.screen.screenshot(monitor=monitor)
>
>
> def test_screenshot_monitor_must_be_a_number(pc):
>     with pytest.raises(TypeError):
>         pc.screen.screenshot(monitor="first")
>
>
> @pytest.mark.parametrize("region", [(1, 2, 3), (1, 2, 3, 4, 5), "0,0,10,10", (1, 2, "3", 4), (None, 0, 5, 5), 5, (True, 0, 5, 5)])
> def test_bad_region_shape(pc, region):
>     with pytest.raises(TypeError):
>         pc.screen.screenshot(region=region)
>
>
> @pytest.mark.parametrize("region", [(0, 0, 0, 10), (0, 0, 10, 0), (0, 0, -5, 10), (0, 0, 10, -5), (0, 0, 0, 0)])
> def test_empty_region(pc, region):
>     with pytest.raises(ValueError):
>         pc.screen.screenshot(region=region)
>
>
> # --------------------------------------------------------------- pixel colour
> def test_pixel_colour_of_known_square(pc, lab):
>     boxes = draw(lab)
>     x, y, w, h = boxes["square"]
>     assert pc.screen.get_pixel_color(x + w // 2, y + h // 2) == (255, 0, 0)
>     assert pc.screen.get_pixel_hex(x + w // 2, y + h // 2) == "#ff0000"
>     assert pc.screen.get_pixel_color(x + 100, y + 120) == (255, 255, 255)  # the white canvas around it
>
>
> @pytest.mark.parametrize("colour,rgb", [("#00ff00", (0, 255, 0)), ("#0000ff", (0, 0, 255)), ("#102030", (16, 32, 48)), ("#000000", (0, 0, 0))])
> def test_pixel_colours(pc, lab, colour, rgb):
>     boxes = draw(lab, colour=colour)
>     x, y, w, h = boxes["square"]
>     assert pc.screen.get_pixel_color(x + 25, y + 25) == rgb
>
>
> @pytest.mark.parametrize("x,y", [(-100, -100), (99999, 99999), (-1, 5), (5, -1)])
> def test_pixel_outside_screen_is_none(pc, x, y):
>     assert pc.screen.get_pixel_color(x, y) is None
>     assert pc.screen.get_pixel_hex(x, y) is None
>
>
> @pytest.mark.parametrize("bad", [None, "a", [1]])
> def test_pixel_bad_coordinates(pc, bad):
>     with pytest.raises((TypeError, ValueError)):
>         pc.screen.get_pixel_color(bad, 5)
>
>
> # ----------------------------------------------------------------- read_text
> def test_read_text_finds_the_words_with_positions(pc, lab):
>     boxes = draw(lab)
>     result = pc.screen.read_text(region=boxes["canvas"])
>     assert "Send Message Now" in result["text"]
>     words = result["lines"][0]["words"]
>     assert [w["text"] for w in words] == ["Send", "Message", "Now"]
>     left, top, width, height = boxes["canvas"]
>     for w in words:  # every word lies inside the region we read, in screen pixels
>         assert left <= w["x"] and w["x"] + w["width"] <= left + width
>         assert top <= w["y"] and w["y"] + w["height"] <= top + height
>     assert words[0]["x"] < words[1]["x"] < words[2]["x"]
>
>
> def test_read_text_blank_area(pc, lab):
>     lab.canvas.delete("all")
>     lab.pump(0.3)
>     result = pc.screen.read_text(region=canvas_region(lab))
>     assert result == {"text": "", "lines": []}
>
>
> def test_read_text_scale(pc, lab):
>     boxes = draw(lab)
>     assert "Message" in pc.screen.read_text(region=boxes["canvas"], scale=2)["text"]
>     assert "Message" in pc.screen.read_text(region=boxes["canvas"], scale=0.75)["text"]
>
>
> def test_read_text_two_lines(pc, lab):
>     boxes = draw(lab, text="First line\nSecond line")
>     result = pc.screen.read_text(region=boxes["canvas"])
>     assert len(result["lines"]) == 2 and "First" in result["lines"][0]["text"] and "Second" in result["lines"][1]["text"]
>
>
> def test_read_text_mixed_hindi_text_does_not_crash(pc, lab):
>     """The English OCR engine cannot read Hindi (add the Hindi language pack to Windows for that).
>     It must not crash: it returns a normal result, possibly empty."""
>     boxes = draw(lab, text="Hello \u0928\u092e\u0938\u094d\u0924\u0947")
>     result = pc.screen.read_text(region=boxes["canvas"])
>     assert set(result) == {"text", "lines"} and isinstance(result["text"], str)
>
>
> @pytest.mark.parametrize("scale", [0, -1, True, "2", None])
> def test_read_text_bad_scale(pc, scale):
>     with pytest.raises(ValueError):
>         pc.screen.read_text(region=(0, 0, 50, 50), scale=scale)
>
>
> def test_read_text_bad_language(pc):
>     with pytest.raises(RuntimeError):
>         pc.screen.read_text(region=(0, 0, 50, 50), lang="xx-not-a-language")
>
>
> def test_read_text_tiny_region(pc):
>     assert pc.screen.read_text(region=(0, 0, 1, 1))["text"] == ""
>
>
> # ----------------------------------------------------------------- find_text
> def test_find_text_returns_clickable_centre(pc, lab):
>     boxes = draw(lab)
>     x, y = pc.screen.find_text("Message", region=boxes["canvas"])
>     left, top = boxes["origin"]
>     assert left + 90 <= x <= left + 400 and top + 50 <= y <= top + 110
>     pc.mouse.click(x, y)
>     lab.pump(0.3)
>     assert "<ButtonRelease-1>" in lab.names()  # the click landed inside our canvas
>
>
> @pytest.mark.parametrize("query", ["Send", "send", "SEND", "Message Now", "message now", "Mess", "Now", "end Mes"])
> def test_find_text_variants_case_insensitive_and_partial(pc, lab, query):
>     boxes = draw(lab)
>     assert pc.screen.find_text(query, region=boxes["canvas"]) is not None
>
>
> def test_find_text_case_sensitive_option(pc, lab):
>     boxes = draw(lab)
>     assert pc.screen.find_text("send", region=boxes["canvas"], case_sensitive=True) is None
>     assert pc.screen.find_text("Send", region=boxes["canvas"], case_sensitive=True) is not None
>
>
> @pytest.mark.parametrize("query", ["Nothing here", "zzzqqq", "Send Now", "Message Send"])
> def test_find_text_not_found_is_none(pc, lab, query):
>     boxes = draw(lab)
>     assert pc.screen.find_text(query, region=boxes["canvas"]) is None
>
>
> @pytest.mark.parametrize("query", ["", " ", "\t", None, 5, []])
> def test_find_text_empty_or_wrong_type(pc, query):
>     with pytest.raises(ValueError):
>         pc.screen.find_text(query, region=(0, 0, 50, 50))
>
>
> def test_find_text_phrase_box_covers_all_words(pc, lab):
>     boxes = draw(lab)
>     one = pc.screen.find_all_text("Message Now", region=boxes["canvas"])
>     assert len(one) == 1 and one[0]["text"] == "Message Now"
>     assert one[0]["width"] > pc.screen.find_all_text("Now", region=boxes["canvas"])[0]["width"]
>
>
> def test_find_all_text_several_matches_in_reading_order(pc, lab):
>     boxes = draw(lab, text="Go Go\nGo")
>     found = pc.screen.find_all_text("Go", region=boxes["canvas"])
>     assert len(found) == 3
>     assert found[0]["x"] < found[1]["x"] and abs(found[0]["y"] - found[1]["y"]) < 15 and found[2]["y"] > found[0]["y"] + 15
>
>
> def test_find_text_only_looks_inside_the_region(pc, lab):
>     boxes = draw(lab)
>     left, top, width, height = boxes["canvas"]
>     left_half = (left, top, 95, height)  # contains only the red square and the start of the text
>     assert pc.screen.find_text("Message", region=left_half) is None
>
>
> # ---------------------------------------------------------------- find_image
> @pytest.fixture
> def template(lab, tmp_path):
>     boxes = draw(lab)
>     x, y, w, h = boxes["square"]
>     path = tmp_path / "red square.png"  # a space in the path on purpose
>     pc_shot = __import__("PIL.ImageGrab", fromlist=["grab"]).grab(bbox=(x - 5, y - 5, x + w + 5, y + h + 5), all_screens=True)
>     pc_shot.save(path)
>     return {"path": str(path), "centre": (x + w // 2, y + h // 2), "boxes": boxes}
>
>
> def test_find_image_finds_the_exact_spot(pc, template):
>     x, y = pc.screen.find_image(template["path"])
>     assert abs(x - template["centre"][0]) <= 1 and abs(y - template["centre"][1]) <= 1
>
>
> def test_find_image_inside_region_only(pc, template, lab):
>     left, top, w, h = template["boxes"]["canvas"]
>     assert pc.screen.find_image(template["path"], region=(left, top, w, h)) is not None
>     assert pc.screen.find_image(template["path"], region=(left + 200, top, 150, 150)) is None  # square is not there
>
>
> def test_find_image_not_on_screen(pc, template, lab, tmp_path):
>     from PIL import Image
>     odd = tmp_path / "odd.png"
>     img = Image.new("RGB", (40, 40), (12, 200, 99))
>     for i in range(0, 40, 4):
>         for j in range(0, 40):
>             img.putpixel((i, j), (200, 10, 10 + i))
>     img.save(odd)
>     assert pc.screen.find_image(str(odd)) is None
>
>
> def test_find_image_template_bigger_than_region(pc, template):
>     assert pc.screen.find_image(template["path"], region=(0, 0, 5, 5)) is None
>
>
> @pytest.mark.parametrize("threshold", [0, 0.5, 0.99, 1, 0.8])
> def test_find_image_thresholds(pc, template, threshold):
>     result = pc.screen.find_image(template["path"], threshold=threshold)
>     assert result is not None or threshold == 1  # a perfect 1.0 match is allowed to fail by a rounding hair
>
>
> @pytest.mark.parametrize("threshold", [-0.1, 1.1, 2, "0.8", None, True])
> def test_find_image_bad_threshold(pc, template, threshold):
>     with pytest.raises(ValueError):
>         pc.screen.find_image(template["path"], threshold=threshold)
>
>
> def test_find_image_missing_file(pc, tmp_path):
>     with pytest.raises(FileNotFoundError):
>         pc.screen.find_image(str(tmp_path / "nope.png"))
>
>
> def test_find_image_file_that_is_not_an_image(pc, tmp_path):
>     fake = tmp_path / "fake.png"
>     fake.write_text("this is not a picture")
>     with pytest.raises((FileNotFoundError, ValueError)):
>         pc.screen.find_image(str(fake))
>
>
> def test_find_image_folder_instead_of_file(pc, tmp_path):
>     with pytest.raises((FileNotFoundError, PermissionError, OSError)):
>         pc.screen.find_image(str(tmp_path))
>
>
> def test_find_image_bad_region(pc, template):
>     with pytest.raises(TypeError):
>         pc.screen.find_image(template["path"], region=(1, 2, 3))
>     with pytest.raises(ValueError):
>         pc.screen.find_image(template["path"], region=(1, 2, 0, 3))
>
>
> # ---------------------------------------------------------- wait_for_text / image
> def test_wait_for_text_returns_at_once_when_present(pc, lab):
>     boxes = draw(lab)
>     start = time.time()
>     assert pc.screen.wait_for_text("Message", timeout=10, region=boxes["canvas"]) is not None
>     assert time.time() - start < 5
>
>
> def test_wait_for_text_that_appears_later(pc, lab):
>     lab.canvas.delete("all")
>     lab.pump(0.3)
>     region = canvas_region(lab)
>     lab.root.after(1500, lambda: lab.canvas.create_text(90, 80, text="Appeared Later", font=("Arial", 26), anchor="w"))
>     start = time.time()
>     found = lab.run(pc.screen.wait_for_text, "Appeared", timeout=15, interval=0.3, region=region)
>     assert found is not None and 1.0 < time.time() - start < 12
>
>
> def test_wait_for_text_timeout_returns_none(pc, lab):
>     lab.canvas.delete("all")
>     lab.pump(0.3)
>     start = time.time()
>     assert pc.screen.wait_for_text("never shows up", timeout=1.5, region=canvas_region(lab)) is None
>     assert 1.4 <= time.time() - start < 8
>
>
> def test_wait_for_text_zero_timeout_checks_once(pc, lab):
>     boxes = draw(lab)
>     assert pc.screen.wait_for_text("Message", timeout=0, region=boxes["canvas"]) is not None
>     assert pc.screen.wait_for_text("zzz", timeout=0, region=boxes["canvas"]) is None
>
>
> def test_wait_for_text_bad_arguments(pc):
>     with pytest.raises(ValueError):
>         pc.screen.wait_for_text("x", timeout=-1)
>     with pytest.raises(ValueError):
>         pc.screen.wait_for_text("", timeout=1)
>     with pytest.raises(TypeError):
>         pc.screen.wait_for_text("x", timeout=1, region=(1, 2))
>
>
> def test_wait_for_image_present_later_and_missing(pc, template, lab, tmp_path):
>     assert pc.screen.wait_for_image(template["path"], timeout=5) is not None
>     lab.canvas.delete("all")
>     lab.pump(0.4)
>     start = time.time()
>     assert pc.screen.wait_for_image(template["path"], timeout=1.2, interval=0.2) is None
>     assert 1.1 <= time.time() - start < 6
>     lab.root.after(1200, lambda: lab.canvas.create_rectangle(10, 10, 60, 60, fill="#ff0000", outline="#ff0000"))
>     found = lab.run(pc.screen.wait_for_image, template["path"], timeout=10, interval=0.2)
>     assert found is not None
>
>
> def test_wait_for_image_bad_arguments(pc, template, tmp_path):
>     with pytest.raises(ValueError):
>         pc.screen.wait_for_image(template["path"], timeout=-1)
>     with pytest.raises(FileNotFoundError):
>         pc.screen.wait_for_image(str(tmp_path / "nope.png"), timeout=0.2)
>     with pytest.raises(ValueError):
>         pc.screen.wait_for_image(template["path"], threshold=3)
> ```

See also: [[02 - Overview/Tests overview]] · [[02 - Overview/How to run]] · [[00 - MAIN INFO]]
