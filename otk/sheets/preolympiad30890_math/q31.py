"""ข้อ 31 — 8m = 9, so n = 3·10² − 9 − 5 = 286 and the unit digit is 6.

4m + 1/2 = r. ``check`` solves for m first."""
from fractions import Fraction

PARAMS = {'r': 5}
ANSWER = 6
VARIANTS = [{'r': 3}, {'r': 6}, {'r': 8}]


def solve(r=5):
    u = 2 * r - 1                                # 8m
    return (3 * (u + 1) ** 2 - u - 5) % 10


def check(r=5):
    m = (r - Fraction(1, 2)) / 4
    n = 3 * (8 * m + 1) ** 2 - 8 * m - 5
    return int(str(n)[-1])
