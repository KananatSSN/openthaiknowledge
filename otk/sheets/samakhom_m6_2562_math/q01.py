"""ข้อ 1 — p ∨ q ∨ r and p ∧ q ∧ r agree only when all three are the same; all true breaks the second condition, so all are false: ½ + 1 = 1.5.

``d`` is the 2 under the first fraction. ``check`` goes through the eight cases."""
from fractions import Fraction
from itertools import product

PARAMS = {'d': 2}
ANSWER = Fraction(3, 2)
VARIANTS = [{'d': 1}, {'d': 4}, {'d': 5}]


def solve(d):
    return 1 + Fraction(1, d)


def check(d):
    out = set()
    for p, q, r in product((0, 1), repeat=3):
        if max(p, q, r) == p * q * r and min(p, 1 - q) == q:
            inner = max(1 - q, min(r, p))
            out.add(Fraction(r + 1 - p, d) + max(p, inner))
    return out.pop() if len(out) == 1 else None
