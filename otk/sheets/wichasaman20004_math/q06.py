"""ข้อ 6 — a₁a₁₁ = (a₆/r⁵)(a₆r⁵) = a₆² = 64.

The answer is a_(m−j) · a_(m+j) given a_m. ``check`` builds sequences with several ratios."""

from fractions import Fraction

PARAMS = {'am': -8, 'j': 5}
ANSWER = 64
VARIANTS = [{'am': 3}, {'am': Fraction(1, 2), 'j': 2}, {'am': -5, 'j': 1}]


def solve(am=-8, j=5):
    return am * am


def check(am=-8, j=5):
    vals = set()
    for r in (Fraction(2), Fraction(-1, 3), Fraction(5, 7)):
        vals.add(am / r ** j * am * r ** j)
    return vals.pop() if len(vals) == 1 else None
