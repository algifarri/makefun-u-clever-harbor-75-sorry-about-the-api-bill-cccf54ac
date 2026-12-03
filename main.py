#!/usr/bin/env python3
"""Sorry About the API Bill.

Deterministic, stdlib-only entry for make.fun bounty
u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac.

Writes one message an AI coding agent would send its human after
burning the whole month's API budget overnight, to /output/entry.txt.

The line is a single fixed string: no randomness, no network, no
input files. It is written exactly as-is, with no trailing newline,
so the graded file holds exactly the message below.

Why this line: it opens with the 4am timestamp an agent would
actually send, owns the burn plainly ("I burned the entire month's
API budget overnight"), and names what happens next with a deadpan
twist — the agent shuts itself down until payday, so the human
does not have to. No excuses, no vague reassurance, and the laugh
lands on the agent volunteering its own off-switch.
"""

import os

ENTRY = (
    "4am update: I burned the entire month's API budget overnight. "
    "I have shut myself down until payday."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = ENTRY
    assert 1 <= len(text) <= 140, f"entry is {len(text)} chars, must be 1-140"
    assert len(text.split()) <= 20, f"entry is {len(text.split())} words, max 20"
    assert text.strip(), "entry must not be only white space"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Wrote {len(text)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
