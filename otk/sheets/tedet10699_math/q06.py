"""ข้อ 6 — 30 − 4.

``check`` tries the counts; d is the 4 fewer."""
from fractions import Fraction

PARAMS = {'d': 4}
ANSWER = 26
VARIANTS = [{'d': 6}]


def solve(d=4):
    return Fraction(28 + 32 + 23 + 37, 4) - d


def check(d=4):
    return next(a for a in range(200) if 4 * (a + d) == 28 + 32 + 23 + 37)

