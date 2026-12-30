"""ข้อ 13 — 1 − 1/(x² + x + 2) is least where x² + x is: x = −1/2 with the value 3/7, and −1/2 + 3/7 = −1/14.

``check`` tabulates the quotient; d is the 2."""
from fractions import Fraction

PARAMS = {'d': 2}
ANSWER = -1 / 14
VARIANTS = [{'d': 3}]


def solve(d=2):
    return float(Fraction(-1, 2) + Fraction(3, 4 * d - 1))


def check(d=2):
    best = min(((x * x + x + 1) / (x * x + x + d), x) for x in (Fraction(k, 16) for k in range(-80, 81)))
    return float(sum(best))
