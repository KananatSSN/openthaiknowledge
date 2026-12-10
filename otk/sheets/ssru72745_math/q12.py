"""ข้อ 11.2 — the identity is 3: its row and column repeat the headings.

The answer is the identity. ``solve`` reads the row equal to the headings in the completed table; ``check`` tests x ∗ e = e ∗ x = x
for every candidate in the table completed by brute force.
"""

from ._cayley import HIDDEN, LABELS, deduce, printed, search

PARAMS = {"labels": LABELS}
ANSWER = 3
VARIANTS = [{"labels": (1, 2, 3, 4)}, {"labels": (2, 4, 1, 3)}, {"labels": (4, 3, 1, 2)}]


def _full(labels, ab):
    t = printed(labels)
    t[HIDDEN["a"]], t[HIDDEN["b"]] = ab
    return t


def solve(labels=LABELS):
    t = _full(labels, deduce(labels))
    return next(e for e in labels if [t[(e, y)] for y in labels] == list(labels))


def check(labels=LABELS):
    t = _full(labels, search(labels))
    found = [e for e in labels if all(t[(x, e)] == x == t[(e, x)] for x in labels)]
    return found[0] if len(found) == 1 else None
