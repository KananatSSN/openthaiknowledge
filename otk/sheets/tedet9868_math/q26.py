"""ข้อ 26 — Blue has 10 more: 20 and 30.

``check`` tries the numbers; r is the 4."""
from fractions import Fraction

PARAMS = {'r': 4}
ANSWER = 30
VARIANTS = [{'r': 3}]


def solve(r=4):
    yellow = Fraction(10 * r + 10 + 10, r - 1)
    return yellow + 10


def check(r=4):
    return next(b for b in range(15, 500) if (b + 10) == r * (b - 5 - 5 - 10))

