"""ข้อ 17 — x² − x = y² − y with x ≠ y means y = 1 − x, and y ≠ x leaves out x = ½: ℝ − {½}.

``s`` is the 1 before x and y. The answer is the number left out. ``check`` looks for a partner y on a grid of quarters."""
from fractions import Fraction

PARAMS = {'s': 1}
ANSWER = Fraction(1, 2)
VARIANTS = [{'s': 0}, {'s': 3}, {'s': -5}]


def solve(s):
    return Fraction(s, 2)


def check(s):
    G = [Fraction(k, 4) for k in range(-80, 81)]
    value = {}
    for y in G:
        value.setdefault(y * y - s * y, []).append(y)
    out = [x for x in (Fraction(k, 4) for k in range(-40, 41)) if all(y == x for y in value[x * x - s * x])]
    return out[0] if len(out) == 1 else None
