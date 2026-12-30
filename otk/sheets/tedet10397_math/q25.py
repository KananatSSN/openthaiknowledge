"""ข้อ 25 — Thursday the 7th, so Mondays 4, 11, 18 and 25.

``check`` tries the Tuesday; s is the sum."""
from fractions import Fraction

PARAMS = {'s': 35}
ANSWER = 25
VARIANTS = [{'s': 45}]


def solve(s=35):
    monday = Fraction(s, 5) - 3
    return monday + (31 - monday) // 7 * 7


def check(s=35):
    t = next(d for d in range(1, 28) if sum(range(d, d + 5)) == s)
    days = [d for d in range(1, 32) if (d - t) % 7 == 6]
    return days[-1]

