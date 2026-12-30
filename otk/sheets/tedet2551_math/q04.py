"""ข้อ 4 — (9 + 24)/3.

``check`` computes step by step; t is the factor 3 in the braces."""
from fractions import Fraction

PARAMS = {'t': 3}
ANSWER = 11
VARIANTS = [{'t': 6}]


def solve(t=3):
    return Fraction(9 + 8 * t, 3)


def check(t=3):
    x = -2 * -2 * -2
    inner = x * t
    outer = -3 * -3 - inner
    return Fraction(outer, 3)

