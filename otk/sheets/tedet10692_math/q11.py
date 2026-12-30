"""ข้อ 11 — AB = 25 · 12/20 = 15.

``check`` tries the heights; b is the side BC."""
from fractions import Fraction

PARAMS = {'b': 40}
ANSWER = 450
VARIANTS = [{'b': 60}]


def solve(b=40):
    return Fraction((20 + b) * 25 * 12, 20 * 2)


def check(b=40):
    h = next(h for h in range(1, 100) if h * h + 20 * 20 == 25 * 25)
    assert h * 20 == 25 * 12
    triangle = Fraction(20 * h, 2)
    return triangle + Fraction(b * h, 2)

