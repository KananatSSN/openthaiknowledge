"""ข้อ 32 — (1 + √x)/(1 − √x) = tan(45° + arctan √x), so θ = 45° and tan θ + cot θ = 2.

The first fraction is (√x + k)/(1 − k√x), k = 1 as printed; x is a sample value. ``check`` uses arctan directly."""
import math
from fractions import Fraction

PARAMS = {'k': 1, 'x': Fraction(1, 9)}
ANSWER = 2
VARIANTS = [{'k': 2}, {'k': 3, 'x': Fraction(1, 25)}, {'k': Fraction(1, 2)}]


def solve(k, x):
    return k + Fraction(1, 1) / k


def check(k, x):
    r = math.sqrt(x)
    theta = math.atan((r + k) / (1 - k * r)) - math.atan(r)
    assert 0 < theta < math.pi / 2
    return math.tan(theta) + 1 / math.tan(theta)
