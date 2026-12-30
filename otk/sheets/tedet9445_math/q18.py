"""ข้อ 18 — 2E = 20 + c and 3E = 20 + 4c.

``check`` tries the weights; w is the 10 g."""
from fractions import Fraction

PARAMS = {'w': 10}
ANSWER = 12
VARIANTS = [{'w': 15}]


def solve(w=10):
    return Fraction(6 * w, 5)


def check(w=10):
    return next(e for e in range(1, 500) for c in range(1, 500) if 2 * e == 2 * w + c and 3 * e == 2 * w + 4 * c)

