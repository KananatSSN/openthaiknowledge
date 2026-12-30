"""ข้อ 21 — Three times green and 217 are 826.

``check`` tries the length; s is the sum."""
from fractions import Fraction

PARAMS = {'s': 826}
ANSWER = 203
VARIANTS = [{'s': 856}]


def solve(s=826):
    return Fraction(s - 57 - (57 + 103), 3)


def check(s=826):
    return next(g for g in range(1, 999) if g + (g + 57) + (g + 57 + 103) == s)

