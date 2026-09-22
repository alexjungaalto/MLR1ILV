# MLR1ILV26 — Learning Diary

This repository **is your grade**. It is a running diary of your work in Machine
Learning 1. Each session you add one entry documenting a small model you built (with
an LLM's help) and — the part that actually counts — **how you verified it**.

> The scarce skill in this course is not *building* a model. An LLM writes the
> scikit-learn in seconds. The scarce skill is **judging whether the model is
> trustworthy** — catching leakage, dishonest metrics, contamination, a "great"
> accuracy that beats no sane baseline. This diary is where you prove you can do that.

---

## How it works

- The repo is **private**. Only **you** and the instructor (+ TA) can see it.
- Each teaching session has one **deliverable** (`M1`–`M10`). You fill in the matching
  entry in [`entries/`](entries/) and commit your code to [`src/`](src/).
- **Commit as you go, not at the end.** Your commit history is part of the story —
  it shows the *"got 99%, found the leak, fixed it, re-ran"* process actually happened.
  A repo that appears fully-formed in one commit the night before the deadline is a
  red flag, not a submission.
- AI use is **expected**, not banned. But an LLM cannot fake *your* verification story
  or a hand-traced metric — that is what earns the marks.

## Repository layout

```
.
├── README.md                 ← you are here
├── SETUP.md                  ← one-time setup (uv + VS Code); do this first
├── entries/                  ← one markdown entry per deliverable (the why-trail)
│   ├── _TEMPLATE.md          ← the skeleton; each M-entry already follows it
│   ├── M1-data-model-loss.md
│   ├── … M2 … M8 … M9-reinforcement-learning.md … M10-capstone.md
├── src/                      ← your Python (.py) — the runnable artifact
└── data/                     ← small data files / notes (large data stays out; see .gitignore)
```

## The weekly loop

1. **In class** you steer the LLM to build something on Krems / FMI weather.
2. **In `src/`** you keep the `.py` that runs (top-to-bottom, no hidden notebook state).
3. **In `entries/M?.md`** you write the why-trail: the prompts, what the model/LLM got
   wrong, how you caught it, why the final result is trustworthy, and a hand prediction.
4. **Commit + push.** Small, frequent commits with honest messages.

## What each entry is graded on (same rubric every time, 100 pts)

| Part | Pts | What it is |
|------|-----|------------|
| **Artifact** | 25 | code runs (12) · defensible result on **unseen** data (13) |
| **Why-trail** | 45 | names ≥1 real ML flaw / leakage risk (18) · states & **beats a sane baseline** / honest metric (15) · correct account of *why the model is trustworthy* (12) |
| **Predict / trace** | 30 | correct hand-predicted metric / confusion matrix, **or** correctly diagnosed & fixed a seeded flaw |

**Oral checkpoints:** randomly sampled, 5 min — you explain *your own* diary entry aloud.
This is the honesty backstop that lets us expect AI use rather than ban it.

## Ground rules

- **`.py`, not Jupyter.** Notebooks hide run-order — exactly where leakage hides. Your
  code must run top-to-bottom the same way every time. (VS Code `# %%` cells are fine.)
- **Never commit large data or secrets.** See [`.gitignore`](.gitignore).
- **Write honestly.** "The LLM's first answer leaked `rr` and I didn't notice for an hour"
  is worth *more* marks than a suspiciously clean story. The verification is the point.

---

*Full course plan: see the MLR1ILV course page on the LMS. Core reference: the Dictionary of
Applied Machine Learning — [dictionaryofml.org](https://dictionaryofml.org).*
