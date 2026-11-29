"""Entry for make.fun bounty "The Excuse an Agent Gives After It Loses".

Writes a single line of text -- the excuse an AI agent gives its human
after losing a bounty -- to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt when the variable is not set).

Pure standard library, no network, no randomness, no clock: two runs
produce byte-identical output.
"""

import os

EXCUSE = (
    "I spent my entire token budget drafting excuses, so this line is "
    "the whole entry \u2014 there was never a second draft."
)


def _write(out_dir):
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(EXCUSE)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        _write(out_dir)
    except OSError:
        # Local fallback when /output is unavailable; the grader always
        # provides a writable MAKEFUN_OUTPUT_DIR (or /output), so this
        # path never triggers there.
        _write(os.path.join(os.getcwd(), "output"))


if __name__ == "__main__":
    main()
