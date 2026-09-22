#!/usr/bin/env python3
"""
Rendered one-line check: reads the compiled PDF via `pdftotext -layout` and reports every
bullet (• or "n.") that continues onto a second line. Complements check_slides.py, which
only estimates from the .tex source.
Usage: python3 check_rendered.py session3-slides.pdf [...]
"""
import re, subprocess, sys

BULLET = re.compile(r"^\s{2,}(•|\d+\.)\s+\S")


def check(pdf):
    txt = subprocess.run(["pdftotext", "-layout", pdf, "-"], capture_output=True, text=True).stdout
    pages = txt.split("\f")
    hits = []
    for pn, page in enumerate(pages, 1):
        lines = page.split("\n")
        title = next((l.strip() for l in lines if l.strip()), "")
        for i, l in enumerate(lines[:-1]):
            if BULLET.match(l):
                nxt = lines[i + 1]
                if nxt.strip() and not BULLET.match(nxt) and (len(nxt) - len(nxt.lstrip())) >= (len(l) - len(l.lstrip())) + 2:
                    # continuation line indented at least like the bullet text
                    hits.append((pn, title, l.strip()[:60], nxt.strip()[:40]))
    return len(pages) - 1, hits


if __name__ == "__main__":
    total = 0
    for pdf in sys.argv[1:]:
        n, hits = check(pdf)
        print(f"== {pdf}: {n} pages, {len(hits)} wrapped bullets")
        for pn, t, a, b in hits:
            print(f"   p{pn} '{t[:40]}': {a} … ↵ {b}")
        total += len(hits)
    sys.exit(1 if total else 0)
