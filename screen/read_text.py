"""read_text.py - OCR: read the text on the screen, with the position of every word.

Standalone file. Run it with:  python read_text.py
Fully offline: uses the OCR engine that is built into Windows 10/11 (no install,
no internet, no API). Needs Pillow (already installed).
The OCR language is taken from your Windows language list (English works now).
To add one: Settings > Time & language > Language & region > add a language.

read_text()                              -> whole screen
read_text(region=(x, y, width, height))  -> only that rectangle
Returns {'text': 'all text', 'lines': [ {'text', 'x', 'y', 'width', 'height',
         'words': [ {'text', 'x', 'y', 'width', 'height'}, ... ]}, ... ]}
x, y are SCREEN pixels of the top-left corner, so they can be used with click().
"""
import ctypes
import os
import subprocess
import tempfile

from PIL import ImageGrab

user32 = ctypes.windll.user32
try:
    ctypes.windll.shcore.SetProcessDpiAwareness(2)  # real pixels on high-DPI screens
except Exception:
    pass

OCR_SCRIPT = r"""
param([string]$Path, [string]$Lang)
[Console]::OutputEncoding = [System.Text.Encoding]::UTF8
Add-Type -AssemblyName System.Runtime.WindowsRuntime
$asTask = ([System.WindowsRuntimeSystemExtensions].GetMethods() | Where-Object {
    $_.Name -eq 'AsTask' -and $_.GetParameters().Count -eq 1 -and
    $_.GetParameters()[0].ParameterType.Name -eq 'IAsyncOperation`1' })[0]
function Await($op, $type) {
    $task = $asTask.MakeGenericMethod($type).Invoke($null, @($op))
    $task.Wait(-1) | Out-Null
    $task.Result
}
[void][Windows.Storage.StorageFile,Windows.Storage,ContentType=WindowsRuntime]
[void][Windows.Media.Ocr.OcrEngine,Windows.Foundation.UniversalApiContract,ContentType=WindowsRuntime]
[void][Windows.Graphics.Imaging.BitmapDecoder,Windows.Graphics.Imaging,ContentType=WindowsRuntime]
if ($Lang) {
    $engine = [Windows.Media.Ocr.OcrEngine]::TryCreateFromLanguage([Windows.Globalization.Language]::new($Lang))
} else {
    $engine = [Windows.Media.Ocr.OcrEngine]::TryCreateFromUserProfileLanguages()
}
if (-not $engine) { [Console]::Error.WriteLine('NO_OCR_LANGUAGE'); exit 2 }
$file = Await ([Windows.Storage.StorageFile]::GetFileFromPathAsync($Path)) ([Windows.Storage.StorageFile])
$stream = Await ($file.OpenAsync([Windows.Storage.FileAccessMode]::Read)) ([Windows.Storage.Streams.IRandomAccessStream])
$decoder = Await ([Windows.Graphics.Imaging.BitmapDecoder]::CreateAsync($stream)) ([Windows.Graphics.Imaging.BitmapDecoder])
$bitmap = Await ($decoder.GetSoftwareBitmapAsync()) ([Windows.Graphics.Imaging.SoftwareBitmap])
$result = Await ($engine.RecognizeAsync($bitmap)) ([Windows.Media.Ocr.OcrResult])
$i = 0
foreach ($line in $result.Lines) {
    foreach ($w in $line.Words) {
        $r = $w.BoundingRect
        Write-Output ("{0}`t{1}`t{2}`t{3}`t{4}`t{5}" -f $i, $w.Text, [int]$r.X, [int]$r.Y, [int]$r.Width, [int]$r.Height)
    }
    $i++
}
"""



def check_region(region):
    if region is None:
        return
    if (not isinstance(region, (tuple, list)) or len(region) != 4
            or not all(isinstance(v, (int, float)) and not isinstance(v, bool) for v in region)):
        raise TypeError("region must be (x, y, width, height), got %r" % (region,))
    if region[2] <= 0 or region[3] <= 0:
        raise ValueError("region width and height must be above 0, got %r" % (region,))


def read_text(region=None, lang=None, scale=1):
    """OCR the screen. `scale` > 1 enlarges the picture first (helps with tiny text)."""
    if isinstance(scale, bool) or not isinstance(scale, (int, float)) or scale <= 0:
        raise ValueError("scale must be a number above 0, got %r" % (scale,))
    check_region(region)
    if region is None:
        region = (user32.GetSystemMetrics(76), user32.GetSystemMetrics(77),
                  user32.GetSystemMetrics(78), user32.GetSystemMetrics(79))
    rx, ry, rw, rh = region
    image = ImageGrab.grab(bbox=(rx, ry, rx + rw, ry + rh), all_screens=True).convert("RGB")
    if scale != 1:
        image = image.resize((int(rw * scale), int(rh * scale)))

    folder = tempfile.mkdtemp()
    png, ps1 = os.path.join(folder, "shot.png"), os.path.join(folder, "ocr.ps1")
    image.save(png)
    with open(ps1, "w", encoding="utf-8-sig") as f:
        f.write(OCR_SCRIPT)
    try:
        run = subprocess.run(
            ["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", ps1, png, lang or ""],
            capture_output=True, timeout=60,
        )
    finally:
        for p in (png, ps1):
            try:
                os.remove(p)
            except OSError:
                pass
        try:
            os.rmdir(folder)
        except OSError:
            pass
    if run.returncode == 2:
        raise RuntimeError("No OCR language installed. Add one in Windows Settings > Language.")
    if run.returncode != 0:
        raise RuntimeError("OCR failed: " + run.stderr.decode("utf-8", "replace")[:300])

    lines = {}
    for row in run.stdout.decode("utf-8", "replace").splitlines():
        parts = row.split("\t")
        if len(parts) != 6:
            continue
        idx, text, x, y, w, h = parts
        word = {
            "text": text,
            "x": rx + round(int(x) / scale), "y": ry + round(int(y) / scale),
            "width": round(int(w) / scale), "height": round(int(h) / scale),
        }
        lines.setdefault(int(idx), []).append(word)

    out = []
    for idx in sorted(lines):
        words = lines[idx]
        left = min(w["x"] for w in words)
        top = min(w["y"] for w in words)
        right = max(w["x"] + w["width"] for w in words)
        bottom = max(w["y"] + w["height"] for w in words)
        out.append({
            "text": " ".join(w["text"] for w in words),
            "x": left, "y": top, "width": right - left, "height": bottom - top,
            "words": words,
        })
    return {"text": "\n".join(l["text"] for l in out), "lines": out}


if __name__ == "__main__":
    result = read_text()
    print(result["text"][:1500])
    print("---", len(result["lines"]), "lines found")
