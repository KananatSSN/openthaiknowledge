"""ข้อ 11.2 — the identity is 4: its row (1, 2, 3, 4) repeats the headings.

``solve`` reads the row equal to the headings in the deduced table; ``check`` tests x ∗ e = e ∗ x = x in the searched completion.
"""

from ._cayley import HIDDEN, LABELS, deduce, printed, search

PARAMS = {"labels": LABELS}
ANSWER = 4
VARIANTS = [{"labels": (1, 2, 3, 4)}, {"labels": (4, 3, 1, 2)}, {"labels": (2, 4, 3, 1)}]


def _full(labels, vals):
    t = printed(labels)
    for k, v in zip(sorted(HIDDEN), vals):
        t[HIDDEN[k]] = v
    return t


def solve(labels=LABELS):
    t = _full(labels, deduce(labels))
    return next(e for e in labels if [t[(e, y)] for y in sorted(labels)] == sorted(labels))


def check(labels=LABELS):
    t = _full(labels, search(labels))
    found = [e for e in labels if all(t[(x, e)] == x == t[(e, x)] for x in labels)]
    return found[0] if len(found) == 1 else None
