"""ข้อ 11.3 — the inverses: 1 ↔ 4 (1 ∗ 4 = 3), 2 ↔ 2, 3 ↔ 3.

The answer is the inverses of 1, 2, 3, 4. ``solve`` uses x⁻¹ = x^(∘(x) − 1) from powers; ``check`` searches for y with x ∗ y = e.
"""

from ._cayley import LABELS, table

PARAMS = {"labels": LABELS}
ANSWER = (4, 2, 3, 1)
VARIANTS = [{"labels": (1, 2, 3, 4)}, {"labels": (2, 4, 1, 3)}, {"labels": (4, 3, 1, 2)}]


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
