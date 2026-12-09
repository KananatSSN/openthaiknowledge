"""ข้อ 21.3 — the inverses: 1 ↦ 4 (1 ∗ 4 = 2), 2 ↦ 2, 3 ↦ 3 (3 ∗ 3 = 2), 4 ↦ 1.

The answer is the inverses of 1, 2, 3, 4. ``solve`` uses x⁻¹ = x^(∘(x) − 1); ``check`` searches for y with x ∗ y = e.
"""

from ._cayley import LABELS, table

PARAMS = {"labels": LABELS}
ANSWER = (4, 2, 3, 1)
VARIANTS = [{"labels": (1, 2, 3, 4)}, {"labels": (4, 3, 1, 2)}, {"labels": (3, 4, 2, 1)}]


def solve(labels=LABELS):
    t, e = table(labels), labels[0]
    out = []
    for x in (1, 2, 3, 4):
        powers = [x]
        while powers[-1] != e:
            powers.append(t[(powers[-1], x)])
        out.append(powers[-2] if len(powers) > 1 else e)
    return tuple(out)


def check(labels=LABELS):
    t, e = table(labels), labels[0]
    return tuple(next(y for y in labels if t[(x, y)] == e == t[(y, x)]) for x in (1, 2, 3, 4))
