# Reinforcement Learning: Lecture Slides, By-Hand Worksheet and Python Demo on Markov Decision Processes, the Q-Function and Q-Learning (teaching material, LaTeX source, companion to the Dictionary of Applied Machine Learning)

Slides for one lecture on **reinforcement learning**, with the by-hand worksheet it ends on
and the program that checks the worksheet.

## What is in here

- `reinforcement-learning-slides.pdf` -- the deck, 30 slides, at the root of the record so it can be read
  on the landing page.
- `q-learning-worksheet.pdf` -- two pages: the slope, the rules, the Q-learning update as a
  helper, one row per update for four descents, the full 36-entry Q-table after each run,
  three questions.
- `ReinforcementLearning/reinforcement-learning-slides.tex`, `ReinforcementLearning/q-learning-worksheet.tex` -- their LaTeX sources.
- `ReinforcementLearning/q_learning_ski.py` -- standard-library Python, no install: prints every update
  of the four hand runs (`--steps`) and runs an epsilon-greedy learner on the same slope.
- `ReinforcementLearning/slides.sty` -- the beamer style; `ReinforcementLearning/assets/` -- every figure and macro the deck uses.

## The ladder the deck climbs

1. **Where the prediction changes what comes next.** Online learning stops at a method that
   never changes what it observes; a skier's turn does. Three stills of a run, then the run
   reduced to cells: state, action, reward, the Markov decision process.
2. **The slope.** Five rows, four columns, trees; gravity moves one row down per time step and
   the action steers sideways. A policy is a map from cell to action; the return is a sum of
   rewards; the Q-function says what a move is worth once the run is over.
3. **The Bellman optimality equation** on the slope, and **Q-learning** as the online-learning
   update with a new error in the bracket: old value + learning rate x error.
4. **By hand.** The same line skied four times from the top, every entry starting at 0, the
   table written after each run. The top entry reads 4 only after run 4, because a run can
   only use what the runs before it learnt; and two kinds of 0 remain, a crash and a move
   nobody tried, which Q-learning cannot tell apart.
5. **What the slope leaves out:** nothing on it is random, and it is finite with every run
   ending -- which is what let eta = 1 and gamma = 1 do.

## For teachers

- **Level and length.** One 90-minute lecture for a master-level or advanced bachelor-level
  audience that has met gradient descent and, ideally, online gradient descent. It was the last
  lecture of a one-semester machine learning course; the lecture before it, on online learning,
  is its own record (doi:10.5281/zenodo.25178650) and this one continues it.
- **The worksheet** takes ten minutes in the room, alone or in pairs. Its answers follow from
  the slope rules on side 1 and are reproduced by `q_learning_ski.py --steps`. The filled-in
  key is not in this record; teachers can ask the author for it.
- **Reuse.** The Beamer source is meant to be taken apart: take the frames you want, the tikz
  slope macros, the worksheet. `pdflatex reinforcement-learning-slides.tex` run twice rebuilds the deck,
  `pdflatex q-learning-worksheet.tex` the worksheet. The licence asks for attribution and
  nothing else.
- **Prerequisites the deck assumes:** training error and gradient descent, the online-learning
  update (old value + learning rate x error), the i.i.d. assumption and why an acting method
  loses it.
- **The course it came from** is on GitHub as an open edition with all its decks:
  <https://github.com/alexjungaalto/MLR1ILV>.

## The Dictionary of Applied Machine Learning

The deck cites the *Dictionary of Applied Machine Learning* once per concept slide, and the
words and symbols on the slides and the worksheet follow its entries (data point, feature,
label, hypothesis, policy, reward, return, Q-function, learning rate), so a reader who meets
a word for the first time has one place to go. The twelve entries this lecture uses:

- [reinforcement learning (RL)](https://dictionaryofml.org/terms/reinforcementlearning.html)
- [policy (reinforcement learning)](https://dictionaryofml.org/terms/policy.html)
- [reward](https://dictionaryofml.org/terms/reward.html)
- [online learning](https://dictionaryofml.org/terms/onlinelearning.html)
- [learning rate](https://dictionaryofml.org/terms/learnrate.html)
- [training](https://dictionaryofml.org/terms/training.html)
- [i.i.d. assumption](https://dictionaryofml.org/terms/iidasspt.html)
- [baseline](https://dictionaryofml.org/terms/baseline.html)
- [validation error](https://dictionaryofml.org/terms/valerr.html)
- [generalization](https://dictionaryofml.org/terms/generalization.html)
- [overfitting](https://dictionaryofml.org/terms/overfitting.html)
- [confusion matrix](https://dictionaryofml.org/terms/cm.html)

The dictionary is a Springer living reference work (doi:10.1007/978-981-92-2012-0). Its open course edition,
with the same keys and a runnable Python demo per entry, is <https://dictionaryofml.org>
(doi:10.5281/zenodo.21569296); the demos are archived as companion software
(doi:10.5281/zenodo.22893891). A teacher who adopts the dictionary's vocabulary can hand out
this lecture without translating a single term.

## The pictures

The slope, the runs on it and the Q-tables are tikz, drawn from the same macros in the deck
and on the worksheet. The three stills of a point-of-view ski run are frames of the author's
own recording, with the direction of travel computed from the optical flow of the snow.

## Licence and attribution

Everything in this record -- the slides, their LaTeX source, the style file and the figure
sources -- is licensed **CC BY 4.0** (`LICENSE`). Cite it as the `CITATION.cff` says.

Weather data: GeoSphere Austria, dataset `klima-v2-1d`, station 46 (Krems), 2023, published
by GeoSphere Austria under CC BY 4.0.

Terms follow the *Dictionary of Applied Machine Learning* (doi:10.5281/zenodo.21569296),
<https://dictionaryofml.org>.
