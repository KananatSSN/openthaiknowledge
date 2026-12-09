"""ข้อ 21.2 — the identity is 2: its row (1, 2, 3, 4) repeats the headings.

``solve`` reads the row equal to the headings; ``check`` tests x ∗ e = e ∗ x = x on the searched completion.
"""

from ._cayley import LABELS, fill, search

PARAMS = {"labels": LABELS}
ANSWER = 2
VARIANTS = [{"labels": (1, 2, 3, 4)}, {"labels": (4, 3, 1, 2)}, {"labels": (3, 4, 2, 1)}]


def solve(labels=LABELS):
    rows = fill(labels)
    return next(i + 1 for i, row in enumerate(rows) if row == (1, 2, 3, 4))


def check(labels=LABELS):
    rows = search(labels)
    found = [e for e in (1, 2, 3, 4) if all(rows[x - 1][e - 1] == x == rows[e - 1][x - 1] for x in (1, 2, 3, 4))]
    return found[0] if len(found) == 1 else None
