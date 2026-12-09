"""ข้อ 13 — a ball of radius 9 has volume 4/3·π·729 = 972π.

The answer is the coefficient of π. ``check`` sums thin discs."""

from fractions import Fraction

PARAMS = {'r': 9}
ANSWER = 972
VARIANTS = [{'r': 3}, {'r': 6}, {'r': 12}]


def solve(r=9):
    v = Fraction(4, 3) * r ** 3
    return int(v) if v.denominator == 1 else float(v)


def check(r=9):
    n = 100000
    dz = 2 * r / n
    v = sum((r * r - (-r + (i + 0.5) * dz) ** 2) * dz for i in range(n))
    return round(v)
