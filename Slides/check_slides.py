#!/usr/bin/env python3
"""
Slide style checker for the MLR1ILV beamer decks (12pt, 16:9, Madrid).
Rules: max 5 bullets per frame; every bullet fits on ONE rendered line.

Usage:  python3 check_slides.py session3-slides.tex [...]
Exit code 1 if any violation. Character budget per bullet (after stripping LaTeX):
  normalsize 82, small 95, footnotesize 108, scriptsize 125  (measured on this template;
  a bullet inside \begin{itemize} nested one level deeper loses ~6 chars).
"""
import re, sys

BUDGET = {"normal": 82, "small": 95, "footnotesize": 108, "scriptsize": 125}


def strip(t):
    t = re.sub(r"\\(textbf|emph|texttt|textit|good|bad|loopstep|textsc)\{([^{}]*)\}", r"\2", t)
    t = re.sub(r"\\(textbf|emph|texttt|textit|good|bad|loopstep|textsc)\{([^{}]*)\}", r"\2", t)
    t = re.sub(r"\$[^$]*\$", "xx", t)
    t = re.sub(r"\\[a-zA-Z]+\*?(\[[^\]]*\])?(\{[^{}]*\})?", "", t)
    t = t.replace("---", "—").replace("--", "–").replace("\\,", " ").replace("\\ ", " ").replace("~", " ")
    t = re.sub(r"[{}]", "", t)
    return re.sub(r"\s+", " ", t).strip()


def check(path):
    s = open(path, encoding="utf-8").read()
    frames = re.findall(r"\\begin\{frame\}(.*?)\\end\{frame\}", s, re.S)
    problems = []
    for n, f in enumerate(frames, 1):
        title = re.search(r"^\s*(?:\[[^\]]*\])?\{([^}]*)\}", f)
        title = strip(title.group(1)) if title else "(untitled)"
        size = "normal"
        for k in ("scriptsize", "footnotesize", "small"):
            if "\\" + k in f:
                size = k
                break
        items = re.split(r"\\item\b", f)[1:]
        items = [re.split(r"\\end\{(itemize|enumerate)\}", it)[0] for it in items]
        if len(items) > 5:
            problems.append(f"frame {n} '{title}': {len(items)} bullets (max 5)")
        for it in items:
            txt = strip(it)
            if len(txt) > BUDGET[size]:
                problems.append(f"frame {n} '{title}': bullet {len(txt)} chars > {BUDGET[size]} ({size}): {txt[:70]}…")
    return len(frames), problems


if __name__ == "__main__":
    bad = 0
    for p in sys.argv[1:]:
        nf, probs = check(p)
        print(f"== {p}: {nf} frames, {len(probs)} violations")
        for x in probs:
            print("   ", x)
        bad += len(probs)
    sys.exit(1 if bad else 0)
