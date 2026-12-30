"""ข้อ 6 — ABCD is 4 + 7 + 4 + 7 = 22 cm long.

``check`` adds the side faces; s is the 176."""
from fractions import Fraction

PARAMS = {'s': 176}
ANSWER = 8
VARIANTS = [{'s': 264}]


def solve(s=176):
    return Fraction(s, 2 * (4 + 7))


def check(s=176):
    return next(h for h in range(1, 100) if 4 * h + 7 * h + 4 * h + 7 * h == s)

