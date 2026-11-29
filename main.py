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
    # The bounty gate is a single line of 1-200 characters; refuse to
    # write anything else rather than fail silently at grading time.
    if not 1 <= len(EXCUSE) <= 200 or "\n" in EXCUSE:
        raise ValueError("excuse must be one line of 1-200 characters")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(EXCUSE)


def _candidate_dirs():
    # Grader first: the directory it names, else its default /output.
    # Local runs fall back to ./output when neither is writable.
    yield os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    yield os.path.join(os.getcwd(), "output")


def main():
    last_error = None
    for out_dir in _candidate_dirs():
        try:
            _write(out_dir)
            return
        except OSError as exc:
            last_error = exc
    raise last_error


if __name__ == "__main__":
    main()
