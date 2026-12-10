"""Excuse for Being Late Lynx90 — provisional v0 entry G01.

Writes one line (at most 200 characters) to /output/entry.txt.
G01 won the GEN-3 forge duel clean 2-0 against A2 (social-duty
seat-guarding with a 2-to-9 stop escalation) and is cross-checked
distinct from the Lynx81 mechanisms.
Status: PROVISIONAL, not locked — the final lock waits on the
corpus duel against the strongest seat-guarding rival, the F03
furniture challenger, and a zero-hit duplicate check. If the
corpus flips the winner, the final text lands here by direct
edit with tests between.
"""

import os

ENTRY = "A man asked me to watch his seat for two stops; I missed mine guarding it for nine."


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
