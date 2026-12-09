"""ข้อ 21.1 — the completed table, by commutativity: rows 1: 3 1 4 2; 2: 1 2 3 4; 3: 4 3 2 1; 4: 2 4 1 3.

The answer is the rows. ``solve`` copies each blank from its mirror cell; ``check`` tries every completion that is commutative and a
Latin square.
"""

from ._cayley import LABELS, fill, search

PARAMS = {"labels": LABELS}
ANSWER = ((3, 1, 4, 2), (1, 2, 3, 4), (4, 3, 2, 1), (2, 4, 1, 3))
VARIANTS = [{"labels": (1, 2, 3, 4)}, {"labels": (4, 3, 1, 2)}, {"labels": (3, 4, 2, 1)}]


def solve(labels=LABELS):
    return fill(labels)


def check(labels=LABELS):
    return search(labels)
