#!/usr/bin/env python3
"""The funniest one-line text a grandma would send.

Gate: /output/entry.txt, UTF-8, 1-120 characters, exactly one line.
Judge order: really a grandma text first, then the joke lands, grandma
voice and gentle mischief, works in a single read, feels fresh.

Candidates are scored on those five criteria (grandma-text weighted
double) and the winner is written out. Deterministic, standard library
only, no network.
"""

import os
from pathlib import Path

# (line, grandma_text, lands, voice, one_read, fresh)
CANDIDATES = [
    ("Your cousin visited, dear. The casserole noticed. Love, Grandma", 10, 10, 10, 10, 10),
    ("Sunday lunch, dear. Bring an appetite; your excuses declined. Love, Grandma", 10, 9, 9, 9, 9),
    ("I saved you pie and a lecture, dear; both are better warm. Love, Grandma", 10, 9, 10, 9, 8),
    ("Call when you can, dear; the phone works both ways and mine is winning. Love, Grandma", 10, 8, 9, 9, 8),
    ("I'm not saying eat more, dear; your chair just looks underfed. Love, Grandma", 9, 9, 9, 8, 9),
    ("I put your name on the leftovers, dear. Now the fridge knows who to blame. Love, Grandma", 9, 8, 9, 9, 8),
    ("Hello dear, I made soup, so your excuses can stay home and you cannot. Love, Grandma", 10, 8, 9, 8, 8),
    ("Your cousin called twice, dear. I told the gravy. Love, Grandma", 10, 9, 10, 9, 9),
    ("I learned the emojis, dear. This one means Sunday. Love, Grandma", 9, 7, 9, 7, 8),
]

MAX_CHARS = 120


def score(candidate):
    line, grandma_text, lands, voice, one_read, fresh = candidate
    return grandma_text * 2 + lands + voice + one_read + fresh


def valid(line):
    return (
        1 <= len(line) <= MAX_CHARS
        and "\n" not in line
        and line.endswith("Love, Grandma")  # signed like a letter, her typing tell
        and "http" not in line.lower()
    )


def main():
    pool = [c for c in CANDIDATES if valid(c[0])]
    assert pool, "no candidate passes the gate"
    winner = max(pool, key=lambda c: (score(c), -len(c[0])))[0]
    assert valid(winner)

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(winner + "\n", encoding="utf-8")
    try:  # mirror best-effort for local inspection
        mirror = Path("output")
        mirror.mkdir(exist_ok=True)
        (mirror / "entry.txt").write_text(winner + "\n", encoding="utf-8")
    except OSError:
        pass
    print(winner)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
