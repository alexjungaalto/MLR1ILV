# M5 — Non-Linear Models (deep nets + decision trees)

> **The task (1 line):** Steer **one small neural net** and **one decision tree**; verify neither is just memorizing (train-vs-val gap) — and write a note on **which "nice property" of linear regression each one gives up** (deep nets keep gradient descent, but on a *non-convex* loss; trees drop GD entirely for a combinatorial *search*).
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

**Also (the through-line):** in one or two sentences, name **which property linear regression
had that each model gives up.** Linreg: a convex loss GD solves to the *global* optimum, unique
weights you can read off. The neural net: still trained by (sub-)gradient descent, but the loss
is *non-convex* — no global-optimum guarantee, two runs can land differently. The decision tree:
no gradient at all — it is grown by a *greedy search* over splits, so there is no "optimizer
step" to read. Which of these made each model *harder to verify*?

---

*Dictionary terms this entry uses:* `neuralnet` · `decisiontree` · `gd` · `stochGD` · `learnrate` — see dictionaryofml.org
