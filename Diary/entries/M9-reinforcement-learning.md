# M9 — Reinforcement Learning (reward, not labels)

> **The task (1 line):** Take your weather forecaster into the setting where **you never see the right answer** — days arrive one at a time (online learning), and instead of the true label you only get a **reward** (a user says the forecast was "good"/"bad"). Reframe learning as *building a loss out of reward*, and verify **whether the reward is an honest proxy** for a good forecast — or something the agent can game.
>
> **My code:** `src/<file>.py` &nbsp;·&nbsp; **Time spent:** <~h> &nbsp;·&nbsp; **Date:** <yyyy-mm-dd>

Fill in every section below. Keep it short and honest — 1–2 short paragraphs per section
is plenty. The verification story is what earns marks, not polish.

---

## 1. Artifact — what I built (→ 25 pts)

- What the code does, in one or two sentences. (Expected shape: an **online loop** over the
  weather stream that first minimises a per-point loss with the label visible, then a **second
  loop** where the label is hidden and only a scalar **reward** arrives.)
- Does it run top-to-bottom? `uv run src/<file>.py` → paste the key output (the reward curve /
  running accuracy, the plot filename).
- What did the agent learn **from reward alone**, and how does it compare to the label-supervised
  version on the same held-out days?

## 2. Why-trail — how I verified it (→ 45 pts)

**(a) The prompts I used.** Paste the key prompt(s) you gave the LLM (trim to the useful bits).

**(b) Reward ≠ loss: what could go wrong.** A reward is a **noisy, possibly mis-specified
estimate of negative loss.** Name the specific risk you looked for: is the reward **honest**
(it goes up only when the forecast is genuinely better), or can the agent **score well without
forecasting well** (reward hacking)? Point at the exact place the two could come apart.

**(c) How I caught it.** The concrete check — e.g. you compared *reward earned* against a
*true* forecast-quality metric on held-out days and found the agent maximised reward while the
true metric stagnated (or vice-versa). Give the command and the two numbers.

**(d) Baseline & honest metric.** What trivial policy did you compare against (e.g. "always
predict the climatological base rate", or "copy yesterday")? Did the reward-driven agent
**beat it** on a *true* forecast metric — not just on accumulated reward? Which metric, and why
that one?

**(e) Why the final result is trustworthy — or isn't.** Make the case. Would you let this agent
learn from real user "good/bad" clicks in the wine business / the flood office? Where does the
reward signal mislead it, and what would you fix before trusting it?

## 3. Predict / trace — my mental model (→ 30 pts)

Before running (or on a snippet the instructor provides): **predict by hand** what happens to
the reward curve in the *first few* online steps, or predict whether a given reward function is
*hackable* (can a lazy policy score high?). Then run and compare. Write both your prediction and
what actually happened, and explain any gap.

**The through-line:** M1–M8 you always knew the correct label and minimised a loss against it.
Here the label is gone — you only get reward. In one sentence: *what did you lose when the loss
turned into a reward, and why does that make the result harder to verify?*

---

*Dictionary terms this entry uses:* `onlinelearning` · `reinforcementlearning` · `reward` · `policy` · `loss` — see dictionaryofml.org
