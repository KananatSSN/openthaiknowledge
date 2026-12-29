"""ข้อ 3 — 3^(3x) · 2³ = 24 gives 3^(3x) = 3, so x = 1/3, in [1/4, 1/2).

The answer is x. ``check`` halves an interval."""
import math
from fractions import Fraction

PARAMS = {'right': 24}
ANSWER = Fraction(1, 3)
VARIANTS = [{'right': 72}, {'right': 8}, {'right': 648}]


def solve(right=24):
    return math.log(right / 8, 3) / 3


def check(right=24):
    lo, hi = -5.0, 5.0
    for _ in range(100):
        x = (lo + hi) / 2
        lo, hi = (x, hi) if (3 ** (x / 4) * 2 ** 0.25) ** 12 < right else (lo, x)
    return round(lo, 12)
