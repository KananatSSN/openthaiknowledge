"""ข้อ 5 — the two vectors mirror each other in v, so their sum is 2 cos θ·v/|v| = (2/5)(2, −1) = (4/5, −2/5).

``c`` is √5·cos θ = 1. ``check`` turns v by ±θ."""
import math
from fractions import Fraction

PARAMS = {'c': 1}
ANSWER = (Fraction(4, 5), Fraction(-2, 5))
VARIANTS = [{'c': 2}, {'c': 0}, {'c': -1}]


def solve(c):
    return Fraction(4 * c, 5), Fraction(-2 * c, 5)


def check(c):
    t, d = math.atan2(-1, 2), math.acos(c / math.sqrt(5))
    return math.cos(t + d) + math.cos(t - d), math.sin(t + d) + math.sin(t - d)
