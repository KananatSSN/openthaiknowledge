"""ข้อ 20 — 4/(12 + r) = 1/5 gives r = 8.

``check`` tries the numbers; w is the number of white balls."""
from fractions import Fraction

PARAMS = {'w': 4}
ANSWER = 8
VARIANTS = [{'w': 3}]


def solve(w=4):
    return 5 * w - w - 8


def check(w=4):
    return next(r for r in range(100) if Fraction(w, w + 8 + r) == Fraction(1, 5))

