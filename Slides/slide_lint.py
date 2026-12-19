#!/usr/bin/env python3
"""
A linter for beamer decks. Reads a .tex file. Nothing else.

    python3 slide_lint.py session9-slides.tex
    python3 slide_lint.py session*-slides.tex --quiet

No compiled PDF, no LaTeX run, no network, no language model: it parses the source and
measures the bullets with a font metric table. Standard library only.

THE RULES

  B5  At most five bullets on a slide.
      Every \\item of the frame, over itemize and enumerate together, at every depth.

  B1  A bullet is one line.
      The width of the bullet is computed from the glyph widths of Helvetica, which is the
      metric TeX Gyre Heros clones, and compared against the width of the line it has to fit
      on. Both numbers are real: the line inside an itemize of this template is 380.93pt
      wide, and the font is 10.95pt at normalsize, so a normalsize bullet has 34.79 em.
      The estimate is good to a few percent, so a bullet within 3% of the limit is reported
      as a WARNING rather than an ERROR -- from the source alone it cannot be called.

  F1  A figure is the main part of its slide.
      A frame holding a figure must not also hold bullets, and the figures on a frame must
      together cover at least 45% of it -- several tiles in a row count as one picture.

WHAT IT CANNOT SEE
  Whether a frame overflows the slide vertically, and how a table or a tabular lays out.
  LaTeX reports the first as "Overfull \\vbox" in the .log and is the authority on both.

OPTING OUT, as a comment anywhere inside the frame:
      % slide-lint: ignore       skip this frame
      % slide-lint: allow B5     this frame may carry more than five bullets
      % slide-lint: allow B1     this frame's bullets may run long
      % slide-lint: allow F1     this frame may put bullets beside its figure

Exit code 1 if any ERROR was found. Warnings never fail the run.
"""
# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

MAX_BULLETS = 5
TOLERANCE = 0.03          # the width model is good to about this, so give it a band

# Measured from this template with \the\linewidth and \the\fontdimen6\font inside an itemize.
LINE_WIDTH_PT = 380.93
EM_PT = {"normal": 10.95, "small": 10.0, "footnotesize": 9.0, "scriptsize": 8.0}
CAPACITY = {k: LINE_WIDTH_PT / v for k, v in EM_PT.items()}      # in em, per font size

MIN_FIG_WIDTH = MIN_FIG_HEIGHT = 0.45

# Helvetica glyph widths in 1/1000 em. TeX Gyre Heros, this template's sans face, is a
# metric-compatible clone, so these are the real advance widths.
_W: dict[str, int] = {}
for _c, _w in [(" ", 278), ("!", 278), ('"', 355), ("#", 556), ("$", 556), ("%", 889),
               ("&", 667), ("'", 191), ("(", 333), (")", 333), ("*", 389), ("+", 584),
               (",", 278), ("-", 333), (".", 278), ("/", 278), (":", 278), (";", 278),
               ("<", 584), ("=", 584), (">", 584), ("?", 556), ("@", 1015), ("[", 278),
               ("\\", 278), ("]", 278), ("^", 469), ("_", 556), ("`", 333), ("{", 334),
               ("|", 260), ("}", 334), ("~", 584),
               ("\u2014", 1000), ("\u2013", 556), ("\u2022", 350), ("\u2026", 1000),
               ("\u201c", 333), ("\u201d", 333), ("\u2018", 222), ("\u2019", 222),
               ("\u00e4", 556), ("\u00f6", 556), ("\u00fc", 556), ("\u00df", 556),
               ("\u00c4", 667), ("\u00d6", 778), ("\u00dc", 722)]:
    _W[_c] = _w
for _c in "0123456789":
    _W[_c] = 556
for _c, _w in zip("ABCDEFGHIJKLMNOPQRSTUVWXYZ",
                  [667, 667, 722, 722, 667, 611, 778, 722, 278, 500, 667, 556, 833, 722,
                   778, 667, 778, 722, 667, 611, 722, 667, 944, 667, 667, 611]):
    _W[_c] = _w
for _c, _w in zip("abcdefghijklmnopqrstuvwxyz",
                  [556, 556, 500, 556, 556, 278, 556, 556, 222, 222, 500, 222, 833, 556,
                   556, 556, 556, 333, 500, 278, 556, 500, 722, 500, 500, 500]):
    _W[_c] = _w
DEFAULT_W = 556

SIZES = ("scriptsize", "footnotesize", "small", "normalsize")
FRAME = re.compile(r"\\begin\{frame\}(.*?)\\end\{frame\}", re.S)
TITLE = re.compile(r"^\s*(?:\[[^\]]*\])?\{([^}]*)\}")
GRAPHIC = re.compile(r"\\includegraphics\s*(?:\[([^\]]*)\])?\s*\{([^}]*)\}")
VERBATIM = re.compile(r"\\begin\{(lstlisting|verbatim)\}.*?\\end\{\1\}", re.S)
INLINE_SPAN = re.compile(r"\{\\(?:" + "|".join(SIZES) + r")\b")
TEXT_MACRO = re.compile(r"\\(textbf|emph|texttt|textit|good|bad|loopstep|textsc|mathrm|"
                        r"text|mbox)\{([^{}]*)\}")


# --------------------------------------------------------------------------- measuring
def drop_inline_spans(body: str) -> str:
    """Remove `{\\small ... }` groups: a size inside braces does not reach the bullets."""
    out, i = [], 0
    while i < len(body):
        m = INLINE_SPAN.search(body, i)
        if not m:
            out.append(body[i:])
            break
        out.append(body[i:m.start()])
        depth, j = 0, m.start()
        while j < len(body):                       # walk to the brace that closes the group
            if body[j] == "{":
                depth += 1
            elif body[j] == "}":
                depth -= 1
                if depth == 0:
                    break
            j += 1
        i = j + 1
    return "".join(out)


def math_em(src: str) -> float:
    """A dollar group renders as glyphs, not as its source characters.

    Every control sequence is one symbol, a super- or subscript is one small symbol, and
    what is left is counted at roughly the width of an italic letter.
    """
    s = re.sub(r"\\[a-zA-Z]+", "G", src)
    s = re.sub(r"[\^_]\s*\{[^{}]*\}|[\^_]\s*\S", "s", s)
    s = re.sub(r"[{}$\\]", "", s)
    return 0.52 * len(s.replace(" ", "")) + 0.28 * src.count(" ")


def em_width(item: str) -> float:
    """How wide this bullet is, in em of its own font size."""
    for _ in range(3):
        item = TEXT_MACRO.sub(r"\2", item)
    item = re.sub(r"\\hfill\b.*$", "", item, flags=re.S)   # pushed to the right, not wrapped
    total = 0.0
    for part in re.split(r"(\$[^$]*\$)", item):
        if part.startswith("$") and part.endswith("$") and len(part) > 1:
            total += math_em(part[1:-1])
            continue
        t = re.sub(r"\\[a-zA-Z]+\*?(\[[^\]]*\])?(\{[^{}]*\})?", "", part)
        t = (t.replace("---", "\u2014").replace("--", "\u2013")
              .replace("\\,", " ").replace("\\ ", " ").replace("~", " "))
        for esc in ("%", "&", "$", "_", "#"):
            t = t.replace("\\" + esc, esc)
        t = re.sub(r"[{}]", "", t)
        total += sum(_W.get(c, DEFAULT_W) for c in re.sub(r"\s+", " ", t)) / 1000.0
    return total


def readable(item: str) -> str:
    t = item
    for _ in range(3):
        t = TEXT_MACRO.sub(r"\2", t)
    t = re.sub(r"\$[^$]*\$", "·", t)
    t = re.sub(r"\\[a-zA-Z]+\*?(\[[^\]]*\])?(\{[^{}]*\})?", "", t)
    return re.sub(r"\s+", " ", re.sub(r"[{}]", "", t)).strip()


# --------------------------------------------------------------------------- parsing a frame
def bullets_with_context(body: str) -> list[tuple[str, str, float]]:
    """Each \\item with the font size and the column width that apply to it."""
    clean = drop_inline_spans(VERBATIM.sub("", body))
    out = []
    for m in re.finditer(r"\\item\b", clean):
        before = clean[:m.start()]
        size = "normal"
        for s in re.findall(r"\\(scriptsize|footnotesize|small|normalsize)\b", before):
            size = "normal" if s == "normalsize" else s
        opened = re.findall(r"\\begin\{column\}\{([\d.]+)\\(?:textwidth|linewidth)\}", before)
        closed = before.count("\\end{column}")
        frac = float(opened[closed]) if len(opened) > closed else 1.0
        tail = clean[m.end():]
        cut = re.search(r"\\item\b|\\end\{(itemize|enumerate)\}|\\begin\{(itemize|enumerate)\}",
                        tail)
        out.append((tail[:cut.start()] if cut else tail, size, frac))
    return out


def figures(body: str) -> list[tuple[str, float | None, float | None]]:
    found = []
    for opts, path in GRAPHIC.findall(body):
        mw = re.search(r"width\s*=\s*([\d.]+)\s*\\(textwidth|linewidth|paperwidth)", opts or "")
        mh = re.search(r"height\s*=\s*([\d.]+)\s*\\(textheight|paperheight)", opts or "")
        found.append((path.strip(),
                      float(mw.group(1)) if mw else None,
                      float(mh.group(1)) if mh else None))
    return found


# --------------------------------------------------------------------------- the checks
class Finding:
    def __init__(self, level, rule, deck, frame, title, message):
        self.level, self.rule, self.deck = level, rule, deck
        self.frame, self.title, self.message = frame, title, message

    def __str__(self):
        where = f"{self.deck}: frame {self.frame}"
        if self.title:
            where += f" '{self.title}'"
        return f"  [{self.level:5s}] {self.rule}  {where}\n           {self.message}"


def lint(path: Path, allow_all: set[str]) -> tuple[int, list[Finding]]:
    text = path.read_text(encoding="utf-8")
    frames = FRAME.findall(text)
    out: list[Finding] = []
    for n, body in enumerate(frames, 1):
        allow = set(re.findall(r"%\s*slide-lint:\s*(?:allow\s+)?(\w+)", body)) | allow_all
        if "ignore" in allow:
            continue
        m = TITLE.match(body)
        title = readable(m.group(1)) if m else ""
        items = bullets_with_context(body)
        figs = figures(body)

        if len(items) > MAX_BULLETS and "B5" not in allow:
            out.append(Finding("ERROR", "B5", path.name, n, title,
                               f"{len(items)} bullets; at most {MAX_BULLETS} belong on a slide"))

        if "B1" not in allow:
            for item, size, frac in items:
                limit = CAPACITY[size] * frac
                w = em_width(item)
                if w > limit * (1 + TOLERANCE):
                    out.append(Finding("ERROR", "B1", path.name, n, title,
                                       f"{w:.1f} em of {limit:.1f} available "
                                       f"({size}{'' if frac == 1 else f', {frac:g} column'}): "
                                       f"\"{readable(item)[:54]}\""))
                elif w > limit * (1 - TOLERANCE):
                    out.append(Finding("WARN", "B1", path.name, n, title,
                                       f"{w:.1f} em of {limit:.1f}, too close to call from "
                                       f"the source: \"{readable(item)[:46]}\""))

        if "F1" not in allow:
            if figs and items:
                out.append(Finding("ERROR", "F1", path.name, n, title,
                                   f"a figure and {len(items)} bullet(s) share this slide; "
                                   f"give the figure a frame of its own"))
            # several tiles in a row are one picture: judge the frame, not each tile
            total_w = sum(w or 0 for _, w, _ in figs)
            total_h = sum(h or 0 for _, _, h in figs)
            for name, w, h in figs:
                if not items and (w or h) and total_w < MIN_FIG_WIDTH \
                        and total_h < MIN_FIG_HEIGHT:
                    size = f"width {w:.2f}" if w else f"height {h:.2f}"
                    out.append(Finding("WARN", "F1", path.name, n, title,
                                       f"{name} at {size} of the slide: too small to be "
                                       f"the point of it"))
    return len(frames), out


def main() -> int:
    ap = argparse.ArgumentParser(description="Lint beamer decks from their source.")
    ap.add_argument("sources", nargs="+", metavar="FILE.tex")
    ap.add_argument("--quiet", action="store_true", help="print only decks with findings")
    ap.add_argument("--allow", default="", metavar="RULES",
                    help="rules to allow everywhere, e.g. F1,B5")
    args = ap.parse_args()
    allow_all = {a.strip() for a in args.allow.split(",") if a.strip()}

    errors = warns = 0
    for name in args.sources:
        path = Path(name)
        if not path.exists():
            print(f"== {name}: not found")
            errors += 1
            continue
        frames, found = lint(path, allow_all)
        n_err = sum(1 for f in found if f.level == "ERROR")
        errors += n_err
        warns += len(found) - n_err
        if found or not args.quiet:
            print(f"== {path.name}: {frames} frames, {n_err} error(s), "
                  f"{len(found) - n_err} warning(s)")
        for f in found:
            print(f)
    print(f"\n{errors} error(s), {warns} warning(s) over {len(args.sources)} deck(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
