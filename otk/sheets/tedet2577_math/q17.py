"""ข้อ 17 — (205 − d)/80 + d/50 = 3.5.

``check`` tries the distances; t is the 210 minutes."""
from fractions import Fraction

PARAMS = {'t': 210}
ANSWER = 125
VARIANTS = [{'t': 192}]


def solve(t=210):
    return Fraction(400 * t, 60 * 3) - Fraction(5 * 205, 3)


def check(t=210):
    return next(d for d in range(1, 205) if Fraction(205 - d, 80) + Fraction(d, 50) == Fraction(t, 60))

