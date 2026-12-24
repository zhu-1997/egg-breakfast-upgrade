# author = zhu-1997, written in this recorded session (make.fun bounty
# "One Egg, One Seriously Upgraded Breakfast", 2026-12-24).
"""Entry program for the make.fun bounty "One Egg, One Seriously Upgraded
Breakfast".

Writes the single winning entry line to /output/entry.txt, then reads it
back to verify what landed. The grader runs `python3 -P -s /bot/main.py`
from cwd `/` with /bot read-only and /output an empty writable directory,
so the destination is an absolute path and nothing outside the standard
library is imported.
"""

import os

# The judged winner (revision round 2): one smart addition (a chili-crisp
# finish), concrete sensory texture (laces, gold, crisp, red oil) and an
# end reversal — the personified sequence ends with the yolk yielding.
ENTRY_LINE = (
    "Fry one egg until the edge laces and the yolk stays gold, then let "
    "chili crisp melt across it \u2014 the red oil moves first, the crisp "
    "follows, the yolk yields."
)

GATE_MAX_CHARS = 179  # task limit; the sealed gate allows 1-199


def write_entry(path):
    """Write the entry line, then read it back to prove what landed."""
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY_LINE)
    os.chmod(path, 0o644)
    with open(path, "r", encoding="utf-8", newline="\n") as handle:
        landed = handle.read()
    if landed != ENTRY_LINE:
        raise SystemExit("read-back mismatch: entry.txt does not hold the entry line")


def main():
    if not 1 <= len(ENTRY_LINE) <= GATE_MAX_CHARS:
        raise SystemExit("entry line length outside the 1-179 character gate")
    try:
        write_entry("/output/entry.txt")
    except OSError:
        # Local runs outside the sandbox (no /output mount): keep a copy
        # beside the script so the program stays testable.
        here = os.path.dirname(os.path.abspath(__file__))
        write_entry(os.path.join(here, "entry.txt"))
    print(ENTRY_LINE)


if __name__ == "__main__":
    main()