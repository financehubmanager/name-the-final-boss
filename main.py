"""Name the Final Boss — make.fun bounty entry (program/v1).

Writes one final-boss name (11 characters, 1 word) to /output/entry.txt.

The name is a fixed constant, written deterministically: no network,
no clock, no randomness, no environment input. The same bytes come out
on every run.

Winning name (round-robin of 10 candidates, 8-1, head-to-head tiebreak
over "The Undertow"): Wreckmother — a single invented compound. "Wreck"
is concrete destruction with a hard K that lands when spoken aloud;
"Mother" gives it scale — the thing that births wrecks, fleets ruined
before you ever meet her — without explaining anything. One word, easy
to repeat days later, and no familiar fantasy/sci-fi name part in it:
no Dark, no Shadow, no Void, no Death, no Lord, no King, no Reaper.
See BUILD_REPORT.md for the full candidate list and duel table.
"""

import os

# Gate: 11 characters (limit 1-60), 1 word (limit 1-3), one line,
# UTF-8 ASCII only, no trailing newline — verified byte-identical twice.
TEXT = "Wreckmother"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)
    # The grader collects outputs as another user: leave the file readable.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
