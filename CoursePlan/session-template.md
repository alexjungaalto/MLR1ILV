# Session template — LLM-demo-first, dictionary-backed

Aligned to the course-plan format doctrine (**I do → we do → you do → debrief**, ~25% talk /
75% hands-on) and to the WS2025 feedback fixes:

- **F3** — no ad-hoc live whiteboard *derivations*. The live surface is the **code editor + LLM**.
  The whiteboard is for a quick **intuition sketch** only (a picture, not a proof).
- **F4** — home review = **re-run the `.py`**, not decode a board photo. Every session ships a
  **1-page recap sheet + runnable demo**.
- **F5** — the reference is the **dictionary** (dictionaryofml.org); name the exact term keys.

Fill the four blanks in §0 before each session (5–10 min prep).

---

## 0. Prep (before the room)
- **Milestone this week:** `M_ — ______`
- **The flaw I'll catch live in the LLM's code:** `______` (the planted trap — leak / shuffle / fake metric / no baseline)
- **Dictionary term keys in play:** `[[key]] [[key]] [[key]]`
- **Intuition sketch (whiteboard, 1 picture):** `______` (the one diagram that makes the concept click — not a derivation)

---

## 1. I do — demo the loop (~20–30 min)
- Prompt the LLM **live** to build the model on Krems weather. The screen is the code editor + LLM, not chalk.
- Concept enters as **Predict → Run → Check**: *"the LLM says 99% — predict whether that's real, then we run and check."*
- **Deliberately catch the planted flaw** in the code. That catch IS the teaching moment.
- One **whiteboard intuition sketch** is allowed to make it click (§0) — a picture, then back to code.
- Name the dictionary entry that holds the formal version: *"the demo is the judgment; `[[key]]` is the reference."*

## 2. We do — steer together (~20–30 min)
- Class dictates the next prompt **and the verification**: *"how would we even know this model is cheating?"*
- You drive; they decide what to check. Surface the honest baseline / metric together.

## 3. You do — the portfolio lab (the bulk)
- **Build:** the milestone deliverable, `uv run src/m_.py`.
- **Verify (this milestone specifically):** the *one* claim to check — not "check everything."
- **Why-trail example:** one concrete good trail for this milestone (the ~45-pt core skill).
- **Done =** ______ .
- Circulate + TA support. Colab safety net for anyone stalled >15 min.

## 4. Debrief + ship the artifact (~10–15 min)
- One or two students walk **where the model fooled them and how they caught it** (the money moment).
- **Ship the recap sheet:** a 1-page `.md` (build / trap / catch / predict / study-from) **+ the runnable `.py`**.
  This is the reviewable artifact that replaces slides *and* the board photo — home review = re-run the code.
- Point at the exact dictionary keys to consolidate from.

---

### The two rules this template exists to enforce
1. **Live means code + LLM, not chalk.** The whiteboard gets at most one intuition picture; the
   judgment happens in the editor (F3). Full derivations are opt-in appendix reading, never built live.
2. **Never leave the room without a re-runnable artifact.** The recap sheet + `.py` is the F4 fix —
   students recap by *running code*, not decoding a whiteboard.
