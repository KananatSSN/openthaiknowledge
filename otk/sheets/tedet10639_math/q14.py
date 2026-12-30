"""ข้อ 14 — AB = 2, so a = 4/2.

``check`` tries slopes; s is the area 4."""
from fractions import Fraction

PARAMS = {'s': 4}
ANSWER = 2
VARIANTS = [{'s': 2}]


def solve(s=4):
    return Fraction(8, s)


def check(s=4):
    return next(a for a in (Fraction(k, 4) for k in range(1, 100)) if Fraction(4) * (4 / a) / 2 == s)

