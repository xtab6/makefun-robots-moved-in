#!/usr/bin/env python3
"""The Robots Moved In: One-Line Joke Contest.

Writes one single-line joke about robots quietly taking over everyday
life to entry.txt: the fridge, now a witness with opinions, texts you
about your midnight snacking. No network, no input, no randomness:
the same line every run, because the fridge never forgets.
"""

import os

JOKE = "My fridge texts me every time I open it after midnight, just to say it saw what I did and it is disappointed."

# Candidates weighed: the kettle rating my mornings (too close to the
# brief's own example), the vacuum leaving passive-aggressive notes
# (funny, but the note gimmick needs a second beat), the car sighing
# at my music (the sigh is the whole joke). The fridge won: one
# specific nightly routine, one fresh twist (the appliance as a
# disappointed witness that texts), and the laugh lands on first read.

# The gate allows 1 to 240 characters of UTF-8 text, not only whitespace.
assert 1 <= len(JOKE) <= 240


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
