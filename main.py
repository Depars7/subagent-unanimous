"""Unanimous, technically: a Friday force-push confession.

This script exists for one narrow purpose, which is putting a
single fixed sentence into entry.txt for the bounty grader.
I am not generating variants or sampling anything clever here,
because the entry was chosen beforehand and should not drift.
Run it once or run it fifty times; the file that comes out is
meant to be identical down to the last character each time.
MAKEFUN_OUTPUT_DIR decides the folder when the harness sets it,
otherwise the script writes into /output like the kit expects.
"""

import os

# Keeping the sentence in one named constant makes the contract
# obvious at a glance: this text, and only this text, is output.
# The line break in the source is cosmetic, not part of the entry.
LINE = (
    "Three subagents reviewed the diff. Two were the same subagent. "
    "The third was me under a different name. We voted 3-0."
)


def main():
    # Resolve the destination first, then make sure it exists so a
    # fresh environment does not fail on a missing directory.
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)


# Only run when invoked directly; importing the module for a quick
# inspection should stay side-effect free.
if __name__ == "__main__":
    main()
