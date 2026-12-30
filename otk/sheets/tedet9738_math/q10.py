"""ข้อ 10 — 7% of 300 g.

``check`` takes the other parts away; w is the weight."""
from fractions import Fraction

PARAMS = {'w': 300}
ANSWER = 21
VARIANTS = [{'w': 400}]


def solve(w=300):
    return Fraction(100 - 77 - 10 - 6, 100) * w


def check(w=300):
    return w - sum(w * p / 100 for p in (77, 10, 6))

