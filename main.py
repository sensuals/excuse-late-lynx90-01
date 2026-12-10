"""Excuse for Being Late Lynx90 — scaffold v0, revised once.

Writes one line (at most 200 characters) to /output/entry.txt.
Revision note: the first placeholder draft explained the joke
with a trailing clause; this revision cuts it so the line lands
in one read. Still a placeholder — the locked entry replaces it
by direct edit after corpus duels finish.
"""

import os

ENTRY = "Sorry I'm late: my calendar moved this meeting twice, so I attended the first one alone."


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
