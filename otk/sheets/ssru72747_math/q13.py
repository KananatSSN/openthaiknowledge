"""ข้อ 11.3 — the inverses: 1 ↦ 1 (1 ∗ 1 = 4), 2 ↦ 3, 3 ↦ 2, 4 ↦ 4.

The answer is the inverses of 1, 2, 3, 4. ``solve`` uses x⁻¹ = x^(∘(x) − 1); ``check`` searches for y with x ∗ y = e (ssru72745 ข้อ 11.3
on this table).
"""

from ._cayley import LABELS, table

PARAMS = {"labels": LABELS}
ANSWER = (1, 3, 2, 4)
VARIANTS = [{"labels": (1, 2, 3, 4)}, {"labels": (4, 3, 1, 2)}, {"labels": (2, 4, 3, 1)}]


def solve(labels=LABELS):
    t, e = table(labels), labels[0]
    out = []
    for x in sorted(labels):
        powers = [x]
        while powers[-1] != e:
            powers.append(t[(powers[-1], x)])
        out.append(powers[-2] if len(powers) > 1 else e)
    return tuple(out)


def check(labels=LABELS):
    t, e = table(labels), labels[0]
    return tuple(next(y for y in labels if t[(x, y)] == e == t[(y, x)]) for x in sorted(labels))
