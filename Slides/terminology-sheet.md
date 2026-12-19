# MLR1ILV terminology and notation sheet

Source of truth: the *Dictionary of Applied Machine Learning* (dictionaryofml.org,
repo `/Users/junga1/dictionaryappliedml`, entries in `chapter_*.tex`, notation in
`assets/ml_macros.tex`, house rules in `CLAUDE.md`). Every slide deck, assignment
sheet, manual-computation question and recap uses the words and symbols below, and no
others, for these concepts. Rev. 2026-09-29.

## 1. Words: one word per concept, always the dictionary's

| Use this | Never this | Dictionary key |
|---|---|---|
| data point | row (except "one row of the table" when literally describing a table), sample, instance, observation, example, record, patch-as-concept | `datapoint` |
| feature, feature vector **x** | variable, attribute, column (except literally a table column), input | `feature`, `featurevec` |
| label *y* | target, response, ground truth, truth, answer, the right answer | `label` |
| feature matrix **X** $\in \mathbb{R}^{m \times d}$: row *r* is the feature vector of data point *r* | design matrix, data matrix, the feature table (S1/A1 only, see below) | `featuremtx` |
| label vector **y** $\in \mathbb{R}^{m}$: entry *r* is the label of data point *r* | target vector, the labels (when the vector is meant) | `labelvec` |
| INVEKOS marking: the parcel map on the pixel grid, 0 no parcel / 1 WEIN / 2 other crop | label mask, parcel mask, "the labels" when the map is meant, ground truth | none: a domain word, not an ML term |
| prediction ŷ = h(**x**) | guess, output, call, verdict | `prediction` |
| hypothesis *h*: a map from feature vector to prediction | rule, predictor, classifier-as-map, "the model" when one specific map is meant | `hypothesis` |
| learned hypothesis ĥ (in code: the trained model) | fitted model, the trained hypothesis, the learned model | `hypothesis`, `model` |
| model = hypothesis space ℋ, the set of candidate hypotheses a method chooses from | family, architecture, model-as-one-map | `model`, `hypospace` |
| model parameters **w** (weights) | coefficients, numbers of the rule, knobs | `modelparam` |
| training (train a model, learn a hypothesis) | fitting, learning a model, training a hypothesis | `training` |
| loss *L*: how wrong one prediction is on one data point | error-of-a-guess, cost (except when literally money), penalty (reserved for regularization) | `loss` |
| empirical risk = average loss on a dataset; training error *E_t*; validation error *E_v* | score (except "accuracy score" of a code call), performance, lift, gain (say "difference to the baseline") | `emprisk`, `trainerr`, `valerr` |
| accuracy = fraction of correct predictions | hit rate, score | `accuracy` |
| baseline: a reference level, here the constant prediction of the majority class (classification) or the mean label (regression) | lazy answer, dumb model, the do-nothing model | `baseline` |
| training set 𝒟^(train), validation set 𝒟^(val), test set 𝒟^(test) | train data, held-out set (say "validation set"), unseen ground (say "data points outside the training set") | `trainset`, `valset`, `testset` |
| generalization: accurate predictions on data points not used for training | "works on new data", "transfers" | `generalization` |
| generalization gap: training error minus validation error, in words "the gap between training and validation error" | overfitting gap | `gengap` |
| overfitting: small training error, large validation error | memorising (use once, then say overfitting) | `overfitting` |
| regularization (three routes: shrink the hypothesis space, add a penalty term, augment the data) | shrinkage, smoothing | `regularization`, `rerm` |
| hyperparameter | setting, knob, dial | `hyperparameter` |
| the i.i.d. assumption: data points are realizations of independent, identically distributed random variables | "i.i.d. data", "the data is random" | `iidasspt` |
| data leakage: a feature or data point used in training or evaluation that is unavailable when the prediction must be delivered | leak, cheating, peeking, contamination | `dataleakage` |
| distribution shift | drift, domain change | `distshift` |
| confusion matrix: rows = true label, columns = prediction | error table | `cm` |
| precision, recall | hit rate, sensitivity | `precision`, `recall` |
| gradient descent step **w**^(t+1) = **w**^(t) − η ∇f(**w**^(t)), *f* the empirical risk | update rule with α, "optimiser step" | `gd`, `learnrate` |
| learning rate η (also: step size) | α (reserved for the regularization parameter) | `learnrate`, `stepsize` |
| stochastic gradient descent (SGD): the gradient estimated on a batch | mini-batch trick | `stochGD` |
| logistic regression: linear hypothesis **w**ᵀ**x** + b for binary classification, logistic loss | logit model | `logreg`, `logloss` |
| decision tree, support vector machine (SVM), artificial neural network (ANN), deep net (an ANN with many hidden layers) | neural network (no key), NN, "net" | `decisiontree`, `svm`, `ann`, `deepnet` |
| ensemble, base learner, aggregation rule $\phi_{\text{agg}}$, bootstrap aggregating (bagging), boosting, stacking, random forest; $M$ base learners indexed by $\ell$, boosting iterations indexed by $t$ with learning rate $\eta^{(t)}$ | committee, weak learner, member, round (say iteration), $\alpha^{(i)}$ for the boosting weights | `ensemble`, `baselearner`, `bagging`, `boosting`, `stacking`, `randomforest` (base learner and stacking: entries exist in the source since 2026-10, their pages were not yet published on 2026-10-29; link to `ensemble` until they are) |
| feature importance | importance ranking, what matters most | `featureimportance` |
| clustering, *k*-means (cluster centroid **w**^(c), *k* clusters, assignment step + centroid update step) | grouping, segments-as-concept (segment is fine for an image region), E-step/M-step for *k*-means | `clustering`, `kmeans` |
| Gaussian mixture model (GMM), expectation–maximization (EM): E-step, M-step | soft k-means | `gmm`, `em` |
| principal component analysis (PCA), dimensionality reduction | compression, "where the variation lives" | `pca`, `dimred` |
| self-supervised learning, feature learning, pretraining, fine-tuning, autoencoder | representation trick | `selfsupervisedlearning`, `featlearn`, `pretraining`, `finetuning`, `autoencoder` |
| transfer learning, robustness | porting a model | `transferlearning`, `robustness` |
| online learning: one data point per round, update after each | streaming | `onlinelearning` |
| reinforcement learning (RL): state *s^(t)*, action *a^(t)*, reward *r^(t+1)*, policy π, Q-function *Q(s, a)*, step size η, discount factor γ | agent "paid", α for the step size | `reinforcementlearning`, `state`, `action`, `reward`, `policy`, `qlearning` |
| state space: the set of states a method can meet; the RL counterpart of the data (feature) space, written in words, not *S* | state set, environment space | `featurespace`, `reinforcementlearning` |
| action space: the set of actions a policy may take; the RL counterpart of the label space, what a prediction may be, written in words, not *A* | action set, move set, control space | `label`, `policy` |
| mean absolute error (MAE) | average miss | `mae` |
| model selection: choose the candidate with the smallest validation error | picking the winner | `modelsel` |
| *k*-fold cross-validation (*k*-fold CV): the training set is cut into *k* parts, each part validates exactly once | rotating hold-out, CV split | `kfoldcv` |
| ML pipeline | workflow | `mlpipeline` |

**Feature table / feature matrix (decided 2026-10-08).** Session 1, A1.pdf and A1.py say
*feature table* -- the thing students build, one row per data point. Session 4 introduces the
dictionary's *feature matrix* **X** and *label vector* **y** for the same object once *d* > 1.
The S4 slide "The whole dataset: one matrix, one vector" names the bridge explicitly ("A1 built
this table"); students are expected to carry the connection, not to meet two unrelated things.

**Two names on purpose (decided 2026-09-29).** `A1.pdf` and `A1.py` went out to students on
29.09 saying *parcel mask* and `labels[row, column]`; Session 1's deck, walkthrough and recap
say *INVEKOS marking* and `marking`, indexed *down* and *across*. The released files are not
being re-cut to match. Students meet the same object under two names and are expected to
recognise it --- which is what **generalization** means, one week before the word is on a
slide. Do not "fix" either side into the other. New material follows this sheet.

Keys that do **not** exist in the dictionary and must not be cited: `neuralnet`
(use `ann` or `deepnet`), `clustercentroid`, `binclass`, `discount`, `agent`.
(`baselearner` exists since 2026-10; removed from this list 2026-10-29.) Every `\dictref{name}{key}`, `\dictrow{key}{name}{…}` and `DICT` entry uses
the exact display name from the dictionary (`gradient descent (GD)`,
`i.i.d. assumption`, `artificial neural network (ANN)`, `$k$-means`, …).

## 2. Symbols

| Quantity | Symbol | Never |
|---|---|---|
| number of data points | *m* | *n*, N |
| number of features | *d* | p, k |
| data point index | superscript (r): **x**^(r), *y*^(r) | subscripts x_i, x_r |
| feature vector, one feature | **x** (bold), *x_j* | X for one vector |
| feature matrix, label vector | **X** ($m \times d$), **y** ($m$) | D, A for the matrix; Y for the label vector |
| label, prediction | *y*, ŷ = h(**x**) | t, target |
| hypothesis, learned hypothesis, hypothesis space | *h*, ĥ, ℋ | f for the hypothesis (f is the empirical risk / objective) |
| model parameters | **w**, offset *b* | θ, β, coefficients |
| loss, empirical risk (average loss on 𝒟) | *L*, *f*(**w**) or "average loss" | J, cost |
| training / validation / test set | 𝒟^(train), 𝒟^(val), 𝒟^(test) | D_train, X_test |
| training error, validation error | *E_t*, *E_v* | err_train |
| iteration index, iteration count | *t*, *T*: **w**^(t) | i, k, step number as subscript |
| learning rate / step size | η | α, lr |
| regularization parameter | α | λ, C (except sklearn argument names in code) |
| number of clusters, cluster index, centroid | *k*, *c*, **w**^(c) | K, μ, m1/m2 |
| RL time index, state, action, reward, policy, discount | *t*, *s^(t)*, *a^(t)*, *r^(t+1)*, π, γ | S, A, R; subscript time indices s_t, a_t |
| vectors and matrices | bold; scalars italic | plain letters for vectors |
| transpose | **w**ᵀ**x** | w'x, w.T in prose |

Code stays code: `fit()`, `predict()`, `StandardScaler`, `C=`, `n_estimators` are
library names and are never "translated".

## 3. Register: no jargon, no stand-in metaphors

Delete or replace on sight, in slides and in assignment sheets:

- "honest" (score, split, metric, proxy) → say what is meant: "computed on data points
  outside the training set", "reported next to the baseline", "a reward that only
  increases when the forecast improves".
- "lazy answer", "laziest model", "dumb model" → "the constant prediction of the
  majority class" (or "of the mean label").
- "earn its keep", "earn its extra complexity", "worth having", "buy you" → "is
  better than the baseline by …", "reduces the validation error by …".
- "lift" → "difference to the baseline" (a number with a sign).
- "gamed reward", "reward hacking" → "a reward that can be increased without better
  forecasts"; keep the phrase "reward is not a proxy for …" only if "proxy" is defined.
- "paid in reward", "paid by reward" → "trained from reward instead of labels".
- "trap", "bites", "what bites", "where it breaks first" → "mistake", "error", "the
  input on which the predictions become unreliable first".
- "hollow why-trail", "folds at the spot-check", "shaky" → "a why-trail without your
  own checks", "cannot be explained at the spot-check", "uncertain".
- "verification story" → "verification log" (the why-trail *is* a log).
- "hand computation", "by hand", "Handrechnung" → "manual computation": the one question
  per assignment that is answered on paper, in §5 of the why-trail.
- "cleaning" in quotation marks, "the register covers", "ground" as a noun for data
  points → "data points" / "patches"; "ground" only for the physical surface.
- "memorising the rows" → "overfitting: the training error is near zero while the
  validation error is not".
- "guess" → "prediction". "rule" → "hypothesis" (or "map"). "row" → "data point".
- "the LLM" is defined on the first slide of S1 and is allowed everywhere.
- "why-trail" is the fixed name of the deliverable file `A1_whytrail.txt`, and A1 is now
  the only assignment that has one. For A3-A6 the same five headings are a comment block
  at the foot of `A<n>.py` and the fixed name is "verification log" (A2 has neither: its
  100 points are the program, the contract and the manual computation). Define whichever
  one applies in plain words at first use on every sheet and deck: "your written log of
  what you asked for, what came back, what you checked". Never call the comment block a
  why-trail, and never call the A1 file a verification log.
- No em-dash appositions; use a full stop or a colon. No "in order to", "very",
  "essentially", "roughly" (say "approximately").
- Words mentioned as words are set in `\emph{}`, not in quotation marks.

## 4. Measured numbers never change

Every number on a slide or sheet is measured on the shipped data
(`refsol/data/README-wachau-image.md`, `refsol/data/README-krems-image.md`). A
terminology edit never alters a number, a threshold, a date or a deadline.
