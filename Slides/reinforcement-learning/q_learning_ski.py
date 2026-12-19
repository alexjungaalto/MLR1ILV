# /// script
# requires-python = ">=3.11,<3.14"
# dependencies = []
# # no dependencies on purpose: the demo must run in a second, from any folder, with no download.
# ///
"""
Q-learning on a ski slope: every number of the lecture and of the worksheet.

SELF-CONTAINED, standard library only. Put this file anywhere and run

    uv run q_learning_ski.py                 all of it (about a second)
    uv run q_learning_ski.py --steps         print every update of the three hand trajectories
    uv run q_learning_ski.py --seed 7        another run of the eps-greedy learner

    python3 q_learning_ski.py                works too; there is nothing to install

THE MODEL. Gravity does the moving. At every time step the skier drops one row down the
slope, whatever it does; the action only steers sideways, one of

    left (-1 column)      straight (same column)      right (+1 column)

The slope is 5 rows of 4 columns. Some cells hold a tree. A step that lands on a tree, or
that leaves the piste at either side, is a crash and ends the run. A step that lands on free
snow earns 1. The bottom row is the finish: reaching it ends the run as well.

A crash makes the state TERMINAL: nobody skis into a tree and carries on. The run stops
there, nothing after it is counted, and the medics pick the skier up and put it back at the
top of the slope for the next run. So the position does not carry from one run to the next
-- only the Q table does, which is why run 2 can use what run 1 learnt.

The terminal state is written down like any other state, as a place with coordinates: the
hospital in the valley, lat 47.8545, lon 15.3792. A crash moves the skier there, the three
entries of the hospital are 0, and no update ever writes to them. That is what makes the
Bellman equation bottom out -- the recursion stops because there is a state whose value is
zero, not because the code was told to stop.

WHY THIS SHAPE. Every run is at most four steps and there are no cycles at all: the skier
cannot stand still, cannot go back up, cannot circle. So no discount factor is needed --
gamma = 1 throughout -- and Q(s, a) is a whole number with a plain reading:

    Q(s, a) = how many more steps you survive if you take action a here and ski well after.

The table is filled exactly by working backwards from the bottom row, and Q-learning finds
the same numbers by skiing. Both are printed below and compared.

THE SLOPE (row 1 at the top, column 1 at the left)

    .  .  .  .
    .  T  .  .
    .  .  T  .
    T  .  .  T
    .  .  .  .      <- the finish      (T is a tree)

WHAT IT PRINTS
  1  the slope, and the exact table by backwards induction
  2  the four hand runs down the same line, update by update  (the slides' computation)
  3  Q-learning from random starts, compared against the exact table
  4  the same learner with eps = 0: what never taking a detour costs
  5  what the reward does not say: surviving is not the same as skiing the course

Every number this file prints is on the lecture slides, except section 4, which is the
demonstration behind a claim they only make in words ("eps buys the deliberate detour").
"""
import random
import sys

ROWS, COLS = 5, 4
TREES = {(2, 2), (3, 3), (4, 1), (4, 4)}
# THE TERMINAL STATE (15.12.2026). A crash does not leave the skier in the tree, and it
# does not leave the MDP either: it moves it to one more state, written like the ski frames
# of session 10 are written, as a latitude and a longitude. The hospital is a state the run
# can reach and cannot leave, and the only one whose three entries stay 0 for ever.
HOSPITAL = (47.8545, 15.3792)    # lat, lon: down the valley, below the finish
ACTIONS = {"left": -1, "straight": 0, "right": 1}
NAMES = list(ACTIONS)
GAMMA = 1.0                      # every run ends: nothing has to be discounted
MIDDLE = {2, 3}                  # the "stay in the middle of the piste" bonus of part 4

report = []


def check(claim, ok):
    report.append((claim, bool(ok)))
    print(f"   [{'ok' if ok else 'FAILED'}] {claim}")


def starts():
    return [(1, c) for c in range(1, COLS + 1)]


def step(s, a, bonus=0.0):
    """One time step: gravity drops a row, the action steers. Returns (next, reward, over)."""
    r, c = s
    nr, nc = r + 1, c + ACTIONS[a]
    if nc < 1 or nc > COLS or (nr, nc) in TREES:
        # Terminal: the tree is not a cell the skier ends up in, it is where the run ends.
        # Reward 0 for the step, and the next state is the hospital, which is left only by
        # starting a new run at the top of the slope.
        return HOSPITAL, 0.0, True                   # crash: no reward, run over
    reward = 1.0 + (bonus if nc in MIDDLE else 0.0)
    return (nr, nc), reward, nr == ROWS              # the bottom row is the finish


def exact():
    """The table, filled backwards from the bottom row. No learning, no sampling."""
    Q = {}
    for r in range(ROWS - 1, 0, -1):
        for c in range(1, COLS + 1):
            if (r, c) in TREES:
                continue
            for a in NAMES:
                nxt, reward, over = step((r, c), a)
                best = 0.0 if over else max(Q[(nxt, b)] for b in NAMES)
                Q[((r, c), a)] = reward + GAMMA * best
    return Q


def show(Q, title):
    """The slope with the three numbers of every cell under it, left / straight / right."""
    print(f"   {title}")
    for r in range(1, ROWS + 1):
        cells = []
        for c in range(1, COLS + 1):
            if (r, c) in TREES:
                cells.append("  tree ")
            elif r == ROWS:
                cells.append(" finish")
            else:
                cells.append(" " + " ".join(f"{Q.get(((r, c), a), 0.0):.0f}" for a in NAMES) + " ")
        print("     " + "|".join(cells))


# =======================================================================================
print(__doc__.splitlines()[1])
print("\n1  THE SLOPE, AND THE TABLE FILLED BACKWARDS FROM THE BOTTOM")
Qx = exact()
show(Qx, "left / straight / right in every cell:")
print("   a 0 means that step crashes: it leaves the piste, or hits a tree")
print(f"   a crash moves to the hospital at lat {HOSPITAL[0]}, lon {HOSPITAL[1]}; "
      f"its {len(NAMES)} entries are 0, and stay 0")
best_from = {s: max(Qx[(s, a)] for a in NAMES) for s in starts()}
print(f"   from the four starting cells of row 1, the best line survives "
      f"{sorted(set(best_from.values()))} steps")
check("every start can be skied to the finish", set(best_from.values()) == {ROWS - 1})
check("the table holds whole numbers only", all(float(v).is_integer() for v in Qx.values()))

# =======================================================================================
print("\n2  THE FOUR HAND RUNS, ALL FROM THE TOP  (eta = 1, gamma = 1, all entries start at 0)")
Q = {}
# The same line, skied four times from the top (15.12.2026). It used to be four runs that
# each started one row lower, so that exactly one entry changed per run -- but line 3 of the
# algorithm starts every run in the top row, and a skier is not set down mid-slope. The table
# after run 4 is the same either way: what forces four runs is how far a value travels per
# run, which is one row, not where the runs begin.
LINE = [((1, 2), "left"), ((2, 1), "right"), ((3, 2), "straight"), ((4, 2), "straight")]
TRAJECTORIES = [LINE, LINE, LINE, LINE]
for i, path in enumerate(TRAJECTORIES, start=1):
    print(f"   run {i}:")
    for s, a in path:
        nxt, reward, over = step(s, a)
        best = 0.0 if over else max(Q.get((nxt, b), 0.0) for b in NAMES)
        old = Q.get((s, a), 0.0)
        Q[(s, a)] = reward + GAMMA * best
        where = "hospital" if nxt == HOSPITAL else f"{nxt}"
        print(f"     {s} {a:<8} -> {where:<8} r = {reward:.0f}  "
              f"best next = {best:.0f}   Q({s}, {a}) : {old:.0f} -> {Q[(s, a)]:.0f}"
              + ("   run over" if over else ""))
for cell, act, want in [((4, 2), "straight", 1), ((3, 2), "straight", 2),
                        ((2, 1), "right", 3), ((1, 2), "left", 4)]:
    check(f"Q({cell}, {act}) = {want}", Q[(cell, act)] == want)
print(f"   {len(Q)} of the {sum(1 for _ in Qx)} entries have been touched; the rest are still 0")

# =======================================================================================
seed = int(sys.argv[sys.argv.index("--seed") + 1]) if "--seed" in sys.argv else 0
print(f"\n3  Q-LEARNING FROM RANDOM STARTS  (eps = 0.3, 4000 runs, eta = 1, seed {seed})")
rng = random.Random(seed)
Ql = {}
for _ in range(4000):
    s = rng.choice(starts())
    while True:
        a = (rng.choice(NAMES) if rng.random() < 0.3
             else max(NAMES, key=lambda b: Ql.get((s, b), 0.0)))
        nxt, reward, over = step(s, a)
        best = 0.0 if over else max(Ql.get((nxt, b), 0.0) for b in NAMES)
        Ql[(s, a)] = reward + GAMMA * best
        if over:
            break
        s = nxt
show(Ql, "what Q-learning found:")
check("Q-learning found the exact table", all(Ql.get(k, 0.0) == v for k, v in Qx.items()))
check("4000 runs wrote nothing to the hospital",
      all((HOSPITAL, a) not in Ql for a in NAMES))

# =======================================================================================
# What a survival reward does NOT say. Nothing here can make a crash attractive: a crash
# ends the run and every reward is non-negative. The failure of "1 per surviving step" is
# quieter -- it is happy with any line that reaches the bottom, including the ones that miss
# the gate the run is actually scored on.
GATE = (ROWS, 3)


def optimal_lines(Q, s, path=()):
    """Every line from s that takes a best action at each step. Ties are kept, not broken."""
    best = max(Q.get((s, a), 0.0) for a in NAMES)
    out = []
    for a in NAMES:
        if Q.get((s, a), 0.0) != best:
            continue
        nxt, _, over = step(s, a)
        if nxt == HOSPITAL:                          # a crash is not a line down the slope
            continue
        out += [path + (a,) + (nxt,)] if over else optimal_lines(Q, nxt, path + (a,) + (nxt,))
    return out


def with_gate():
    """The same table, with one point for finishing through the gate."""
    Q = {}
    for r in range(ROWS - 1, 0, -1):
        for c in range(1, COLS + 1):
            if (r, c) in TREES:
                continue
            for a in NAMES:
                nxt, reward, over = step((r, c), a)
                if nxt == GATE:
                    reward += 1.0
                best = 0.0 if over else max(Q[(nxt, b)] for b in NAMES)
                Q[((r, c), a)] = reward + GAMMA * best
    return Q


# =======================================================================================
# WHY eps IS NOT DECORATION (15.12.2026). Every entry starts at 0, and a move that crashes
# is worth exactly 0: the initial value and the value of the worst move are the same number.
# So a greedy learner gets nothing that tells "this crashes" apart from "nobody tried this",
# and it keeps taking the move it first happened to take. Run below with the same seed and
# the same 4000 runs as section 3, and nothing else changed but eps.
#
# A second run breaks ties at random instead of by the order of NAMES. It matters: with the
# order of NAMES the greedy learner takes `left` in every untouched cell and skis off the
# piste for ever, which overstates the case. With random ties it does find a line to the
# bottom -- and still never fills the table, because a move with a positive value is never
# compared against the ones left at 0. Both are worth having: eps is what explores, the
# tie-break only decides how badly its absence shows.
def learn(eps, runs, seed, random_ties=False):
    """Q-learning on this slope. Returns the table it ends with."""
    rng = random.Random(seed)
    Q = {}
    for _ in range(runs):
        s = rng.choice(starts())
        while True:
            if rng.random() < eps:
                a = rng.choice(NAMES)
            elif random_ties:
                top = max(Q.get((s, b), 0.0) for b in NAMES)
                a = rng.choice([b for b in NAMES if Q.get((s, b), 0.0) == top])
            else:
                a = max(NAMES, key=lambda b: Q.get((s, b), 0.0))
            nxt, reward, over = step(s, a)
            best = 0.0 if over else max(Q.get((nxt, b), 0.0) for b in NAMES)
            Q[(s, a)] = reward + GAMMA * best
            if over:
                break
            s = nxt
    return Q


def finishes(Q):
    """Of the four starting cells, how many the greedy policy of Q skis to the bottom."""
    n = 0
    for s0 in starts():
        s = s0
        while True:
            nxt, _, over = step(s, max(NAMES, key=lambda b: Q.get((s, b), 0.0)))
            if nxt == HOSPITAL:
                break
            if over:
                n += 1
                break
            s = nxt
    return n


print(f"\n4  THE SAME LEARNER WITH eps = 0  (4000 runs, eta = 1, seed {seed})")
Q0 = learn(0.0, 4000, seed)
show(Q0, "what a learner that never takes a detour found:")
print(f"   it skis {finishes(Q0)} of the {len(starts())} starting cells to the finish, "
      f"against {finishes(Ql)} with eps = 0.3")
check("without exploration the table is not found", any(Q0.get(k, 0.0) != v for k, v in Qx.items()))
check("without exploration no start is skied to the finish", finishes(Q0) == 0)

Q0r = learn(0.0, 4000, seed, random_ties=True)
print(f"\n   the same, with ties broken at random instead of by the order left/straight/right:")
print(f"   it skis {finishes(Q0r)} of the {len(starts())} starting cells to the finish, "
      f"and {sum(1 for k, v in Qx.items() if Q0r.get(k, 0.0) == v)} of {len(Qx)} entries are right")
check("random ties find a line to the bottom", finishes(Q0r) == len(starts()))
check("random ties still do not fill the table", any(Q0r.get(k, 0.0) != v for k, v in Qx.items()))
print("   a move with a positive value is never compared against the ones left at 0.")

# =======================================================================================
print("\n5  WHAT THE REWARD DOES NOT SAY")
print(f"   the run is scored through a gate at the bottom, column {GATE[1]}.")
print("   the reward says only: 1 for every step you survive.\n")
print(f"   {'start':>7}   {'lines the reward calls best':>27}   {'of them through the gate':>24}")
tot_best = tot_gate = 0
for s0 in starts():
    lines = optimal_lines(Qx, s0)
    through = sum(1 for L in lines if L[-1] == GATE)
    tot_best, tot_gate = tot_best + len(lines), tot_gate + through
    print(f"   {str(s0):>7}   {len(lines):>27}   {through:>24}")
print(f"   {'all four':>7}   {tot_best:>27}   {tot_gate:>24}")
check("the survival reward leaves the gate to chance", 0 < tot_gate < tot_best)

Qg = with_gate()
g_best = g_gate = 0
for s0 in starts():
    lines = optimal_lines(Qg, s0)
    g_best += len(lines)
    g_gate += sum(1 for L in lines if L[-1] == GATE)
print(f"\n   add 1 point for finishing in the gate, and of {g_best} best lines "
      f"{g_gate} go through it")
check("saying it in the reward fixes it", g_gate == g_best)
print("   the method did exactly what was asked. The reward was not asked for the gate.")

# =======================================================================================
bad = [n for n, ok in report if not ok]
print(f"\n{len(report) - len(bad)} of {len(report)} checks passed"
      + ("" if not bad else ":\n  FAILED: " + "\n  FAILED: ".join(bad)))
