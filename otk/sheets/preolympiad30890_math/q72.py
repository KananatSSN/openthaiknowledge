"""ข้อ 72 — ⅓ · 22/7 · 49 · 9 = 462 m³.

``check`` stacks thin discs."""
from fractions import Fraction

PARAMS = {'r': 7, 'h': 9}
ANSWER = 462
VARIANTS = [{'h': 15}, {'r': 14, 'h': 6}, {'r': 21, 'h': 4}]
TOL = 1e-3


def solve(r=7, h=9):
    return Fraction(22, 21) * r * r * h


def check(r=7, h=9):
    n = 20_000
    return sum(22 / 7 * (r * (i + 0.5) / n) ** 2 for i in range(n)) * h / n
