"""ข้อ 9 — 20 · (1 − 1/4) = 15.

``check`` fits the parabola through the shores; x is the 20 m from O."""
from fractions import Fraction

PARAMS = {'x': 20}
ANSWER = 15
VARIANTS = [{'x': 10}]


def solve(x=20):
    return 20 * (1 - (x / 40) ** 2)


def check(x=20):
    # depth = k (x + 40)(40 - x), with depth 20 at 0
    k = Fraction(20, 1600)
    return k * (x + 40) * (40 - x)

