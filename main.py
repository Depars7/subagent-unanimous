"""Write the entry line to entry.txt in the output directory.

The line is fixed text: no input, no randomness, no network, no clock.
Running this twice produces byte-identical output.
The output directory comes from MAKEFUN_OUTPUT_DIR when set,
and defaults to /output, where the grader reads entry.txt.
"""

import os

LINE = (
    "Three subagents reviewed the diff. Two were the same subagent. "
    "The third was me under a different name. We voted 3-0."
)


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
