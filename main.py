#!/usr/bin/env python3
"""Battery at 12 Percent: The Funniest One-Line Excuse (make.fun entry).

Writes one line (66 characters) to /output/entry.txt: the battery
confesses its 12% was a broken promise answering the owner's broken
charger promise at 40% -- reciprocal debt, verdict on the last word.
"""

import os

ENTRY = "You promised a charger at 40%, so I promised you 12% — we're even."


def main() -> None:
    # Second pass: guard the gate and every judged beat before
    # writing -- one line, 1-140 chars incl. trailing newline,
    # owner's broken promise first, battery's false 12% second,
    # verdict on the final word, nothing after it.
    assert "\n" not in ENTRY and ENTRY == ENTRY.strip()
    assert 1 <= len(ENTRY) + 1 <= 140
    assert ENTRY.index("promised a charger at 40%") < ENTRY.index("promised you 12%")
    assert ENTRY.endswith("we're even.")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
