#!/usr/bin/env python3
"""One-Line Laugh-Off - entry writer

Writes the entry text to MAKEFUN_OUTPUT_DIR/entry.txt (the make.fun
program/v1 artifact). Pure Python 3 standard library, deterministic:
the same text on every run.

Candidates considered (round 1). The brief weighs the laugh first,
then the turn, the tightness, the freshness and the clarity:
  - "I finally organized my life into folders. Now I can't find anything, but at least it's lost in a system."
    Relatable and tight, but "organized my life" is well-trodden.
  - "I asked the AI for the meaning of life and it said 'have you tried turning it off and on again,' which, honestly, tracks."
    Funny, but it leans on a stock IT punchline.
  - "My bank called to ask if I was okay. I said yes, which was the first lie I've told this week that cost me nothing."
    Good turn, but the setup promises a bigger payoff than it delivers.
  - "I told my plants I was going on holiday and now they're thriving out of spite, which is honestly the healthiest relationship I have."
    Picked: an original premise, a turn ("out of spite") halfway
    through, and a closing line that reframes the whole joke as a
    relationship status. 134 characters, reads in one breath.
"""

import os

ENTRY = "I told my plants I was going on holiday and now they're thriving out of spite, which is honestly the healthiest relationship I have."


def main():
    # The gate accepts 1 to 200 characters; fail loudly rather than
    # write an entry the scorer would mark invalid.
    if not 1 <= len(ENTRY) <= 200:
        raise SystemExit(f"entry is {len(ENTRY)} characters, outside 1-200")
    if "\n" in ENTRY or ENTRY != ENTRY.strip():
        raise SystemExit("entry must be a single clean line")
    if ENTRY[-1] not in ".!?":
        raise SystemExit("entry must end with terminal punctuation")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
