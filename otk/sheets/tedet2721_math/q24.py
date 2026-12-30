"""ข้อ 24 — 3, 4 and 6.

``check`` solves the inequalities first; t is the 30."""
from fractions import Fraction

PARAMS = {'t': 30}
ANSWER = 13
VARIANTS = [{'t': 25}]


def solve(t=30):
    return sum(k for k in range(1, 100) if Fraction(39, 2) / 3 > k > Fraction(26, 3) / 4 and (Fraction(t, k) / 5 * 2).denominator == 1)


def check(t=30):
    between = {k for k in range(1, 100) if 6 * k < 39 and 12 * k > 26}
    return sum(k for k in between if 2 * t % (5 * k) == 0)

