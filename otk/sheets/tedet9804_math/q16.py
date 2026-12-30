"""ข้อ 16 — 3 pupils are 3/28 of all.

``check`` tries the numbers; w is the 3 women."""
from fractions import Fraction

PARAMS = {'w': 3}
ANSWER = 28
VARIANTS = [{'w': 6}]


def solve(w=3):
    return w / (1 - Fraction(1, 2) - Fraction(1, 4) - Fraction(1, 7))


def check(w=3):
    return next(n for n in range(28, 10000, 28) if n // 2 + n // 4 + n // 7 + w == n)

