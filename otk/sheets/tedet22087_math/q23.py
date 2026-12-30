"""ข้อ 23 — 3 and 8.

``check`` solves the quadratic equation; s is the 12."""
from fractions import Fraction

PARAMS = {'s': 12}
ANSWER = 11
VARIANTS = [{'s': 10}]


def solve(s=12):
    return sum(x for x in range(1, s) if Fraction(2, x) + Fraction(3, s - x) == 1)


def check(s=12):
    # x² − (s − 1)x + 2s = 0
    d = (s - 1) ** 2 - 8 * s
    r = next(k for k in range(99) if k * k >= d)
    return sum({(s - 1 - r) // 2, (s - 1 + r) // 2}) if r * r == d and (s - 1 - r) % 2 == 0 else None

