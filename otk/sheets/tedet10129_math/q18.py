"""ข้อ 18 — 7 to 14.

``check`` tries the numbers; s is the number taken away."""
from fractions import Fraction

PARAMS = {'s': 24}
ANSWER = 84
VARIANTS = [{'s': 33}]


def solve(s=24):
    low, high = Fraction(78 - s, 9), 126 // 14 * 2 - 3
    return sum(x for x in range(1, high) if x > low)


def check(s=24):
    return sum(x for x in range(1, 100) if x + 3 < 18 and 78 - s < 9 * x)

