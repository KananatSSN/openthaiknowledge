"""ข้อ 11 — squaring: 1 − sin 2θ = 5/9, so sin 2θ = 4/9.

``s2`` is (√5/3)². ``check`` finds θ."""
import math
from fractions import Fraction

PARAMS = {'s2': Fraction(5, 9)}
ANSWER = Fraction(4, 9)
VARIANTS = [{'s2': 1}, {'s2': 0}, {'s2': Fraction(3, 2)}]


def solve(s2):
    return 1 - s2


def check(s2):
    t = math.acos(math.sqrt(s2 / 2)) - math.pi / 4        # cos θ − sin θ = √2 cos(θ + 45°)
    assert abs(math.cos(t) - math.sin(t) - math.sqrt(s2)) < 1e-9
    return math.sin(2 * t)
