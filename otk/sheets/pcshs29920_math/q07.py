"""ข้อ 1.7 — 24 equal circles of total area 3696 have area 154 each, radius 7, so centres are 14 apart; the letters use 5 + 7 + 4 = 16
gaps: 224.

The answer is the length. ``check`` searches the radius."""

from fractions import Fraction

PARAMS = {'total': 3696, 'n': 24, 'gaps': 16}
ANSWER = 224
VARIANTS = [{'total': 14784}, {'gaps': 20}, {'n': 6, 'total': 924}]


def solve(total=3696, n=24, gaps=16):
    import math
    r2 = Fraction(total, n) * 7 / 22
    r = math.isqrt(int(r2))
    assert r * r == r2
    return 2 * r * gaps


def check(total=3696, n=24, gaps=16):
    for r in range(1, 1000):
        if Fraction(22, 7) * r * r * n == total:
            return 2 * r * gaps
    return None
