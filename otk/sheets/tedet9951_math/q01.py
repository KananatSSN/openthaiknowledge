"""ข้อ 1 — 186 ÷ 6 = 31.

``check`` tries the numbers; r is the result."""
from fractions import Fraction

PARAMS = {'r': 7}
ANSWER = 6
VARIANTS = [{'r': 38}]


def solve(r=7):
    return Fraction(186, r + 8 * 3)


def check(r=7):
    return next(n for n in range(1, 187) if 186 % n == 0 and 186 // n - 24 == r)

