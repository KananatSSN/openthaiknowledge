"""ข้อ 15 — a rhombus of area 600 cm² and height 24 cm has base 25 cm (option 2).

The answer is area ÷ height. ``check`` tries bases in tenths."""

from fractions import Fraction

PARAMS = {'A': 600, 'h': 24}
ANSWER = 25
VARIANTS = [{'A': 720}, {'h': 20}, {'A': 391, 'h': 17}]


def solve(A=600, h=24):
    v = Fraction(A, h)
    return int(v) if v.denominator == 1 else float(v)


def check(A=600, h=24):
    for k in range(1, 1000001):
        if k * h == A * 10:
            return k // 10 if k % 10 == 0 else k / 10
    return None
