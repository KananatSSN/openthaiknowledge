"""ข้อ 30 — 3ˣ·13 = 117 gives 3ˣ = 9, x = 2 and x² = 4.

``check`` tries integers."""
import math
from fractions import Fraction

PARAMS = {'c': 117}
ANSWER = 4
VARIANTS = [{'c': 39}, {'c': 1053}, {'c': 351}]


def solve(c=117):
    return math.log(c / 13, 3) ** 2


def check(c=117):
    return next(x * x for x in range(0, 12) if Fraction(3) ** x + 3 ** (x + 1) + 3 ** (x + 2) == c)
