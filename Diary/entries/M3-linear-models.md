# M3 — Linear Models (+ full hand-built GD)

> **The task (1 line):** Build a logistic-regression wet/dry classifier that beats a stated baseline (honest metric + confusion matrix); then **read and steer a plain gradient-descent loop, hand-built, that fits the model** — say what one step changes.
>
> **My code:** `src/<file>.py` &nbsp;·&nbsp; **Time spent:** <~h> &nbsp;·&nbsp; **Date:** <yyyy-mm-dd>

Fill in every section below. Keep it short and honest — 1–2 short paragraphs per section
is plenty. The verification story is what earns marks, not polish.

---

## 1. Artifact — what I built (→ 25 pts)

- What the code does, in one or two sentences.
- Does it run top-to-bottom? `uv run src/<file>.py` → paste the key output (the number,
  the metric, the plot filename).
- What result did it produce **on data the model never saw**?

## 2. Why-trail — how I verified it (→ 45 pts)

**(a) The prompts I used.** Paste the key prompt(s) you gave the LLM (trim to the useful bits).

**(b) What the LLM / model got wrong — or could get wrong.** Name **at least one real ML
flaw or leakage risk** you looked for. Did you find it? (leaked feature? shuffled time
series? scaler fitted before the split? missing `-1.0` handling? no baseline?)

**(c) How I caught it.** The concrete check — the command you ran, the comparison you made,
the number that gave it away.

**(d) Baseline & honest metric.** What trivial baseline did you compare against (e.g.
"always predict dry")? Did your model **beat it**? Which metric did you report and **why
that one** (why not plain `accuracy`)?

**(e) Why the final result is trustworthy.** Make the case. What would still make you
hesitate to trust it in the real world (the wine business / the flood office)?

## 3. Predict / trace — my mental model (→ 30 pts)

Before running (or on a snippet the instructor provides): **predict the output by hand** —
the metric, the confusion-matrix shape, or which line is buggy — *then* run and compare.
Write both your prediction and what actually happened, and explain any gap.

---

*Dictionary terms this entry uses:* `logreg` · `classification` · `cm` · `accuracy` · `baseline` · `gd` · `stochGD` · `learnrate` — see dictionaryofml.org
