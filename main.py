"""Excuse for Being Late Lynx90 — provisional v0 entry A2.

Writes one line (at most 200 characters) to /output/entry.txt.
A2 won the GEN-2 forge duel (transit number-confusion family)
and is cross-checked distinct from the Lynx81 mechanisms.
Status: PROVISIONAL, not locked — the final lock waits on the
corpus duel against the strongest number-confusion rival and
the F03 furniture challenger. If the corpus flips the winner,
the final text lands here by direct edit with tests between.
"""

import os

ENTRY = "I got off at stop 5, announced 'my stop,' and learned 5 was the price, not the stop."


def write_entry() -> str:
    target = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
    except OSError:
        os.makedirs("output", exist_ok=True)
        target = os.path.join("output", "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    return target


if __name__ == "__main__":
    write_entry()
