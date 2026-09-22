"""Challenge Zero — prove your setup works.

Run this with:  uv run src/hello.py

If you see the message and today's imports succeed, your environment is ready
for the rest of the course. This is your first verify-&-steer rep: if it fails,
read the error, steer the LLM to fix it, and re-run.
"""

import sys


def main() -> None:
    print("MLR1ILV26 — setup OK ✅")
    print(f"Python: {sys.version.split()[0]}")

    # These are the libraries the course uses. If any import fails, run:
    #   uv add scikit-learn pandas numpy matplotlib requests
    import numpy  # noqa: F401
    import pandas  # noqa: F401
    import sklearn  # noqa: F401

    print("numpy / pandas / scikit-learn imported cleanly — you're good to go.")


if __name__ == "__main__":
    main()
