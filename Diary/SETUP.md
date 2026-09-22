# SETUP — do this once (Challenge Zero)

Goal: run one Python file on **your own machine**. If setup stalls for more than ~15
minutes, switch to the Colab fallback for the day and fix setup at the next check-in —
nobody is blocked from learning by an install.

We use **`uv`** (one tool, same commands on Windows / macOS / Linux) and plain **`.py`**
files in **VS Code**.

## 1. Install `uv`

**macOS / Linux**
```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

**Windows (PowerShell)**
```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

Close and reopen your terminal, then check:
```bash
uv --version
```

## 2. Install VS Code

Download from <https://code.visualstudio.com>. Add the **Python** extension.

## 3. Get this repo onto your machine

```bash
git clone https://github.com/MachineLearningForAll/mlr1ilv26-diary-<yourname>.git
cd mlr1ilv26-diary-<yourname>
```
(Your exact URL is on your repo's green **Code** button.)

## 4. Set up the environment and run something

```bash
uv init            # creates the project (first time only)
uv add scikit-learn pandas numpy matplotlib requests
uv run src/hello.py
```

`uv run` installs Python itself if needed and uses the right environment automatically —
there is **no venv to "activate"** and forget.

## 5. Commit your first push

```bash
git add .
git commit -m "Challenge Zero: setup complete"
git push
```

If that push appears in your repo on github.com, you are done. 🎉

---

### If you get stuck
- Read the **error message first** — then ask the LLM *"I ran X, got this error <paste>,
  I'm on <your OS>, what's wrong?"* Reading and steering past an error **is** the first
  skill of this course.
- Still stuck after ~15 min → use [Google Colab](https://colab.research.google.com) for
  today's work and bring the error to the next check-in.

### No terminal? Commit from the browser
You can edit files and commit directly on github.com, or press `.` in your repo to open
**github.dev** (VS Code in the browser). Fine for writing diary entries; you'll still want
`uv` locally to *run* code.
