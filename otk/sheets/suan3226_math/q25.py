"""ข้อ 25 — ½ × 7 × 24 = 84 m².

The answer is the area. ``check`` uses Heron's formula."""

from fractions import Fraction

PARAMS = {'a': 7, 'b': 24, 'c': 25}
ANSWER = 84
VARIANTS = [{'a': 5, 'b': 12, 'c': 13}, {'a': 8, 'b': 15, 'c': 17}, {'a': 20, 'b': 21, 'c': 29}]


def solve(a=7, b=24, c=25):
    assert a * a + b * b == c * c
    v = Fraction(a * b, 2)
    return int(v) if v.denominator == 1 else float(v)


def check(a=7, b=24, c=25):
    import math
    s = (a + b + c) / 2
    v = math.sqrt(s * (s - a) * (s - b) * (s - c))
    return int(round(v)) if abs(v - round(v)) < 1e-9 else v
