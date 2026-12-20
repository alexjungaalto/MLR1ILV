# MLR1ILV — Machine Learning 1 (LLM-first)

Teaching material for **MLR1ILV**, a Master's course in the AI programme at
[IMC Krems](https://www.imc.ac.at/), winter semester 2026/27, by
[Alexander Jung](https://orcid.org/0000-0001-7538-0990) (Aalto University).

Eleven sessions. **Language:** English.

## The design

Students are expected to use an LLM. The graded skill is **judging, verifying
and steering** what it produces — so the assessment is a *learning diary*, kept
per session, in which a student records what they asked, what came back, how
they checked it, and what was wrong. A model that runs is not the deliverable;
knowing why you believe its output is.

One problem runs the whole semester: **when should the grape harvest start in
Krems and the Wachau?** It is a real question for the region, the data is real
(GeoSphere Austria station records for Krems, daily since 1936), and it
survives being revisited eleven times:

| Session | The step it forces |
|---------|--------------------|
| M1–M2 | data, model, loss; training vs. validation |
| M3–M4 | linear models and gradient descent; regularization |
| M5–M6 | nonlinear models; ensembles |
| M7 | unsupervised representation — cutting a Wachau orthophoto into clusters |
| M8 | distribution shift, which a warming climate supplies for free |
| M9–M10 | reinforcement learning; the capstone |

## Contents

| Path | What |
|------|------|
| `Slides/` | Session decks S1--S10, LaTeX source and PDF |
| `Slides/reinforcement-learning/` | The last lecture as an **open edition**: the deck without the course's recap, grading and exam frames, the by-hand Q-learning worksheet, the Python demo that checks it, and the style and figures to rebuild both. Built from the taught deck by `build_slides_deposit.py` in the course repository. Archived on Zenodo: [doi:10.5281/zenodo.25425938](https://doi.org/10.5281/zenodo.25425938) |
| `Slides/mlr1ilv-slides.sty` | Shared beamer style |
| `Slides/slide_lint.py` | Style checker, source only: max 5 bullets per frame, each fitting one rendered line (measured with Helvetica metrics against the real line width), and a figure owning its slide |
| `CoursePlan/` | The canonical course plan and its glossary, the syllabus, the session template |
| `Diary/` | The learning-diary template: one entry per session, plus its setup |
| `Notes/` | Literature notes on harvest timing, and the PEP725 data-request template |

The assignments **A4** (*Find the Danube by clustering*), **A5** (*Spotting Skiers in
Hopsiland*) and the **Session 9 hackathon** briefs are separate Zenodo records, each with
its own README and data notes; they are built from this course's sources by
`build_assignment_deposits.py` in the same open edition: no institution, no hand-in
platform, no deadlines, no rosters.

## Not included, and why

**Anything identifying a student.** The roster, the per-student portfolio
folders and the diary provisioning lists stay in the private course repository.
The export script enforces this with an allowlist, a name denylist, and two
content scanners: one refusing any file containing an FH e-mail address, one
refusing any file containing a name from the roster.

**Reference solutions** (`refsol/`) and the session-example scripts, which name
the flaw to plant in each session. Available to teachers on request.

**The PEP725 phenology extract.** It was obtained under PEP725's
research/education data-use policy, which does not grant redistribution. The
request template that obtains it is in `Notes/pep725-request-draft.md` — send it
to `pep725@geosphere.at` and you will get your own extract.

**Assignments** are published as records of their own, see above.

## Licence and attribution

- Slides, plan, diary template and written material: **CC BY 4.0** (`LICENSE`).
- Scripts, the LaTeX style package and the checkers: **MIT** (`LICENSE-CODE`).

Data: weather records © **GeoSphere Austria** (CC BY 4.0,
<https://data.hub.geosphere.at>); orthophoto tiles © **basemap.at** (CC BY 4.0);
agricultural parcels (INVEKOS Schläge 2025) © **AMA**, CC BY 3.0 AT.

Citation metadata is in `CITATION.cff`.
