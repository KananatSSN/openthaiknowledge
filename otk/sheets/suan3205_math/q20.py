"""ข้อ 20 — a square with diagonal 30 has area 30²/2 = 450 cm².

The answer is the area. ``check`` finds the side."""

from fractions import Fraction

PARAMS = {'d': 30}
ANSWER = 450
VARIANTS = [{'d': 20}, {'d': 10}, {'d': 14}]


def solve(d=30):
    v = Fraction(d * d, 2)
    return int(v) if v.denominator == 1 else float(v)


def check(d=30):
    import math
    s = d / math.sqrt(2)
    v = s * s
    return int(round(v)) if abs(v - round(v)) < 1e-9 else v
