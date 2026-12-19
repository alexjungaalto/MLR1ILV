#!/usr/bin/env python3
"""
Shrink the compiled slide decks in place with Ghostscript.

pdflatex embeds the same font subset several times per deck and writes uncompressed
object streams; a Ghostscript pass de-duplicates the fonts and keeps every JPEG as it is
(the slide images in assets/ are already sized for projection: 1400 px wide, ~200 kB).
Typical effect: session1-slides.pdf 650 kB -> 470 kB, the text-only decks -> ~150 kB.

Usage:  python3 shrink_pdfs.py session1-slides.pdf [...]      (default: all session decks)
Links, bookmarks and the text layer survive. Lint before shrinking, not after:
slide_lint.py reads the .tex, so the order no longer matters to it.
"""
import glob
import os
import shutil
import subprocess
import sys
import tempfile

GS = ["gs", "-q", "-dNOPAUSE", "-dBATCH", "-sDEVICE=pdfwrite", "-dPDFSETTINGS=/printer",
      "-dCompatibilityLevel=1.5", "-dColorImageResolution=200", "-dGrayImageResolution=200",
      "-dDownsampleColorImages=true", "-dColorImageDownsampleType=/Bicubic", "-dJPEGQ=85"]


def shrink(pdf: str) -> None:
    before = os.path.getsize(pdf)
    fd, tmp = tempfile.mkstemp(suffix=".pdf")
    os.close(fd)
    r = subprocess.run(GS + [f"-sOutputFile={tmp}", pdf], capture_output=True, text=True)
    if r.returncode != 0 or not os.path.getsize(tmp):
        os.remove(tmp)
        print(f"  !! {pdf}: ghostscript failed\n{r.stderr}")
        return
    after = os.path.getsize(tmp)
    if after < before:
        shutil.move(tmp, pdf)
        print(f"  {pdf:24s} {before/1024:7.0f} kB -> {after/1024:5.0f} kB")
    else:
        os.remove(tmp)
        print(f"  {pdf:24s} {before/1024:7.0f} kB (already small, left as is)")


if __name__ == "__main__":
    files = sys.argv[1:] or sorted(glob.glob("session*-slides.pdf"),
                                   key=lambda f: int(f[7:].split("-")[0]))
    if shutil.which("gs") is None:
        sys.exit("ghostscript (gs) not found: brew install ghostscript")
    for f in files:
        shrink(f)
