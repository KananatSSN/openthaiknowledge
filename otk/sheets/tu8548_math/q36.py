"""ข้อ 36 — the left side is 2x² − 2/x², so x² − 1/x² = 5 and x⁶ − 1/x⁶ = 5³ + 3·5 = 140.

The answer is the value. ``check`` solves for x² and computes in floats."""

from fractions import Fraction

PARAMS = {'rhs': 10}
ANSWER = 140
VARIANTS = [{'rhs': 4}, {'rhs': 6}, {'rhs': 20}]
TOL = 1e-6


def solve(rhs=10):
    d = Fraction(rhs, 2)
    v = d ** 3 + 3 * d
    return int(v) if v.denominator == 1 else float(v)


def check(rhs=10):
    import math
    d = rhs / 2
    x2 = (d + math.sqrt(d * d + 4)) / 2
    x = math.sqrt(x2)
    assert abs((x - 1 / x) ** 2 + (x + 1 / x) ** 2 - 4 / x ** 2 - rhs) < 1e-9
    v = x ** 6 - x ** -6
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
